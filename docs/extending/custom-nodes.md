# Custom Nodes

A camera node runs on the camera chain each frame. In C++, derive from `UComposableCameraCameraNodeBase` to read or update the pose.

## When to write a node

Write a node for a behavior that belongs in the graph, such as rotating in response to input, resolving collisions, or keeping a subject inside a screen-space bound. Use a [modifier](custom-modifiers.md) to retune an existing node and a [transition](custom-transitions.md) to blend two poses.

For a Blueprint node, choose **Blueprint Camera Node** (`ComposableCameraBlueprintCameraNode`) in **Pick Parent Class**, as shown below.

![[assets/images/Pasted image 20260426202816.png]]

## Choose where state lives

The graph stores shared node definitions. The callback example below works for custom UObject nodes through `FLegacyUObjectCameraNodeEvaluator`. Blueprint nodes use this path too. Use `GetWorld()`, `GetEvaluationContextOwner()` and `GetEvaluatedCameraPose()` for runtime context. `GetOwningCamera()` can be null in gameplay, patches, Sequencer and nested graphs. Release external resources in `OnTeardown` and avoid retaining the node as a live context after teardown.

Built-in C++ nodes use [FComposableCameraNodeEvaluator](../reference/api/structs/FComposableCameraNodeEvaluator.md). To provide the same native path, pair `COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_NODE_EVALUATOR()` in the public class with `COMPOSABLECAMERASYSTEM_DEFINE_CAMERA_NODE_EVALUATOR(NodeClass, EvaluatorClass)` in its implementation. Follow `UComposableCameraCameraOffsetNode` for typed pin bindings. Keep per-camera state in the evaluator, implement `OnTick` and reset history in `OnReset`. Report retained UObjects with `NeedsAddReferencedObjects` and `OnAddReferencedObjects`.

### Transfer motion history between native evaluators

