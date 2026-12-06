# ShowDebug

Open the console in PIE or a Development build and run:

```
showdebug camera
```

The overlay in the upper-left shows the final pose, running camera, context stack, active actions, and modifiers. Run the command again to hide it. The output comes from `AComposableCameraPlayerCameraManager::DisplayDebug`.

!!! tip "More debug tools are available"
    `showdebug camera` is one of four debug surfaces in CCS. The newer tools offer richer real-time views and clipboard dumps without leaving PIE:

    - **`CCS.Debug.Panel 1`** — always-on HUD overlay with sparklines, tree glyphs, per-pin output values, and a live warnings region. Recommended as a persistent companion during development.
    - **`CCS.Debug.Viewport 1`** — 3D in-world gizmos (frustum, per-node overlays) visible during F8 eject.
    - **`CCS.Debug.Viewport.ShotZones 1`** — 2D screen-space framing-zone overlay (dead zone + soft zone rectangles + anchor disc) for all active `CompositionFramingNode` Shots. Works in PIE, Game, and Sequencer-scrub viewports. Independent of the 3D-gizmo master switch.
    - **`CCS.Dump.Stack` / `CCS.Dump.Tree` / `CCS.Dump.Camera`** — one-shot plain-text dumps to Output Log and clipboard, ideal for bug reports.

    See the [Debug Panel & Dump Commands reference](debug-panel.md) and [User Guide → Debugging](../../user-guide/debugging.md) for full details.

![showdebug overlay](../assets/images/Pasted image 20260417083751.png)

The highlighted area is the CCS output beneath Unreal's own debug information.

## Color schema

The overlay uses four colors to separate structure from data:

| Color | Role | Example |
|---|---|---|
| **Purple** | Section header | `Camera Pose`, `Running Camera: CCS_FollowCamera` |
| **Teal** | Sub-header | `Camera Nodes (4)`, `Exposed Parameters (3)` |
| **Orange** | Ordinary content | Positions, node names, tags |
| **Yellow** | Exposed parameter / variable values | `FOV = 85.0`, `LookAtWeight = 0.75` |

Headers use the engine's large font; content uses the default size.

## Section-by-section

### Camera Pose

The top-level header. Prints the final, PCM-output pose the viewport is using this frame.

```
Camera Pose
    Position:  X=1234.56 Y=789.01 Z=123.45
    Rotation:  P=-10.00 Y=45.00 R=0.00
    FOV:       85.0
    Aspect:    1.778
```

- **Position / Rotation** are the `FComposableCameraPose` produced by the current evaluation (after transitions, modifiers, everything).
- **FOV** is `GetEffectiveFieldOfView()` — the pose's own FOV, not the PCM cache's.
- **Aspect** comes from `CurrentPOV.AspectRatio`, i.e. the final view info after Unreal's downstream composition.

If Position is `(0, 0, 0)` and FOV is `0`, no pose has been produced yet — the PCM is still in its pre-first-tick state, or the running camera is failing to produce a valid output.

### Running Camera

The camera currently at the head of the active context's evaluation tree.

```
Running Camera: CCS_FollowCamera
    Tag:  Gameplay.ThirdPerson.Follow
    Life: 2.35 / 3.00s remaining          ← only if transient
  Camera Nodes (4)
    [ 0] Receive Pivot Actor
    [ 1] Camera Offset
    [ 2] Look At
    [ 3] Field Of View
  Compute Nodes (2)
    [ 0] Compute Distance To Actor
    [ 1] Compute Position Between Actors
  Exposed Parameters (3)
    FOV                      = 85.0
    OffsetDistance           = 350.0
    LookAtWeight             = 0.75
  Variables (2)
    DistanceToTarget         = 342.12
    BumpTimer                = 1.23
```

