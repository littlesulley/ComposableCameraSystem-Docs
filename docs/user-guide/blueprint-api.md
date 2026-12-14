# Blueprint API

Start a camera with **Activate Camera**. Use the other CCS Blueprint nodes to end a context, change modifiers, or start an action.

## Activate Camera (K2 node)

This is the primary way gameplay code starts a camera. Right-click in any Blueprint graph and search **Activate Camera** — the node is registered under *ComposableCameraSystem*.
![[assets/images/Pasted image 20260416223700.png]]
The node uses the selected asset to offer typed parameter pins and compiles to `UComposableCameraBlueprintLibrary::ActivateComposableCameraFromTypeAsset`.

### Pin layout

The node has a fixed set of always-visible pins:

| Pin | Type | Purpose |
|---|---|---|
| *Exec in / out* | — | Standard flow-of-control |
| **Player Index** | `int32` | Which player the camera belongs to (default `0`) |
| **Camera Type Asset** | `UComposableCameraTypeAsset*` | The asset to activate |
| **Context Name** | `FName` | Which context to activate into; dropdown sourced from **Project Settings → ComposableCameraSystem → Context Names**. Leave `None` to activate in the current top context. If the named context isn't yet on the stack, activation **auto-pushes** it — there is no separate "Push Camera Context" function. |
| **Transition Override** | `UComposableCameraTransitionDataAsset*` | Optional — wins over every other transition tier |
| **Activation Params** | `FComposableCameraActivateParams` | Control the initial pose, [pivot history](transitions-and-blending.md#preserving-pivot-motion), source freezing and transient lifetime. |
| **Return Value** | `UComposableCameraInstance*` | Bind [transition events](#transition-events) on this instance. Check validity first. A rejected request can return null or leave the previous camera running. |

Below those, the node generates **dynamic pins** based on the selected Camera Type Asset.

### Dynamic pins — opt-in, not "show everything"

The dynamic-pin set works on an *opt-in* model:

- **Required exposed parameters** (`bRequired == true` on the asset) are always present. You cannot remove them — missing a required parameter is a fatal activation error.
- **Non-required parameters and exposed variables** are hidden by default. You opt in per-name via the node's right-click context menu → **Add Override Pin → {name}**. Each opted-in pin appears under an *Overrides* advanced-pin section.
![[assets/images/Pasted image 20260416223743.png]]
This means a camera type with 15 exposed knobs doesn't spam your Blueprint graph with 15 pins. You surface only the ones you actually want to set; the rest fall back to the asset's authored default.

Opted-in pins can be removed at any time via right-click on the pin → **Remove Override Pin**. Required pins don't offer that option.
![[assets/images/Pasted image 20260416223815.png]]
### Pin value resolution at activation

The node writes supplied values to a typed `FComposableCameraParameterBlock`. An omitted optional input keeps its authored default. Variables start from their typed `InitialValueBag` unless overridden. For a DataTable activation the row supplies the intermediate defaults.

To edit one member of a struct, use **Split Struct Pin**. The compiler keeps connected children and edited child defaults. Exposed names have room for 1,007 TCHARs after the K2 prefix. A long name can fit on the root pin but leave too little room for a member suffix. Pass the whole struct or shorten the exposed name, refresh the Blueprint and reconnect any orphaned children.

### Auto-refresh when the asset changes

If you edit the underlying type asset (add a new exposed parameter, flip one to required, rename an entry) while the Blueprint that references it is open, the K2 node reconstructs itself live — subscribing to `OnObjectPropertyChanged` keeps the node's pin set in sync with the asset without needing to reopen the Blueprint. Orphans (override names that no longer exist on the asset) are automatically removed during refresh.

## Transition events

Use **On Transition Started**, **On Transition Completed** and **On Transition Interrupted** to follow a blend. Choose where to bind based on what should react.

- **One camera.** Drag from **Activate Camera → Return Value**, select **Bind Event to On Transition Started** and connect a custom event. Repeat for completion and interruption. Bind immediately on the success path, before any delay. The start is queued, so the new instance can hear its own entry.
- **All blends for one player.** [Get the Composable Camera Player Camera Manager](#resolving-the-pcm) for that player and bind the same three events once. This also covers context changes and automatic camera selection.

For example, to show a title when the cutscene camera settles, break the [Event struct](../reference/api/structs/FComposableCameraTransitionEvent.md) in each handler on the cutscene instance.

1. On **Started**, check for `Role = Target` and `ContextName = Cutscene`. Save `TransitionId`.
2. On **Completed**, show the title only if the ID matches the saved entry. Clear the saved ID.
3. On **Interrupted**, clear the matching ID without showing the title. Handle an intentional cut directly in the activation flow. A first camera or a cut produces no new start or completion.

Each player manager assigns its own IDs. A return blend has a new ID, the resumed context's name and, on the outgoing cutscene camera, `Role = Source`. If one instance fills both roles, it gets a single notification with `SourceAndTarget`. A manager binding always sees `Manager`.

`SourceName`, `TargetName`, `TransitionClass` and `Duration` describe the blend when installed. Use the names for logging. Check `SourceCamera` and `TargetCamera` before using them because either weak reference can expire by delivery. See [how overlapping blends deliver events](transitions-and-blending.md#tracking-overlapping-blends).

## Activate from DataTable

For data-driven camera configuration — AI selection tables, preset-driven cinematic triggers, designer-tunable camera libraries without Blueprint edits — the plugin ships a second K2 node: **Activate Camera From Data Table**.
![[assets/images/Pasted image 20260416225108.png]]
Each DataTable row is a `FComposableCameraParameterTableRow` carrying:

- `CameraType` — soft reference to the type asset to activate.
- `ContextName` — which context to push into (or `NAME_None` for the current top).
- `TransitionOverride` — optional `UComposableCameraTransitionDataAsset`.
- `ActivationParams` — pose preservation, transient flag, lifetime.
- `Parameters` (**Exposed Parameters**) — typed overrides in `FComposableCameraExposedParameterValues::PropertyBag`. Omitted fields keep the Camera Type Asset defaults.
![[assets/images/Pasted image 20260416225348.png]]
The K2 node takes a DataTable and a row name (both driven by specialized pin widgets — the DataTable picker filters to row structs of type `FComposableCameraParameterTableRow`, and the row-name pin refreshes live as you edit the selected DataTable). At compile, it calls through to `ActivateComposableCameraFromDataTable` on the library.

Designers can edit rows inline in the DataTable editor with a typed per-parameter UI — each row renders with typed value widgets for every exposed parameter *and* every exposed variable of the selected camera type, so you get numeric spinners, vector field rows, checkboxes, and struct detail views rather than a raw string map.

### Override pins — per-call-site adjustments

The DataTable K2 node supports the same **opt-in override pin** model as the regular `Activate Camera` node. The DataTable row provides the base configuration, and override pins on the K2 node let you adjust individual values at each call site without modifying the row.

- **Required exposed parameters** (`bRequired == true` on the type asset) are always present as pins on the node — just like the regular activation node.
- **Non-required parameters and exposed variables** are hidden by default. Opt in per-name via the node's right-click context menu → **Add Override Pin → {name}**. Each opted-in pin appears under an *Overrides* advanced-pin section.
- **Override values take precedence over row values.** If you connect a value to an override pin, it replaces the corresponding row value. An untouched required pin keeps the row value.
- **Opted-in pins can be removed** at any time via right-click on the pin → **Remove Override Pin**. Required pins don't offer that option.

This is useful when a DataTable defines the base camera preset (camera type, context, transition, default parameters) but one particular call site needs a tweak — for example, a specific trigger that activates the same cinematic row but with a different `FocusActor` or a tighter `FieldOfView`. Rather than duplicating the row, add an override pin for just that parameter.

### Auto-refresh when the asset changes

If you edit the underlying type asset (add a new exposed parameter, flip one to required, rename an entry) while the Blueprint that references it is open, the DataTable K2 node reconstructs itself live — just like the regular activation node. Override names that no longer exist on the asset are automatically cleaned up. You can also manually trigger this via right-click → **Clean Up Orphan Overrides**.

## Automatic camera selection

Use the [Camera Auto-Director](auto-director.md) on a Pawn or PlayerController to select a Camera Type Asset or a DataTable row each frame. Drive it with **Set Camera State Tag Active** and listen for **On Active Rule Changed**.

## Camera Patch nodes

Choose a Patch Type Asset to expose typed inputs on these nodes.

| Blueprint node | Use it for | Result |
|---|---|---|
| **Add Camera Patch** | One effect in the active or named context | A patch handle |
| [**Request Camera Patch This Frame**](camera-patches.md#continuous-patches) | A continuous effect requested each frame. Clear **Global Patch** to target a context. | The effect starts to fade when requests stop. No handle is returned. |
| [**Add World Camera Patch (Spatial Shake)**](camera-patches.md#world-shakes) | A spatial event whose strength follows each accepted camera's distance from the epicenter | **Affected Players** (integer) and **Patch Handles** (one per affected local player) |

Save **Patch Handles** in an array variable. Pass it to [**Expire World Camera Patch**](camera-patches.md#stopping-a-world-shake) to stop the group, or pass one element to **Expire Camera Patch**. Out-of-range and ignored requests contribute to neither output. Older graphs keep their integer connections when the node loads. Leave the array unwired to collect only the count.

For a reusable emitter, add a **Composable Camera Shake Source** component to an actor and call **Start Camera Shake**, **Start Camera Patch Shake** or **Stop All Camera Shakes**.

## Blueprint function library

`UComposableCameraBlueprintLibrary` provides static functions for camera control. Nodes that resolve a player use a world context such as an Actor or Component. The Patch expiration nodes resolve the manager from the supplied handles.

Check the player input on each node. **Activate Camera** and **Add Camera Patch** take a player index. Context, action and modifier calls can take a resolved player camera manager (PCM).

### Resolving the PCM
![[assets/images/Pasted image 20260416225500.png]]
```cpp
AComposableCameraPlayerCameraManager* PCM =
    UComposableCameraBlueprintLibrary::GetComposableCameraPlayerCameraManager(
        WorldContextObject, /*PlayerIndex*/ 0);
```

Returns `nullptr` if the player index is out of range or the PCM isn't a `AComposableCameraPlayerCameraManager` (the plugin wasn't [enabled correctly](../getting-started/enabling-plugin.md) on the GameMode/PlayerController).

### Context control
![[assets/images/Pasted image 20260416225756.png]]

| Function | Signature | Purpose |
|---|---|---|
| `TerminateCurrentCamera` | `(WorldContextObject, PCM, TransitionOverride?, ActivationParams?)` | Pops the active top context back to whatever's below it, blending out. The base context is protected — pop of the last remaining context is a no-op. |
| `PopCameraContext` | `(WorldContextObject, PCM, ContextName, TransitionOverride?, ActivationParams?)` | Pops a specific named context. If it's the active top, the previous context resumes with the transition. If it's not the top, it's removed from the stack immediately (no transition runs — there was no blend to perform). |
| `GetCameraContextStackDepth` | `(WorldContextObject, PCM) → int32` | Current depth of the stack (`1` = base only). |
| `GetActiveContextName` | `(WorldContextObject, PCM) → FName` | Name of the top context. |

There is no separate **Push Camera Context** function — pushes happen implicitly through `Activate Camera` when you pass a `ContextName` that isn't currently on the stack.

### Modifiers

The screenshot shows the original **Add Modifier** library node next to **Remove Modifier**. In new graphs, use [Add Camera Modifier](#asset-backed-actions-and-modifiers).

![[assets/images/Pasted image 20260416225819.png]]

| Function | Signature | Purpose |
|---|---|---|
| `AddModifier` | `(WorldContextObject, PCM, ModifierAsset)` | Adds a `UComposableCameraNodeModifierDataAsset` to the PCM's modifier manager. Matching assets either reactivate the current camera or mutate checked values in place, depending on `ApplyMode`. |
| `RemoveModifier` | `(WorldContextObject, PCM, ModifierAsset)` | Removes a previously-added modifier asset and uses the matching camera-pose or value transition for that apply mode. |

Modifiers target a node class — see [Concepts → Modifiers](concepts/modifiers.md) for the full semantics, including priority and tag scoping.

### Actions
![[assets/images/Pasted image 20260416225855.png]]

| Function | Signature | Purpose |
|---|---|---|
| `AddAction` | `(WorldContextObject, PCM, ActionClass, bOnlyForCurrentCamera = false) → UComposableCameraActionBase*` | Creates an action from a class. Enable `bOnlyForCurrentCamera` to keep it bound to the current camera. |
| `ExpireAction` | `(WorldContextObject, PCM, ActionClass)` | Requests expiration for all actions of that class and its subclasses. |
| `RemoveActionInstance` | `(Action)` | Removes the specific instance returned by an add node. |

Built-in actions include `MoveToAction`, `RotateToAction`, and `ResetPitchAction`. Each call creates a separate instance. An incoming action with `bExclusiveByClass` requests expiration of existing matches. Keep the return value for **Remove Action Instance**. If the action uses `Manual` expiration, you can also call **Expire Action** on the returned object.

### Asset-backed actions and modifiers

**Add Camera Action** copies the template in a Composable Camera Action asset on each call. Select the asset directly on the node to see optional pins for supported action properties. Connected pins override the copy and unconnected pins keep the asset defaults.

**Add Camera Modifier** uses the values configured on its Modifier asset. Both nodes take a Player Camera Manager and accept a literal or variable asset reference.

### Context name dropdowns
![[assets/images/Pasted image 20260416225927.png]]
The `ContextName` pin on the `Activate Camera` K2 node and the `ContextName` parameter on `PopCameraContext` use `UPARAM(meta=(GetOptions="ComposableCameraSystem.ComposableCameraProjectSettings.GetContextNames"))` — Blueprint's dropdown is sourced live from **Project Settings → ComposableCameraSystem → Context Names**. Adding a new context in project settings makes it available in the dropdown without recompiling anything.

## Typical patterns

### Activate a gameplay camera on `BeginPlay`

```
Event BeginPlay
  └─> Activate Camera
        Player Index: 0
        Camera Type:  CT_ThirdPersonFollow
        Context Name: None                (activates in base context)
        Pivot Actor:  Self
```

Because the base context (index 0 in **Project Settings → Context Names**) is initialized by the PCM in `InitializeFor` (before any actor's `BeginPlay`), it's always safe to activate into it on `BeginPlay`.

### Push a cinematic

```
On Trigger Entered
  └─> Activate Camera
        Player Index:        0
        Camera Type:         CT_Cinematic_HeroIntro
        Context Name:        Cutscene                 (a declared context)
        Transition Override: None
```

Activation pushes `Cutscene`. During the entry blend, a [reference leaf](concepts/evaluation-tree.md) can keep the gameplay view moving. Once that blend finishes, the gameplay tree stays suspended until needed again. When the cutscene ends, call `TerminateCurrentCamera` to return using the [usual transition rules](transitions-and-blending.md#five-tier-resolution-chain-in-practice).

```
On Cutscene Finished
  └─> Get Composable Camera Player Camera Manager (Index 0) ─┐
  └─> Terminate Current Camera (PCM: ↑, TransitionOverride: None)
```

### Sprint FOV modifier

```
On Sprint Started
  └─> Get Composable Camera Player Camera Manager (Index 0) ─┐
  └─> Add Camera Modifier (PCM: ↑, Modifier Asset: DA_SprintFOVModifier)

On Sprint Ended
  └─> Get Composable Camera Player Camera Manager (Index 0) ─┐
  └─> Remove Modifier (PCM: ↑, Modifier Asset: DA_SprintFOVModifier)
```

The modifier data asset wraps one or more `UComposableCameraModifierBase` entries targeting `FieldOfViewNode`. In Node Type mode, check `FieldOfView` and set the sprint value on the node template. `ApplyMode = ReactivateCamera` blends through a camera transition; `ApplyMode = ModifyExistingInstance` keeps the same camera and blends the FOV value through the asset's value transition.

## Calling from C++

All the library functions are also usable from C++. The include path is:

```cpp
#include "Utils/ComposableCameraBlueprintLibrary.h"

AComposableCameraPlayerCameraManager* PCM =
    UComposableCameraBlueprintLibrary::GetComposableCameraPlayerCameraManager(this, 0);

UComposableCameraBlueprintLibrary::AddModifier(this, PCM, MyModifier);
```

From C++, use `ActivateNewCameraFromTypeAsset` on the PCM with a parameter block. Both the Blueprint and C++ paths return a [camera instance](../reference/api/uobjects-other/UComposableCameraInstance.md). The instance owns an evaluator that runs the compiled graph. Mixing and Sub-Graph nodes evaluate their children internally.