Follow the [pivot nodes](../user-guide/transitions-and-blending.md#preserving-pivot-motion) when your native node needs continuity across Camera Type Asset activations.

1. Store an optional `FName` on the node template and return it from `GetStateTransferKey()`. Use a property that survives cooking. `NAME_None` opts out.
2. Override `OnStageStateTransfer(const FComposableCameraNodeEvaluator& Source)`. The evaluator matches unique top-level keys and exact node classes. The source must have ticked and the destination must still be waiting for its first tick. Legacy UObject wrappers are excluded.
3. Copy only compatible history, such as spring velocity. Keep the destination's settings. The source can retire immediately or continue ticking independently during a blend.
4. Validate the target on the first tick when upstream values are available. Clear staged history on a mismatch and on reset.

## The two-method contract

Override the `_Implementation` methods of these `BlueprintNativeEvent` hooks in C++. The base class calls them through `Initialize()` and `TickNode()`.

- `OnInitialize_Implementation()` — runs once after pin resolution and subobject pin value application, before the first tick. Read static configuration, preallocate buffers, cache references.
- `OnTickNode_Implementation(float DeltaTime, const FComposableCameraPose& CurrentPose, FComposableCameraPose& OutPose)` — runs every frame on the camera chain. Reads `CurrentPose`, writes `OutPose`. **Must not allocate.**

Declare custom C++ pins in `GetPinDeclarations_Implementation`. Match the property name and pin type so the runtime can bind the value.

## A minimal example

```cpp
// MyOffsetNode.h
#pragma once

#include "CoreMinimal.h"
#include "Nodes/ComposableCameraCameraNodeBase.h"
#include "MyOffsetNode.generated.h"

UCLASS(ClassGroup = ComposableCameraSystem, meta = (DisplayName = "My Offset"))
class MYPROJECT_API UMyOffsetNode : public UComposableCameraCameraNodeBase
{
    GENERATED_BODY()

public:
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "InputParameters")
    FVector Offset = FVector::ZeroVector;

protected:
    virtual void GetPinDeclarations_Implementation(
        TArray<FComposableCameraNodePinDeclaration>& OutPins) const override;
    virtual void OnInitialize_Implementation() override;
    virtual void OnTickNode_Implementation(
        float DeltaTime,
        const FComposableCameraPose& CurrentPose,
        FComposableCameraPose& OutPose) override;
};
```

```cpp
// MyOffsetNode.cpp
#include "MyOffsetNode.h"
#include "Cameras/ComposableCameraCameraBase.h"

void UMyOffsetNode::GetPinDeclarations_Implementation(
    TArray<FComposableCameraNodePinDeclaration>& OutPins) const
{
    FComposableCameraNodePinDeclaration Pin;
    Pin.PinName = TEXT("Offset");
    Pin.DisplayName = FText::FromString(TEXT("Offset"));
    Pin.Direction = EComposableCameraPinDirection::Input;
    Pin.PinType = EComposableCameraPinType::Vector3D;
    Pin.DefaultValueString = Offset.ToString();
    OutPins.Add(Pin);
}

void UMyOffsetNode::OnInitialize_Implementation()
{
    // One-time setup. Nothing to do here for a pure offset.
}

void UMyOffsetNode::OnTickNode_Implementation(
    float DeltaTime,
    const FComposableCameraPose& CurrentPose,
    FComposableCameraPose& OutPose)
{
    OutPose = CurrentPose;
    OutPose.Position += Offset;
}
```

Add **My Offset** to a Camera Type graph and wire its `Offset` pin. To build the same node in Blueprint, override **Tick Node** and add the offset to a copy of the incoming pose.

## Pins — what gets exposed, and how

**Reflection-driven inputs.** `TryMapPropertyToPinType` maps eligible `UPROPERTY` fields to input pins. Supported types include `bool`, `int32`, `float`, `double`, `FVector2D`, `FVector`, `FVector4`, `FRotator`, `FTransform`, `AActor*`, `UObject*`, reflected structs, and delegates.

**Custom output pins (via `GetPinDeclarations`).** If your node produces values other nodes consume (a computed pivot position, a resolved aim direction), declare them with `GetPinDeclarations_Implementation`:

```cpp
void UMyNode::GetPinDeclarations_Implementation(
    TArray<FComposableCameraNodePinDeclaration>& OutPins) const
{
    FComposableCameraNodePinDeclaration Pin;
    Pin.PinName = TEXT("ResolvedPivot");
    Pin.DisplayName = FText::FromString(TEXT("Resolved Pivot"));
    Pin.Direction = EComposableCameraPinDirection::Output;
    Pin.PinType = EComposableCameraPinType::Vector3D;
    OutPins.Add(Pin);
}
```

At runtime, read inputs with `GetInputPinValue<T>(PinName)` and write outputs with `SetOutputPinValue<T>(PinName, Value)` — both are templated on the pin type.

!!! warning "Pin name must match the `UPROPERTY` FName exactly"
    For reflection-driven pins, the pin's name is the `UPROPERTY` field name verbatim, *including* the `b` prefix on `bool`s. Mismatches between pin declarations and property names cause the Details panel to double-render the row — the UPROPERTY entry plus a plain-text fallback. Keep one declaration per pin.

## Subobject pins — `Instanced` subobjects auto-expose their fields

For an `Instanced` property such as an interpolator, the editor exposes the subobject's fields as pins on the parent node. For example, assigning an IIR interpolator to `PivotDampingNode.ForwardInterpolator` exposes `ForwardInterpolator.Speed`.

```cpp
UPROPERTY(EditAnywhere, Instanced, Category = "Damping")
TObjectPtr<UComposableCameraInterpolatorBase> Interpolator;
```

No extra code required — the editor walks the subobject tree, generates pins for each reflected field, and the runtime applies their values via `ApplySubobjectPinValues` before `OnInitialize` runs.

!!! warning "Subobject refs across different Outers must be `Transient`"
    If your `Instanced` `UPROPERTY` can end up pointing to a subobject whose `Outer` is not your node, mark the field `Transient`. Auto-promoted cross-outer references silently corrupt on save/load. This bites cross-asset wiring patterns specifically — within a single node asset you're fine.

## The hot-path rule (repeated because it matters)

`OnTickNode_Implementation` runs once per camera per frame, often for multiple cameras during a blend. It must not allocate. Concretely, inside tick:

- no `new` / `MakeShared` / `MakeUnique`
- no `TArray::Add` that can trigger reallocation, no `TMap::Add`, no `TSet::Add`
- no `FString::Printf` or `FString::Format`
- no `UObject` construction (`NewObject`, `CreateDefaultSubobject`)
- no blocking I/O, no logging at `Display`/`Warning` unless gated by a `WITH_EDITOR`-only debug flag

Preallocate in `OnInitialize_Implementation`. If you need a scratch buffer, store it as a `UPROPERTY(Transient)` with `Reserve()` called once during init, then `SetNumUninitialized()` in tick.

## Which input comes from where — default values, graph wiring, context parameters

A pin's actual value at tick time is resolved through a chain:

1. If the pin is wired to another node's output in the graph, that wins.
2. Otherwise, if the pin is bound to a camera *context variable* (e.g. `PlayerPawn` flowing through the whole chain), the context value wins.
3. Otherwise, the pin's authored default value (from the node's Details panel) is used.
4. If none of the above, the pin holds the `UPROPERTY`'s C++ default.

You don't handle this in your node — `GetInputPinValue<T>` always returns the resolved value. But know the chain exists so you can reason about "why is this node seeing this value at runtime".

