# Actions

An action runs alongside the camera's node chain and can change its pose. Use one for a temporary move, a timed rotation, or a pitch reset after a cutscene. The table shows how actions relate to [nodes](../../reference/nodes.md) and [modifiers](modifiers.md).

## The three tools compared

| | Node | Modifier | Action |
|---|---|---|---|
| **Runs its own per-frame logic** | Yes | No (overrides parameters) | Yes |
| **Part of the permanent chain** | Yes | No (targets a node class) | No |
| **Added / removed at runtime** | No | Yes | Yes |
| **Has built-in expiration** | No | No | Yes |

If your behavior is permanent and produces or transforms a pose, it's a **node**. If it conditionally tweaks how an existing node behaves, it's a **modifier**. If it's temporary, self-contained, and should auto-expire, it's an **action**.

## How actions work

Every action is a `UComposableCameraActionBase` subclass with two overridable hooks:

- **`CanExecute(DeltaTime, CurrentPose)`** — a predicate, called each frame when the action uses condition-based expiration. Return `false` to expire.
- **`OnExecute(DeltaTime, CurrentPose, OutPose)`** — the main logic. Reads the current pose, does its work, and writes the modified pose back.

An action can run before or after the whole camera tick, or around a node of a chosen class. Its expiration mode controls when it stops.

- `Instant` — one frame, then done.
- `Duration` — runs for a fixed number of seconds.
- `Manual` — runs until you call `ExpireAction()`.
- `Condition` — runs until `CanExecute()` returns `false`.

These flags combine as a bitmask — `Duration | Condition` means "whichever limit is hit first".

## Camera-scoped vs. persistent

The `bOnlyForCurrentCamera` flag controls whether the action survives a camera switch:

- **Camera-scoped** — it stays with the camera active when you add it, including while that camera supplies a transition's source pose.
- **Persistent** — the action follows camera switches.

## Shipped actions

The plugin ships three ready-to-use actions:

| Action | What it does |
|---|---|
| `MoveToAction` | Smoothly moves the camera to a target world position over the action's duration |
| `RotateToAction` | Smoothly rotates the camera to a target rotation over the action's duration |
| `ResetPitchAction` | Smoothly resets the camera's pitch to zero over the action's duration |

All three default to `PostCameraTick` — they layer on top of whatever the node chain produces.

## Adding and removing actions

From Blueprint, use `Add Action` and `Expire Action` on `UComposableCameraBlueprintLibrary` (see [Blueprint API](../blueprint-api.md#actions)). From C++, call the same library or go through the PCM directly.

Multiple instances of a class can be active together unless the incoming action enables **Exclusive By Class**. Use **Remove Action Instance** with the object returned by the add node to stop just that instance.

## In summary

Choose the execution point and expiration rule when you author the action. Use current-camera scope to keep the effect on one camera.

For the full authoring guide (including how to write custom actions), see [Camera Actions](../camera-actions.md). For the C++ class interface, see [`UComposableCameraActionBase`](../../reference/api/actions/UComposableCameraActionBase.md).
