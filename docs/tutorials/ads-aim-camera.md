# Tutorial: ADS / Aim Camera

Hold aim to move the camera closer over the shoulder, narrow its FOV, and slow the look input. Release to blend back to the normal follow distance. Start with a working gameplay camera from [Follow Camera](follow-camera.md).

## 0. What we're actually building

1. At `BeginPlay`, the PCM creates a `Gameplay` context and activates the follow camera in it (same as the [Follow Camera](follow-camera.md) tutorial).
2. On aim-button press, gameplay code calls `Activate Camera` with `Context Name = Aim`. Because `Aim` isn't on the stack yet, activation auto-pushes it.
3. The PCM installs a reference leaf pointing at the gameplay director, so the gameplay camera keeps evaluating live under the aim camera.
4. On aim-button release, `TerminateCurrentCamera` blends back to `Gameplay`.

You'll build the aim camera asset and wire the press and release events. The [Cutscene Context](cutscene-context.md) tutorial uses the same stack behavior with a trigger.

## 1. Declare the `Aim` context name

**Project Settings → ComposableCameraSystem → Context Names.** Add `Aim` if it isn't already there:

```
Context Names
  - Gameplay        (base context — always index 0)
  - Aim
  - Cutscene        (from the Cutscene tutorial, if you did it)
```

Context names must be declared up front — you cannot push a context whose name isn't in this list.

![[assets/images/Pasted image 20260417153622.png]]

## 2. Author the aim camera type asset

Content Browser → right-click → **Composable Camera System → Camera Type Asset**. Name it `CT_AimDownSights`.

### The node chain

The aim camera follows the same structural pattern as the gameplay camera — pivot on target, offset, rotation, collision — but with tighter values:

```
ReceivePivotActorNode     reads FollowTarget, publishes PivotPosition
  → ControlRotateNode     same input, but slower sensitivity
  → PivotOffsetNode       closer shoulder offset
  → CameraOffsetNode      shorter boom
  → CollisionPushNode     collision still needed
  → FieldOfViewNode       zoomed FOV
```

Drop these nodes in the graph editor and wire the exec chain from Start through to Output.

![[assets/images/Pasted image 20260419210936.png]]

### Parameter values

| Node          | Property          | Gameplay camera   | Aim camera     | Why                                                              |
| ------------- | ----------------- | ----------------- | -------------- | ---------------------------------------------------------------- |
| PivotOffset   | `Offset`          | `(0, 0, 80)`      | `(0, 0, 70)`   | Tighter to the right shoulder — the "over-the-shoulder" ADS feel |
| CameraOffset  | `Offset`          | `(-400, 50, 100)` | `(-80, 20, 0)` | Shorter boom — closer to the character                           |
| ControlRotate | `HorizontalSpeed` | `1`               | `0.75`         | Slower yaw during aim — precision aiming                         |
| ControlRotate | `VerticalSpeed`   | `1`               | `0.75`         | Slower pitch too                                                 |
| FieldOfView   | `FieldOfView`     | `79`              | `65`           | Zoomed in — the "scope" feel                                     |

Use these as starting values and tune them in PIE.

### Expose `FollowTarget`

Expose the `ReceivePivotActorNode`'s `Actor` pin as a camera parameter named `FollowTarget`, and mark it as **Required**. This is the same parameter name the gameplay camera uses — keeping it consistent means the activation call looks the same.

Wire the `FollowTarget` parameter into `ControlRotateNode`'s `RotationInputActor` pin as well (the aim camera still reads input from the same actor).

### Set the enter transition

In the type asset's Details panel (click empty canvas to deselect all nodes), set:

- Set **Enter Transition** to an `InertializedTransition` with **Transition Time** of `0.2` seconds.

