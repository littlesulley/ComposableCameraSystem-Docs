
# FComposableCameraCompiledLayout { #fcomposablecameracompiledlayout }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledLayout
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:464

Immutable compiled runtime artifact owned by [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) and shared via TSharedPtr<const FComposableCameraCompiledLayout> with active camera instances.

Eliminates:

1. Activation-time string parsing (DefaultValueOverride + InternalVariables + ExposedVariables) via pre-baked SeedStorageWithVariables / SeedStructSlotsWithVariables.
1. Per-frame GPinBindingCacheCS mutex lock and 3-4 TMap lookups per input pin via PinCopyOps.
1. Per-frame TMap lookups on SetOutputPinValue via OutputPinSlots.
1. Per-frame TMap / TSet lookups on SetVariable via pre-resolved Copy*Slot steps.
1. Per-frame UObject dispatch on stateless Math nodes via inline MathPayloads.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint64` | [`AuthoringFingerprint`](#authoringfingerprint)  |  |
| [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) | [`BaseLayoutDataBlock`](#baselayoutdatablock)  | Layout + DefaultValueOverride-seeded block (exact return template for BuildRuntimeDataLayout()). |
| `TArray< uint8 >` | [`SeedStorageWithVariables`](#seedstoragewithvariables)  | Pre-baked storage image with DefaultValueOverrides + InternalVariables + ExposedVariables already parsed. |
| `TArray< FInstancedStruct >` | [`SeedStructSlotsWithVariables`](#seedstructslotswithvariables)  |  |
| `TMap< int32, TObjectPtr< UObject > >` | [`SeedObjectRefsWithVariables`](#seedobjectrefswithvariables)  |  |
| `TBitArray` | [`ActiveCameraNodeMask`](#activecameranodemask)  | Pre-computed reachability masks so ConstructCameraFromTypeAsset allocates no TSet on activation. |
| `TBitArray` | [`ActiveComputeNodeMask`](#activecomputenodemask)  |  |
| `TBitArray` | [`LoweredInlineMathNodeMask`](#loweredinlinemathnodemask)  | Camera nodes lowered to pure inline MathPayloads (need zero runtime NodeEvaluator / UObject unless targeted by Modifiers/LiveEdit). |
| `bool` | [`bFilterOrphanCameraNodes`](#bfilterorphancameranodes)  |  |
| `bool` | [`bFilterOrphanComputeNodes`](#bfilterorphancomputenodes)  |  |
| `uint32` | [`NodeEvaluatorArenaBytes`](#nodeevaluatorarenabytes)  | Pre-calculated Arena slab footprint for all active non-lowered camera + compute node evaluators. |
| `uint32` | [`NodeEvaluatorMaxAlignment`](#nodeevaluatormaxalignment)  |  |
| TArray< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) > | [`PinCopyOps`](#pincopyops)  | Flat contiguous tables shared read-only by all instances of this camera type. |
| TArray< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) > | [`OutputPinSlots`](#outputpinslots)  |  |
| TArray< [`FComposableCameraCompiledNodeSpan`](FComposableCameraCompiledNodeSpan.md#fcomposablecameracompilednodespan) > | [`NodeSpans`](#nodespans)  |  |
| TArray< [`FComposableCameraCompiledMathPayload`](FComposableCameraCompiledMathPayload.md#fcomposablecameracompiledmathpayload) > | [`MathPayloads`](#mathpayloads)  |  |
| TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) > | [`CameraExecSteps`](#cameraexecsteps)  |  |
| TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) > | [`ComputeExecSteps`](#computeexecsteps)  |  |
| TArray< [`FComposableCameraCompiledResetOp`](FComposableCameraCompiledResetOp.md#fcomposablecameracompiledresetop) > | [`PerFrameVariableResetOps`](#perframevariableresetops)  |  |
| `bool` | [`bHasCompiledComputeChain`](#bhascompiledcomputechain)  |  |
| [`FGCMutex`](FGCMutex.md#fgcmutex) | [`GCReferenceMutex`](#gcreferencemutex)  |  |

---

#### AuthoringFingerprint { #authoringfingerprint }

```cpp
uint64 AuthoringFingerprint = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:466

---

#### BaseLayoutDataBlock { #baselayoutdatablock }

```cpp
FComposableCameraRuntimeDataBlock BaseLayoutDataBlock
```

