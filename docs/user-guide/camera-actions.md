# Camera Actions

Use a camera action for a temporary move, rotation, or pitch reset. An action runs alongside the node chain, reads the current pose, and can write back a new one. Its lifetime is independent of the graph.

## When to use an action vs. a node or modifier

Actions fill the gap between nodes and modifiers:

- A **node** is always part of the camera's chain and runs every frame for the camera's lifetime. You can't easily add one at runtime or have it expire after two seconds.
- A **modifier** overrides a node's *parameters* conditionally. It doesn't run its own per-frame logic — it changes how an existing node behaves.
- An **action** runs its own per-frame logic, can be added and removed at runtime, and has built-in expiration. It's the right tool when you need a temporary, self-contained behavior that operates on the pose.

## The action contract

Every action is a `UComposableCameraActionBase` subclass (Blueprintable). It exposes two overridable hooks:

- **`CanExecute(DeltaTime, CurrentPose)`** — a predicate called each frame when the action's `ExpirationType` includes `Condition`. Return `false` to expire the action.
- **`OnExecute(DeltaTime, CurrentPose, OutPose)`** — the main logic. Reads the current camera pose, does its work, and writes `OutPose`. Called every frame the action is alive.

Both are `BlueprintNativeEvent`s, so you can implement them in C++ or Blueprint.
![[assets/images/Pasted image 20260416231056.png]]
![[assets/images/Pasted image 20260416231135.png]]
## Execution timing

Each action declares when it runs relative to the camera tick via `ExecutionType`:

| Value | When it runs |
|---|---|
| `PreCameraTick` | Before the camera's node chain evaluates |
| `PreNodeTick` | Immediately before a specific node evaluates (see below) |
| `PostNodeTick` | Immediately after a specific node evaluates (see below) |
| `PostCameraTick` | After the camera's node chain evaluates |

`PreCameraTick` and `PostCameraTick` apply to the entire camera pose. `PreNodeTick` and `PostNodeTick` are node-scoped — they bracket one specific node in the chain. This gives you surgical control: you can, for example, intercept the pose right before `PivotDampingNode` runs to inject an override, or read the post-damping pose right after it.

### Node-scoped execution (`PreNodeTick` / `PostNodeTick`)

When `ExecutionType` is `PreNodeTick` or `PostNodeTick`, you must also set **`TargetNodeClass`** — a `TSubclassOf<UComposableCameraCameraNodeBase>` that names which node to target. The match is **exact class** (same rule as the Modifier system): the action fires only when `Node->GetClass() == TargetNodeClass`, not for subclasses.

Set `TargetNodeClass` before adding the action. With no matching node, `OnExecute` never runs, but the action still follows its expiration rules.

**Pose mutation order.** Node-scoped actions receive the pose in-place — `CurrentCameraPose` and `OutCameraPose` reference the same slot. This means:

- A `PreNodeTick` action's writes are visible to the node that follows it.
- A `PostNodeTick` action sees the node's output and its writes carry forward to the next node in the chain.
- If multiple actions target the same node and timing, they fire in registration order.

**Setting `TargetNodeClass` in Blueprint.** The field is hidden in the Details panel unless `ExecutionType` is `PreNodeTick` or `PostNodeTick` (controlled by `EditConditionHides`). Switch the execution type first, then the class picker appears.

**Typical use cases:**

- Override a parameter mid-chain without permanently changing a node's configuration (e.g. force `FieldOfViewNode` to a specific FOV for one second after a hit).
- Read the pose at a known point in the chain for debug overlays or game logic without modifying it.
- Apply an additive impulse to the pivot right before `PivotDampingNode` so the damper absorbs it naturally.

## Expiration types

Actions expire through one or more of these modes (combinable as a bitmask):

| Flag | Behavior |
|---|---|
| `Instant` | Runs for exactly one frame, then expires |
| `Duration` | Runs for `Duration` seconds, then expires |
| `Manual` | Runs indefinitely until you call `ExpireAction()` from code |
| `Condition` | Runs until `CanExecute()` returns `false` |

You can combine flags — for example, `Duration | Condition` means the action expires when *either* the timer runs out *or* the condition fails, whichever comes first.

## Camera-scoped vs. persistent

Set **Only for Current Camera** to bind the action to the camera active when you add it. The action can still run on that camera while it is the source of a blend. Leave the flag off to carry the action to incoming cameras. Use the expiration settings to control when either kind stops.

## Adding and removing actions

In Blueprint, **Add Action** creates an action from a class. **Add Camera Action** starts from a [configured Action asset](blueprint-api.md#asset-backed-actions-and-modifiers). Pass the returned object to **Remove Action Instance** to stop that specific action. With `Manual` in its expiration mode, you can also call `ExpireAction()` on the object.

By default several instances can coexist. Set **Exclusive By Class** on an incoming action to expire existing matches of its class, including subclasses. For example, use this to restart a pitch reset on the next input. **Expire Action** by class also targets all matches. Use the returned object when only one should stop.

## Shipped actions

The plugin ships three concrete actions:

| Action | What it does |
|---|---|
| `MoveToAction` | Smoothly moves the camera to a target world position over the action's duration |
| `RotateToAction` | Smoothly rotates the camera to a target rotation over the action's duration |
| `ResetPitchAction` | Smoothly resets the camera's pitch to zero over the action's duration |
![[assets/images/Pasted image 20260416231359.png]]
All three are `PostCameraTick` by default — they apply their effect after the node chain, so they layer on top of whatever the camera normally does.

## Writing a custom action

Subclass `UComposableCameraActionBase` in C++ or Blueprint. Set `ExecutionType` and `ExpirationType` as defaults, override `OnExecute`, and optionally override `CanExecute` if you're using condition-based expiration. The action receives the PCM reference (`PlayerCameraManager`) automatically when added.

See [Custom Actions](../extending/custom-actions.md) for the full authoring recipe with a worked look-at-target example, and the [Actions API reference](../reference/api/actions/UComposableCameraActionBase.md) for the class interface. If you decide the behavior is better expressed as a parameter override on an existing node, see [Custom Modifiers](../extending/custom-modifiers.md) instead.