The screenshot also sets a `0.5`-second **Cubic** exit transition. Set **Exit Transition** for a separate release blend, or leave it empty to let the [transition resolution chain](../user-guide/concepts/transitions.md#the-five-tier-resolution-chain) choose.

![[assets/images/Pasted image 20260417155611.png]]

### Tag the camera

In Details, add `Camera.ADS` to `CameraTags`. A weapon-specific FOV [modifier](../user-guide/concepts/modifiers.md) can match that tag through `CameraTagQuery`.

Save the asset.

## 3. Wire up aim input in Blueprint

Open your character or player controller Blueprint and wire the two aim events.

**Aim start:**

```
On Aim Started (InputAction IA_Aim, Started)
  └─> Activate Camera
        Player Index:        0
        Camera Type:         CT_AimDownSights
        Context Name:        Aim
        Transition Override:  None
        Follow Target:       Self
```

**Aim end:**

```
On Aim Released (InputAction IA_Aim, Completed)
  └─> Get Composable Camera Player Camera Manager (Index 0) ─┐
  └─> Terminate Current Camera
        PCM:                  ↑
        Transition Override:  None
```

`TerminateCurrentCamera` pops the top context off the stack. The gameplay camera resumes with whatever transition the resolution chain picks.

!!! warning "Don't pop if already popped"
    If the player taps aim rapidly, a second `TerminateCurrentCamera` could try to pop the base `Gameplay` context (which is a protected no-op, but still wasteful). Guard the release event with a check: `GetCameraContextStackDepth > 1` or `GetActiveContextName == Aim` before popping.

## 4. Play and verify

Enter PIE and hold aim.

1. A quick inertialized blend from the gameplay camera's wide view to the tighter ADS position.
2. The aim camera holds for as long as the button is held — tighter offset, slower sensitivity, zoomed FOV.
3. On release, a smooth blend back to the gameplay camera — which has been tracking the character the whole time, so the return position is correct.

![[assets/images/ADS.gif]]


Open `showdebug camera` or check the Debug Panel's **Context Stack & Evaluation Tree** region (`CCS.Debug.Panel 1`). During ADS, the context stack should show:

```
Context Stack (depth 2)
  [1] Aim       ← active
  [0] Gameplay
```

And on release:

```
Context Stack (depth 1)
  [0] Gameplay  ← active
```

## 5. Tuning

A few adjustments once you see it running:

- **Transition feels sluggish.** Shorten **Transition Time** on the aim camera's **Enter Transition**. Try 0.1–0.15 seconds for a snappier feel, or 0.25–0.4 seconds for a slower blend.
- **Pop-out is too slow.** Set an explicit `ExitTransition` on `CT_AimDownSights` with a shorter duration, or add a `TransitionOverride` on the `TerminateCurrentCamera` Blueprint call.
- **Want different FOV per weapon.** Create a [modifier](../extending/custom-modifiers.md) with `CameraTagQuery = ANY(Camera.ADS)` and a Node Type override such as `FieldOfView = 35`. Use `ModifyExistingInstance` with enter and exit value transitions to retune FOV live. Use `ReactivateCamera` for a full camera-pose rebuild.
- **Camera fights the gameplay camera during blend.** The reference leaf keeps the gameplay camera evaluating live — this is correct and expected. If the gameplay camera's `ControlRotateNode` is fighting the aim camera's rotation during the blend, both cameras are reading the same input and diverging. Consider disabling input on the gameplay camera's `ControlRotateNode` while the aim context is on top (set the `RotationInputActor` to null via an internal variable, or use a modifier).
- **Collision pushback behaves differently in ADS.** The shorter boom means the camera is closer to the character, so `CollisionPushNode` traces are shorter and may interact with geometry differently. Tune the trace channel or collision push distance specifically for the aim camera.

## Where next

- [Cutscene Context](cutscene-context.md) — same context-push pattern, but driven by a trigger overlap instead of a held button.
- [Concepts → Context Stack](../user-guide/concepts/context-stack.md) — the full conceptual model for context pushing, popping, and inter-context blending.
- [Custom Modifiers](../extending/custom-modifiers.md) — for weapon-specific FOV overrides and other gameplay-driven parameter tweaks that layer on top of the aim camera.
- [Blueprint API](../user-guide/blueprint-api.md) — activation and context controls.
