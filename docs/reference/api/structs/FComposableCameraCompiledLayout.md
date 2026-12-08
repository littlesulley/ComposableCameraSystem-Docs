
# FComposableCameraCompiledLayout { #fcomposablecameracompiledlayout }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledLayout
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:320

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
| `bool` | [`bFilterOrphanCameraNodes`](#bfilterorphancameranodes)  |  |
| `bool` | [`bFilterOrphanComputeNodes`](#bfilterorphancomputenodes)  |  |
| TArray< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) > | [`PinCopyOps`](#pincopyops)  | Flat contiguous tables shared read-only by all instances of this camera type. |
| TArray< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) > | [`OutputPinSlots`](#outputpinslots)  |  |
| TArray< [`FComposableCameraCompiledNodeSpan`](FComposableCameraCompiledNodeSpan.md#fcomposablecameracompilednodespan) > | [`NodeSpans`](#nodespans)  |  |
| TArray< [`FComposableCameraCompiledMathPayload`](FComposableCameraCompiledMathPayload.md#fcomposablecameracompiledmathpayload) > | [`MathPayloads`](#mathpayloads)  |  |
| TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) > | [`CameraExecSteps`](#cameraexecsteps)  |  |
| TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) > | [`ComputeExecSteps`](#computeexecsteps)  |  |
| TArray< [`FComposableCameraCompiledResetOp`](FComposableCameraCompiledResetOp.md#fcomposablecameracompiledresetop) > | [`PerFrameVariableResetOps`](#perframevariableresetops)  |  |
| `bool` | [`bHasCompiledComputeChain`](#bhascompiledcomputechain)  |  |

---

#### AuthoringFingerprint { #authoringfingerprint }

```cpp
uint64 AuthoringFingerprint = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:322

---

#### BaseLayoutDataBlock { #baselayoutdatablock }

```cpp
FComposableCameraRuntimeDataBlock BaseLayoutDataBlock
```

Type: [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:325

Layout + DefaultValueOverride-seeded block (exact return template for BuildRuntimeDataLayout()).

---

#### SeedStorageWithVariables { #seedstoragewithvariables }

```cpp
TArray< uint8 > SeedStorageWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:328

Pre-baked storage image with DefaultValueOverrides + InternalVariables + ExposedVariables already parsed.

---

#### SeedStructSlotsWithVariables { #seedstructslotswithvariables }

```cpp
TArray< FInstancedStruct > SeedStructSlotsWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:329

---

#### SeedObjectRefsWithVariables { #seedobjectrefswithvariables }

```cpp
TMap< int32, TObjectPtr< UObject > > SeedObjectRefsWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:330

---

#### ActiveCameraNodeMask { #activecameranodemask }

```cpp
TBitArray ActiveCameraNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:333

Pre-computed reachability masks so ConstructCameraFromTypeAsset allocates no TSet on activation.

---

#### ActiveComputeNodeMask { #activecomputenodemask }

```cpp
TBitArray ActiveComputeNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:334

---

#### bFilterOrphanCameraNodes { #bfilterorphancameranodes }

```cpp
bool bFilterOrphanCameraNodes = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:335

---

#### bFilterOrphanComputeNodes { #bfilterorphancomputenodes }

```cpp
bool bFilterOrphanComputeNodes = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:336

---

#### PinCopyOps { #pincopyops }

```cpp
TArray< FComposableCameraCompiledPinCopyOp > PinCopyOps
```

Type: TArray< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:339

Flat contiguous tables shared read-only by all instances of this camera type.

---

#### OutputPinSlots { #outputpinslots }

```cpp
TArray< FComposableCameraCompiledOutputPinSlot > OutputPinSlots
```

Type: TArray< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:340

---

#### NodeSpans { #nodespans }

```cpp
TArray< FComposableCameraCompiledNodeSpan > NodeSpans
```

Type: TArray< [`FComposableCameraCompiledNodeSpan`](FComposableCameraCompiledNodeSpan.md#fcomposablecameracompilednodespan) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:341

---

#### MathPayloads { #mathpayloads }

```cpp
TArray< FComposableCameraCompiledMathPayload > MathPayloads
```

Type: TArray< [`FComposableCameraCompiledMathPayload`](FComposableCameraCompiledMathPayload.md#fcomposablecameracompiledmathpayload) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:342

---

#### CameraExecSteps { #cameraexecsteps }

```cpp
TArray< FComposableCameraCompiledExecStep > CameraExecSteps
```

Type: TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:343

---

#### ComputeExecSteps { #computeexecsteps }

```cpp
TArray< FComposableCameraCompiledExecStep > ComputeExecSteps
```

Type: TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:344

---

#### PerFrameVariableResetOps { #perframevariableresetops }

```cpp
TArray< FComposableCameraCompiledResetOp > PerFrameVariableResetOps
```

Type: TArray< [`FComposableCameraCompiledResetOp`](FComposableCameraCompiledResetOp.md#fcomposablecameracompiledresetop) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:345

---

#### bHasCompiledComputeChain { #bhascompiledcomputechain }

```cpp
bool bHasCompiledComputeChain = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:346

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| TConstArrayView< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) > | [`GetPinCopyOpsForNode`](#getpincopyopsfornode) `const` `inline` |  |
| TConstArrayView< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) > | [`GetOutputPinsForNode`](#getoutputpinsfornode) `const` `inline` |  |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-7) `inline` |  |

---

#### GetPinCopyOpsForNode { #getpincopyopsfornode }

`const` `inline`

```cpp
inline TConstArrayView< FComposableCameraCompiledPinCopyOp > GetPinCopyOpsForNode(int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:348

---

#### GetOutputPinsForNode { #getoutputpinsfornode }

`const` `inline`

```cpp
inline TConstArrayView< FComposableCameraCompiledOutputPinSlot > GetOutputPinsForNode(int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:358

---

#### AddReferencedObjects { #addreferencedobjects-7 }

`inline`

```cpp
inline void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:368