- **Header** shows the type asset's name. If there's no type asset (rare — usually transient fallback cameras), it falls back to the camera's `CameraTag`, then to `(unknown)`.
- **Tag** is the camera's `CameraTag` gameplay tag. `(none)` means the type asset didn't declare one.
- **Life** only appears for transient cameras. Format is `Remaining / Total` seconds. Watch this tick down on a cinematic intro if you want to verify the auto-pop timer.
- **Camera Nodes** is the ordered evaluation chain on the running camera. Numbers are array indices. Empty slots (null nodes) are skipped in the display but counted into the chain position — so a gap in numbering means a node was nulled out during serialization.
- **Compute Nodes** is the same idea for compute nodes (non-pose-producing). The section only appears if there's at least one compute node — cameras with none just skip it.
- **Exposed Parameters** are the type asset's external parameters, each printed with its resolved runtime value. `(unresolved)` means the parameter is declared but has no offset in the runtime data block — which is a bug worth investigating.
- **Variables** lists internal and exposed variables together. Names come from `InternalVariableOffsets`; types are looked up in the merged map of internal + exposed variable declarations.

If there's no running camera, the whole body is replaced with `(none)` in orange.

### Context Stack & Evaluation Tree

Prints the context stack's own debug string, indented one level for consistency with the rest of the overlay.

```
Context Stack & Evaluation Tree
    [Context] Gameplay (active)
      └─ Director:  (type asset summary)
          └─ (evaluation tree summary)
    [Context] Cutscene (pending destroy)
      └─ (reference-leaf tree)
```

`UComposableCameraContextStack::BuildDebugString` supplies these lines. Check this section when a context you popped is still on the stack, or a `pending destroy` entry stays after its transition finishes.

### Camera Actions

A flat list of currently-active actions on the PCM.

```
Camera Actions
    ComposableCameraMoveToAction (camera-scoped)
    ComposableCameraRotateToAction (persistent)
```

Each entry shows the class name and whether `bOnlyForCurrentCamera` is true:

- `(camera-scoped)` stays bound to its original camera and can run while that camera blends out.
- `(persistent)` also binds to incoming cameras and keeps running until completion or cancellation.

`(none)` means the action list is empty.

See the [Blueprint API → Actions](../../user-guide/blueprint-api.md#actions) section for the lifetime model behind these flags.

### Modifiers

Printed by `BuildModifierDebugString`. Has two sub-sections:

#### All Modifiers

Registered modifiers are grouped by target node class. Each row shows the asset, priority, and tag query.

```
All Modifiers
    [Camera Node] ComposableCameraFieldOfViewNode:
        [Modifier] SprintFOV from [Asset] DA_Sprint with priority 10, query: All Cameras
        [Modifier] ZoomFOV from [Asset] DA_Zoom with priority 5, query: All Cameras
```

Check here first to confirm that `AddModifier` registered the asset.

#### Effective Modifiers

Each row shows the winner for a property on the running camera. A custom modifier that owns an entire node appears as `Whole Node`.

```
Effective Modifiers
    [Camera Node] ComposableCameraFieldOfViewNode:
        [Property] FieldOfView -> [Modifier] SprintFOV from [Asset] DA_Sprint with priority 10
```

In this example, both assets are registered, and `DA_Sprint` wins the `FieldOfView` override. For a modifier missing from **Effective Modifiers**, check its tag query, whether the running camera has the target node, and which asset owns the property.

## Tips

- **Toggle off with the same command.** `showdebug camera` is a toggle, not a switch — typing it again hides the overlay.
- **It's PIE-safe but not editor-safe.** The overlay requires a live PCM; it draws nothing in the editor viewport before PIE has started. Use it during gameplay, not asset authoring.
- **Build type matters.** `DisplayDebug` is stripped in Shipping builds. Debug, Development, and Test all print.
- **Other engine overlays still work.** You can combine `showdebug camera` with `showdebug ai`, `showdebug input`, etc. The plugin's overlay stacks below whatever engine overlay is already up.
- **Don't parse this output.** The format is for humans. If you need programmatic access to the same data, go through the subsystem directly — `PCM->RunningCamera`, `PCM->ContextStack`, `PCM->ModifierManager->GetModifierData()`.

## See also

- [Debug Panel & Dump Commands](debug-panel.md) — the richer CCS debug surfaces: `CCS.Debug.Panel`, `CCS.Debug.Viewport`, `CCS.Dump.*`
- [User Guide → Debugging](../../user-guide/debugging.md) — workflow guide covering all four debug surfaces and when to use each
- [Blueprint API](../../user-guide/blueprint-api.md) — how to query the same state programmatically
- [Context Stack](../../user-guide/concepts/context-stack.md) — the model behind the stack section
- [Modifiers](../../user-guide/concepts/modifiers.md) — the model behind the modifier resolution