Type: [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:469

Layout + DefaultValueOverride-seeded block (exact return template for BuildRuntimeDataLayout()).

---

#### SeedStorageWithVariables { #seedstoragewithvariables }

```cpp
TArray< uint8 > SeedStorageWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:472

Pre-baked storage image with DefaultValueOverrides + InternalVariables + ExposedVariables already parsed.

---

#### SeedStructSlotsWithVariables { #seedstructslotswithvariables }

```cpp
TArray< FInstancedStruct > SeedStructSlotsWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:473

---

#### SeedObjectRefsWithVariables { #seedobjectrefswithvariables }

```cpp
TMap< int32, TObjectPtr< UObject > > SeedObjectRefsWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:474

---

#### ActiveCameraNodeMask { #activecameranodemask }

```cpp
TBitArray ActiveCameraNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:477

Pre-computed reachability masks so ConstructCameraFromTypeAsset allocates no TSet on activation.

---

#### ActiveComputeNodeMask { #activecomputenodemask }

```cpp
TBitArray ActiveComputeNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:478

---

#### LoweredInlineMathNodeMask { #loweredinlinemathnodemask }

```cpp
TBitArray LoweredInlineMathNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:480

Camera nodes lowered to pure inline MathPayloads (need zero runtime NodeEvaluator / UObject unless targeted by Modifiers/LiveEdit).

---

#### bFilterOrphanCameraNodes { #bfilterorphancameranodes }

```cpp
bool bFilterOrphanCameraNodes = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:481

---

#### bFilterOrphanComputeNodes { #bfilterorphancomputenodes }

```cpp
bool bFilterOrphanComputeNodes = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:482

---

#### NodeEvaluatorArenaBytes { #nodeevaluatorarenabytes }

```cpp
uint32 NodeEvaluatorArenaBytes = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:485

Pre-calculated Arena slab footprint for all active non-lowered camera + compute node evaluators.

---

#### NodeEvaluatorMaxAlignment { #nodeevaluatormaxalignment }

```cpp
uint32 NodeEvaluatorMaxAlignment = 32
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:486

---

#### PinCopyOps { #pincopyops }

```cpp
TArray< FComposableCameraCompiledPinCopyOp > PinCopyOps
```

Type: TArray< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:489

Flat contiguous tables shared read-only by all instances of this camera type.

---

#### OutputPinSlots { #outputpinslots }

```cpp
TArray< FComposableCameraCompiledOutputPinSlot > OutputPinSlots
```

Type: TArray< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:490

---

#### NodeSpans { #nodespans }

```cpp
TArray< FComposableCameraCompiledNodeSpan > NodeSpans
```

Type: TArray< [`FComposableCameraCompiledNodeSpan`](FComposableCameraCompiledNodeSpan.md#fcomposablecameracompilednodespan) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:491

---

#### MathPayloads { #mathpayloads }

```cpp
TArray< FComposableCameraCompiledMathPayload > MathPayloads
```

Type: TArray< [`FComposableCameraCompiledMathPayload`](FComposableCameraCompiledMathPayload.md#fcomposablecameracompiledmathpayload) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:492

---

#### CameraExecSteps { #cameraexecsteps }

```cpp
TArray< FComposableCameraCompiledExecStep > CameraExecSteps
```

Type: TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:493

---

#### ComputeExecSteps { #computeexecsteps }

```cpp
TArray< FComposableCameraCompiledExecStep > ComputeExecSteps
```

Type: TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:494

---

#### PerFrameVariableResetOps { #perframevariableresetops }

```cpp
TArray< FComposableCameraCompiledResetOp > PerFrameVariableResetOps
```

Type: TArray< [`FComposableCameraCompiledResetOp`](FComposableCameraCompiledResetOp.md#fcomposablecameracompiledresetop) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:495

---

#### bHasCompiledComputeChain { #bhascompiledcomputechain }

```cpp
bool bHasCompiledComputeChain = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:496

---

#### GCReferenceMutex { #gcreferencemutex }

```cpp
FGCMutex GCReferenceMutex
```

Type: [`FGCMutex`](FGCMutex.md#fgcmutex)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:543

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| TConstArrayView< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) > | [`GetPinCopyOpsForNode`](#getpincopyopsfornode) `const` `inline` |  |
| TConstArrayView< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) > | [`GetOutputPinsForNode`](#getoutputpinsfornode) `const` `inline` |  |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-10) `inline` |  |

---

#### GetPinCopyOpsForNode { #getpincopyopsfornode }

`const` `inline`

```cpp
inline TConstArrayView< FComposableCameraCompiledPinCopyOp > GetPinCopyOpsForNode(int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:498

---

#### GetOutputPinsForNode { #getoutputpinsfornode }

`const` `inline`

```cpp
inline TConstArrayView< FComposableCameraCompiledOutputPinSlot > GetOutputPinsForNode(int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:508

---

#### AddReferencedObjects { #addreferencedobjects-10 }

`inline`

```cpp
inline void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:518