## Compute nodes — the other flavor

If your work only needs to happen **once** at camera activation (a measured distance, an initial pose seed, setup data that should not run every frame), derive from `UComposableCameraComputeNodeBase` instead of `UComposableCameraCameraNodeBase`. Compute nodes run on the BeginPlay chain, override `ExecuteBeginPlay`, read inputs, write outputs, and their outputs are cached for the camera's lifetime.

```cpp
UCLASS()
class MYPROJECT_API UMyComputeNode : public UComposableCameraComputeNodeBase
{
    GENERATED_BODY()

public:
    virtual void ExecuteBeginPlay() override;
};
```

Use a compute node to capture a value at activation, such as the starting distance to a target. Use a camera node for a value that updates each frame.

## Folder placement

| File | Location |
|---|---|
| Header | `Source/ComposableCameraSystem/Public/Nodes/MyNode.h` |
| Source | `Source/ComposableCameraSystem/Private/Nodes/MyNode.cpp` |

Placement isn't cosmetic — the editor's palette and context menu walk the class hierarchy under `Nodes/`, and misplaced classes don't appear. If you're extending the plugin from a separate project module, follow the same `Public/Nodes` / `Private/Nodes` layout inside that module.

## Editor palette category

The camera graph editor groups nodes in the **Add Node** palette by a sub-menu category. Every node has a `PaletteCategory` field inherited from `UComposableCameraCameraNodeBase`:

```cpp
// UComposableCameraCameraNodeBase — inherited field
UPROPERTY(EditDefaultsOnly, Category = "Node Metadata", meta = (NoPinExposure))
FName PaletteCategory = TEXT("Misc");
```

The default is `"Misc"`. Set it to anything meaningful in your node's inline constructor — the schema reads the CDO at palette-build time and nests the menu entry under `Camera Nodes | <YourCategory>` automatically (UE honors `|` in `FEdGraphSchemaAction::Category` as a path delimiter):

```cpp
UCLASS(ClassGroup = ComposableCameraSystem, meta = (DisplayName = "My Offset"))
class MYPROJECT_API UMyOffsetNode : public UComposableCameraCameraNodeBase
{
    GENERATED_BODY()

public:
    UMyOffsetNode() { PaletteCategory = TEXT("Position"); }  // ← appears under "Camera Nodes | Position"
    // ...
};
```

For Blueprint nodes, open **Class Defaults → Node Metadata → Palette Category**. In the example below, `Custom1|Custom2` creates two nested categories.

![[assets/images/Pasted image 20260426202631.png]]

After compiling, look for **Node Test** under **Camera Nodes → Custom 1 → Custom 2**.

![[assets/images/Pasted image 20260426203042.png]]

The built-in nodes use these categories (pick whichever fits, or invent your own):

| Category | What lives there |
|---|---|
| `Pivot` | Nodes that establish or move the pivot point |
| `Position` | Camera position / offset operators |
| `Rotation` | Camera rotation operators (control rotate, auto-rotate, pivot-rotate) |
| `Framing` | Screen-space / look-at / framing constraints |
| `Optics` | FOV, filmback, lens, orthographic |
| `Focus & Effects` | Focus pull, post-process, filmgrain |
| `Collision & Occlusion` | Collision push, occlusion fade |
| `Post Process` | Full post-process override nodes |
| `Composition` | Mixing / blending camera sub-trees |
| `Math` | Numeric operators and precision conversions |
| `Misc` | Default — anything that doesn't fit the above |

!!! note "`NoPinExposure` keeps it off the graph"
    `PaletteCategory` is tagged `meta = (NoPinExposure)`, so it never appears as a pin in the camera graph even though it's a `UPROPERTY`. You never need to wire it.


## Node vs modifier — when to pick which

Add a node for new per-frame behavior, such as a custom collision trace. Use a [modifier](custom-modifiers.md) when gameplay only needs to change an existing node's settings, such as FOV while sprinting.

## Testing in isolation

A new node is straightforward to unit-test:

1. Construct a `UMyNode` via `NewObject`.
2. Set any `UPROPERTY` inputs directly.
3. Call `Initialize()` (the non-virtual wrapper) once.
4. Construct an `FComposableCameraPose` input, call `TickNode(DeltaTime, Input, Output)` repeatedly.
5. Assert on `Output`.

No PCM, no camera tree, no context stack required. Nodes are intentionally isolated.

---

*See also:* [Nodes Catalog](../reference/nodes.md) for the shipped set and what each does; [Custom Transitions](custom-transitions.md) and [Custom Modifiers](custom-modifiers.md) for the other two extension points; [Editor Hooks](editor-hooks.md) if you need more than the reflection-driven Details panel.
