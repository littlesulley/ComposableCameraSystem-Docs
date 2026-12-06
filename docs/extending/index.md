---
title: Extending
---

# Extending the Plugin

Choose an extension point based on what you want the camera to do.

## What to write, and when

| You want… | Write a… | Why |
|---|---|---|
| A behavior that belongs in the camera graph | [Custom Node](custom-nodes.md) | Read player input, steer the pose, or resolve collision. |
| A blend between two camera poses | [Custom Transition](custom-transitions.md) | Define easing, an arc, or a momentum-aware move. |
| A runtime change to existing node properties | [Custom Modifier](custom-modifiers.md) | Widen FOV on sprint or change damping while aiming. |
| A temporary effect with its own lifetime | [Custom Action](custom-actions.md) | Play a one-shot move, timed turn, or pitch reset. |

Reflection covers ordinary pins and Details fields. For custom Slate widgets, Details rows, or K2 pins, see [Editor Hooks](editor-hooks.md).

## Prerequisites

You should be comfortable with:

- UE's reflection system (`UCLASS`, `USTRUCT`, `UPROPERTY`, `UFUNCTION`, their metadata specifiers).
- Instanced UObject subobjects and how `DefaultToInstanced` interacts with `EditInlineNew`.
- The plugin's three-module layout (`ComposableCameraSystem` runtime, `ComposableCameraSystemEditor`, `ComposableCameraSystemUncookedOnly`).

If you're extending the editor (slate widgets, K2 node customizations, graph schema rules), you should also be comfortable with `FAssetEditorToolkit`, `IDetailCustomization`, and UE's `UEdGraph` APIs.

## Where your code goes

Placement follows the runtime module's subfolder convention:

| Extension type | Header location | Source location |
|---|---|---|
| Custom camera node | `Source/ComposableCameraSystem/Public/Nodes/MyNode.h` | `Source/ComposableCameraSystem/Private/Nodes/MyNode.cpp` |
| Custom compute node | same folder, derives from `UComposableCameraComputeNodeBase` | same folder |
| Custom transition | `Source/ComposableCameraSystem/Public/Transitions/MyTransition.h` | `Source/ComposableCameraSystem/Private/Transitions/MyTransition.cpp` |
| Custom modifier | `Source/ComposableCameraSystem/Public/Modifiers/MyModifier.h` | `Source/ComposableCameraSystem/Private/Modifiers/MyModifier.cpp` |
| Custom action | `Source/ComposableCameraSystem/Public/Actions/MyAction.h` | `Source/ComposableCameraSystem/Private/Actions/MyAction.cpp` |

Do not scatter these into `Core/` or `Utils/`. The runtime reflection registration and the editor's palette / context menu both walk the whole `UComposableCameraCameraNodeBase` / `UComposableCameraTransitionBase` / `UComposableCameraModifierBase` hierarchies, so your new class will be picked up automatically once it's in the right folder and compiled.

## Hard rules

- **The evaluation hot path must not allocate.** Inside `OnTickNode`, `OnEvaluate`, or `ApplyModifier`, no `new`, no `TArray::Add`, no `TMap::Add`, no `FString` formatting, no `MakeShared`. Preallocate in `OnInitialize` / `OnBeginPlay`, reuse buffers.
- **`UPROPERTY`-ed object references must use `TObjectPtr<T>`.** Not raw `UObject*`.
- **Use the plugin's log categories.** `LogComposableCameraSystem` for runtime, `LogComposableCameraSystemEditor` for editor. Do not use `LogTemp`.

## Reading the recipes

Each recipe includes API hooks and examples you can try on its own.

- [Custom Nodes](custom-nodes.md) covers initialization, tick hooks, reflected pins, and subobject pins.
- [Custom Transitions](custom-transitions.md) covers lifecycle, velocity, and a bounce-and-settle example.
- [Custom Modifiers](custom-modifiers.md) walks through a sprint FOV override.
- [Custom Actions](custom-actions.md) covers timing, expiration, and a look-at-target example.
- [Editor Hooks](editor-hooks.md) covers custom editor widgets and integrations.
