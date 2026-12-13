# ShowDebug

Open the console in PIE or a Development build and run:

```
showdebug camera
```

The overlay in the upper-left shows the final pose, running camera, context stack, active actions, and modifiers. Run the command again to hide it. The output comes from `AComposableCameraPlayerCameraManager::DisplayDebug`.

For the [Slate HUD](debug-panel.md), use `CCS.Debug.Panel 1`. Its **Running Camera · Nodes** card shows execution order and output values. The `showdebug camera` overlay below lists camera and compute slots separately. To copy the full state, use `CCS.Dump.All`.

![ShowDebug overlay with the camera sections highlighted](../assets/images/Pasted image 20260417083751.png)

*The highlighted area contains the CCS sections. This older capture shows a single Tag. Current builds list all camera tags under Tags.*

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
    Tags: Gameplay.ThirdPerson.Follow
    Life: 2.35 / 3.00s remaining          ← only if transient
  Camera Nodes (4)
    [ 0] ComposableCameraReceivePivotActorNode
    [ 1] ComposableCameraPivotOffsetNode
    [ 2] ComposableCameraLookAtNode
    [ 3] ComposableCameraFieldOfViewNode
  Compute Nodes (1)
    [ 0] ComposableCameraComputePositionBetweenActorsNode
  Exposed Parameters (3)
    FOV                      = 85.0
    OffsetDistance           = 350.0
    LookAtWeight             = 0.75
  Variables (2)
    DistanceToTarget         = 342.12
    BumpTimer                = 1.23
```

- **Header** shows the source asset's name, falling back to its camera tags and then `(unknown)`.
- **Tags** lists the runtime camera tags. An empty container displays `(none)`.
- **Life** shows remaining and total seconds for transient cameras.
- **Camera Nodes** lists the class name for each populated evaluator slot. The indices can have gaps. To verify execution order, run `CCS.Dump.Camera`.
- **Compute Nodes** uses separate slot indices and appears only when populated.
- **Exposed Parameters** are the type asset's external parameters, each printed with its resolved runtime value. `(unresolved)` means the parameter is declared but has no offset in the runtime data block — which is a bug worth investigating.
- **Variables** lists internal and exposed variables together. Names come from `InternalVariableOffsets`; types are looked up in the merged map of internal + exposed variable declarations.

If there's no running camera, the whole body is replaced with `(none)` in orange.

### Context Stack & Evaluation Tree

The manager reads `UComposableCameraContextStack::BuildDebugSnapshot` and lists live contexts from the active context down to the base. Look for the arrow on the active row. Each live context shows its running camera, last pose and evaluation tree. A popped context can remain under **Pending Destroy** while a blend still references it.

```
Context Stack & Evaluation Tree
    Context Stack (depth: 1, pending destroy: 1)
    -> [0] Gameplay [base]
        Running Camera: CCS_FollowCamera
        Last Pose: ...
        Evaluation Tree:
            [Transition] Smooth  50%  (0.20/0.40s)
                [RefLeaf] snapshot of Cutscene
                [Leaf] CCS_FollowCamera
    Pending Destroy:
       [pending] Cutscene
```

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
- **For C++ queries**, call `PCM->GetRunningCamera()`, `PCM->GetContextStack()` or `PCM->GetModifierManager()` and check the returned pointer before reading its state.

## See also

- [Debug Panel & Dump Commands](debug-panel.md) — the richer CCS debug surfaces: `CCS.Debug.Panel`, `CCS.Debug.Viewport`, `CCS.Dump.*`
- [User Guide → Debugging](../../user-guide/debugging.md) — choose a tool for live or recorded inspection
- [Blueprint API](../../user-guide/blueprint-api.md) — how to query the same state programmatically
- [Context Stack](../../user-guide/concepts/context-stack.md) — the model behind the stack section
- [Modifiers](../../user-guide/concepts/modifiers.md) — the model behind the modifier resolution
