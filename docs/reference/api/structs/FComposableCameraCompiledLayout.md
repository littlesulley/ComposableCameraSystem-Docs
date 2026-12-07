
# FComposableCameraCompiledLayout { #fcomposablecameracompiledlayout }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledLayout
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:310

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
| `bool` | [`bHasCompiledComputeChain`](#bhascompiledcomputechain)  |  |

---

#### AuthoringFingerprint { #authoringfingerprint }

```cpp
uint64 AuthoringFingerprint = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:312

---

#### BaseLayoutDataBlock { #baselayoutdatablock }

```cpp
FComposableCameraRuntimeDataBlock BaseLayoutDataBlock
```

Type: [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:315

Layout + DefaultValueOverride-seeded block (exact return template for BuildRuntimeDataLayout()).

---

#### SeedStorageWithVariables { #seedstoragewithvariables }

```cpp
TArray< uint8 > SeedStorageWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:318

Pre-baked storage image with DefaultValueOverrides + InternalVariables + ExposedVariables already parsed.

---

#### SeedStructSlotsWithVariables { #seedstructslotswithvariables }

```cpp
TArray< FInstancedStruct > SeedStructSlotsWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:319

---

#### SeedObjectRefsWithVariables { #seedobjectrefswithvariables }

```cpp
TMap< int32, TObjectPtr< UObject > > SeedObjectRefsWithVariables
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:320

---

#### ActiveCameraNodeMask { #activecameranodemask }

```cpp
TBitArray ActiveCameraNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:323

Pre-computed reachability masks so ConstructCameraFromTypeAsset allocates no TSet on activation.

---

#### ActiveComputeNodeMask { #activecomputenodemask }

```cpp
TBitArray ActiveComputeNodeMask
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:324

---

#### bFilterOrphanCameraNodes { #bfilterorphancameranodes }

```cpp
bool bFilterOrphanCameraNodes = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:325

---

#### bFilterOrphanComputeNodes { #bfilterorphancomputenodes }

```cpp
bool bFilterOrphanComputeNodes = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:326

---

#### PinCopyOps { #pincopyops }

```cpp
TArray< FComposableCameraCompiledPinCopyOp > PinCopyOps
```

Type: TArray< [`FComposableCameraCompiledPinCopyOp`](FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:329

Flat contiguous tables shared read-only by all instances of this camera type.

---

#### OutputPinSlots { #outputpinslots }

```cpp
TArray< FComposableCameraCompiledOutputPinSlot > OutputPinSlots
```

Type: TArray< [`FComposableCameraCompiledOutputPinSlot`](FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:330

---

#### NodeSpans { #nodespans }

```cpp
TArray< FComposableCameraCompiledNodeSpan > NodeSpans
```

Type: TArray< [`FComposableCameraCompiledNodeSpan`](FComposableCameraCompiledNodeSpan.md#fcomposablecameracompilednodespan) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:331

---

#### MathPayloads { #mathpayloads }

```cpp
TArray< FComposableCameraCompiledMathPayload > MathPayloads
```

Type: TArray< [`FComposableCameraCompiledMathPayload`](FComposableCameraCompiledMathPayload.md#fcomposablecameracompiledmathpayload) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:332

---

#### CameraExecSteps { #cameraexecsteps }

```cpp
TArray< FComposableCameraCompiledExecStep > CameraExecSteps
```

Type: TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:333

---

#### ComputeExecSteps { #computeexecsteps }

```cpp
TArray< FComposableCameraCompiledExecStep > ComputeExecSteps
```

Type: TArray< [`FComposableCameraCompiledExecStep`](FComposableCameraCompiledExecStep.md#fcomposablecameracompiledexecstep) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:334

---

#### bHasCompiledComputeChain { #bhascompiledcomputechain }

```cpp
bool bHasCompiledComputeChain = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:335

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

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:337

---

#### GetOutputPinsForNode { #getoutputpinsfornode }

`const` `inline`

```cpp
inline TConstArrayView< FComposableCameraCompiledOutputPinSlot > GetOutputPinsForNode(int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:347

---

#### AddReferencedObjects { #addreferencedobjects-7 }

`inline`

```cpp
inline void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:357
