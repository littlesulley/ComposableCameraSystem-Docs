# Camera Patches

A Camera Patch runs a separate node graph on the current camera pose, then blends in its result. Use one to add a hit reaction, scope zoom, or recoil with its own fade in and fade out.

## Per-frame evaluation flow

The Director evaluates the camera tree and any Patches on its context. The Player Camera Manager (PCM) then applies global Patches to the resulting pose. Layer order is local to each manager. A global Patch at layer 0 runs after a context Patch at layer 10.

```mermaid
flowchart TB
    subgraph NoPatch["Camera without context Patches"]
        direction TB
        A1["Director::Evaluate"] --> B1["EvaluationTree\n(active camera node chain)"]
        B1 --> C1(["Base pose"])
        C1 --> D1["PCM global Patches"]
        classDef ev   fill:#e8f7ee,stroke:#0e9f6e;
        classDef pose fill:#fffbea,stroke:#d97706;
        classDef out  fill:#eff6ff,stroke:#3b82f6;
        class B1 ev;
        class C1 pose;
        class D1 out;
    end

    subgraph WithPatch["Camera with two context Patches"]
        direction TB
        A2["Director::Evaluate"] --> B2["EvaluationTree\n(active camera node chain)"]
        B2 --> C2(["Base pose"])

        C2 --> P0["Patch — layer 0\nnode graph ticks with Base pose\nBlendBy α₀"]
        P0 --> C3(["Blended pose₀"])

        C3 --> P1["Patch — layer 1\nnode graph ticks with Blended pose₀\nBlendBy α₁"]
        P1 --> C4(["Blended pose₁"])

        C4 --> D2["PCM global Patches"]

        classDef ev    fill:#e8f7ee,stroke:#0e9f6e;
        classDef pose  fill:#fffbea,stroke:#d97706;
        classDef patch fill:#fdf4ff,stroke:#a855f7;
        classDef out   fill:#eff6ff,stroke:#3b82f6;
        class B2 ev;
        class C2,C3,C4 pose;
        class P0,P1 patch;
        class D2 out;
    end
```

Each Patch receives the previous layer's output as its upstream pose. The manager blends the graph result with weight `α × clamp(effective scale, 0, 1)`, where α is the current envelope value. Above 1, the effective scale increases the amplitude of [procedural shakes](../camera-patches.md#procedural-shakes) while preserving the envelope.

For a [world shake](../camera-patches.md#world-shakes), the effective scale is `Scale × distance attenuation`. All world shakes measure distance from the camera position entering the global manager each frame. This keeps one shake from pushing the listener across another shake's boundary. Other Patches use `Scale` directly.

## The four tools compared

| | Node | Action | Modifier | Patch |
|---|---|---|---|---|
| **Part of the permanent chain** | Yes | No | No | No |
| **Runs its own node graph** | Yes | No | No | Yes |
| **Has enter/exit envelope** | No | No | No | Yes |
| **Layered by index (multiple at once)** | No | No | No | Yes |
| **Sequencer use** | Inside camera or Patch graphs | — | — | Dedicated track |

Use an Action for an effect you can express in one callback. Use a Patch when the effect needs its own graph, such as a spring-damped offset that follows a pivot actor.

## Lifecycle

A timed runtime Patch normally follows this sequence.

```mermaid
flowchart LR
    EN["Entering\nα: 0 → 1\n(EnterDuration)"]
    AC["Active\nα = 1\n(expiration channels checked)"]
    EX["Exiting\nα: 1 → 0\n(ExitDuration)"]
    EP(["Expired\n(removed)"])

    EN -->|"α reaches 1"| AC
    AC -->|"Duration / Manual /\nCondition / CameraChange"| EX
    EX -->|"α reaches 0"| EP

    classDef phase fill:#fdf4ff,stroke:#a855f7;
    classDef term  fill:#f1f5f9,stroke:#94a3b8;
    class EN,AC,EX phase;
    class EP term;
```

Both ramps use the asset's easing curve. Zero enter duration makes the effect active on the first application. Stopping during entry fades from the current alpha. A fresh [continuous request](../camera-patches.md#continuous-patches) during exit can resume the effect.

## Expiration channels

A Patch can expire through any combination of:

- **Duration** — after a fixed number of seconds in the Active phase.
- **Manual** — call **Expire Camera Patch** for one instance or [**Expire World Camera Patch**](../camera-patches.md#stopping-a-world-shake) for a saved group of world instances.
- **Condition** — when the instance's **Remain Condition** object returns `false` from `CanRemain()`. The asset provides the fallback if no object is assigned.
- **OnCameraChange** — when the Director's running camera changes (per-call flag on `FComposableCameraPatchActivateParams`).

The first enabled channel to fire starts the exit ramp.

## Choosing the scope

- **Context** — use **Add Camera Patch** to target the active or a named context. A live source context can still contribute its Patches during a blend.
- **Player** — use **Request Camera Patch This Frame** for a sustained global effect, or **Add World Camera Patch** to trigger a distance-attenuated effect for each nearby local player. Global Patches survive a context switch unless their expiration rules end them.
- **Sequencer** — use a **Composable Camera Patch Track** section to apply an overlay to a bound Level Sequence actor's CineCamera. Its section range controls the lifetime independently of gameplay requests.

For the full authoring guide, see [User Guide → Camera Patches](../camera-patches.md).
