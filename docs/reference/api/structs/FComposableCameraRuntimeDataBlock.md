
# FComposableCameraRuntimeDataBlock { #fcomposablecameraruntimedatablock }

```cpp
#include <ComposableCameraRuntimeDataBlock.h>
```

```cpp
struct FComposableCameraRuntimeDataBlock
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:91

Flat, contiguous memory block that holds all pin output values, exposed parameter values, internal variable values, and per-instance input pin default values for a single camera instance at runtime.

The layout is computed once from the camera type asset's pin declarations, connections, exposed parameters, internal variables, and per-instance pin overrides. All access is offset-based for performance.

Memory layout: [Output pin slots][Exposed parameter slots][Per-instance default slots][Internal variable slots]

Each slot is aligned to the type's natural alignment. The per-instance default slots mirror the authoring-layer [FComposableCameraPinOverride::DefaultValueOverride](FComposableCameraPinOverride.md#defaultvalueoverride) values (see Nodes/ComposableCameraNodePinTypes.h) pre-parsed into typed bytes so the per-frame resolution path in TryResolveInputPin is a pure pointer lookup. No string parsing on the hot path.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< uint8 >` | [`Storage`](#storage)  | Raw storage buffer. Allocated once during camera instantiation. POD pin values live here at real byte offsets; non-POD struct values live in StructSlots below at synthetic offsets >= StructSlotsOffsetBase. |
| `TArray< FInstancedStruct >` | [`StructSlots`](#structslots)  | Typed storage for non-POD struct slots (ExposedParameter / ExposedVariable / InternalVariable / OutputPin / DefaultValue per-instance override of a USTRUCT containing FString / FText / TArray / TMap / TSet / object refs / delegates &ndash; anything [`IsBytewiseSafeStruct`](../free-functions/Functions.md#isbytewisesafestruct) rejects). |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 > | [`OutputPinOffsets`](#outputpinoffsets)  | Lookup: (NodeIndex, PinName) for OUTPUT pins ->byte offset in Storage. |
| `TMap< FName, int32 >` | [`ExposedParameterOffsets`](#exposedparameteroffsets)  | Lookup: ExposedParameterName ->byte offset in Storage. |
| `TMap< FName, int32 >` | [`InternalVariableOffsets`](#internalvariableoffsets)  | Lookup: InternalVariableName ->byte offset in Storage. |
| `TMap< int32, TObjectPtr< AActor > >` | [`ActorReferenceSlots`](#actorreferenceslots)  | Authoritative Actor references. Storage bytes are only a write-time snapshot. |
| `TMap< int32, TObjectPtr< UObject > >` | [`ObjectReferenceSlots`](#objectreferenceslots)  | Authoritative Object references. Collectors may rewrite these entries later. |
| TMap< int32, [`FSlotShape`](FSlotShape.md#fslotshape) > | [`SlotShapes`](#slotshapes)  |  |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 > | [`InputPinSourceOffsets`](#inputpinsourceoffsets)  | Connection table: for each input pin, the offset of its source data. Key = (TargetNodeIndex, TargetPinName), Value = offset in Storage where the source output pin wrote its data. |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 > | [`ExposedInputPinOffsets`](#exposedinputpinoffsets)  | Exposure table: for each exposed input pin, the offset of the parameter slot. Key = (TargetNodeIndex, TargetPinName), Value = offset of the exposed parameter in Storage. |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 > | [`DefaultValueOffsets`](#defaultvalueoffsets)  | Per-instance default-value table: for each input pin that has an authored [FComposableCameraPinOverride::DefaultValueOverride](FComposableCameraPinOverride.md#defaultvalueoverride) (see Nodes/ComposableCameraNodePinTypes.h), the offset of the slot holding the pre-parsed typed bytes. Key = (TargetNodeIndex, PinName), Value = offset in Storage. |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 > | [`ModifierOverrideOffsets`](#modifieroverrideoffsets)  | Event-time PCM Modifier override slots (`ReactivateCamera` and `ModifyExistingInstance`) for native non-UObject [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) instances. Ranked above wired connections, exposed parameters, and per-instance defaults. |
| TArray< [`FReleasedOverrideSlot`](FReleasedOverrideSlot.md#freleasedoverrideslot) > | [`FreeOverrideSlots`](#freeoverrideslots)  |  |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), FScriptDelegate > | [`DelegateBindings`](#delegatebindings)  | Bound FScriptDelegates for exposed Delegate parameters across Camera and Compute nodes. |
| `TArray< uint8 >` | [`ResetSeedStorage`](#resetseedstorage)  | Per-instance reset seeds populated ONLY when the TypeAsset declares one or more `bResetEveryFrame == true` internal/exposed variables. Merging caller-supplied initial values for `bResetEveryFrame` exposed variables here once at activation / parameter-update time allows per-frame resets to run as pure byte/ref copies without touching persistent (`bResetEveryFrame == false`) exposed variables or animated Sequencer parameters. |
| `TArray< FInstancedStruct >` | [`ResetSeedStructSlots`](#resetseedstructslots)  |  |
| `TMap< int32, TObjectPtr< AActor > >` | [`ResetSeedActorRefs`](#resetseedactorrefs)  |  |
| `TMap< int32, TObjectPtr< UObject > >` | [`ResetSeedObjectRefs`](#resetseedobjectrefs)  |  |
| `TSet< int32 >` | [`InvalidSetVariableExecEntries`](#invalidsetvariableexecentries)  | Indices into the type asset's `FullExecChain` whose `SetVariable` entries failed type validation at activation time and must be skipped by the runtime SetVariable handler. |
| `TSet< int32 >` | [`InvalidSetVariableComputeExecEntries`](#invalidsetvariablecomputeexecentries)  | Same as [`InvalidSetVariableExecEntries`](#invalidsetvariableexecentries), but for the type asset's `ComputeFullExecChain`. The parallel exec chain that runs at `ExecuteBeginPlay` time over compute nodes. |
| `int32` | [`TotalSize`](#totalsize)  | Total allocated size. |
| `int32` | [`CompiledBindingMapCount`](#compiledbindingmapcount)  | Snapshot of (InputPinSourceOffsets.Num() + ExposedInputPinOffsets.Num() + DefaultValueOffsets.Num()) captured when instantiated from [FComposableCameraCompiledLayout](FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout). Used in WITH_EDITOR to detect when a test manually mutates offset maps after instantiation so ResolveAllInputPins falls back cleanly. |

---

#### Storage { #storage }

```cpp
TArray< uint8 > Storage
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:98

Raw storage buffer. Allocated once during camera instantiation. POD pin values live here at real byte offsets; non-POD struct values live in StructSlots below at synthetic offsets >= StructSlotsOffsetBase.

---

#### StructSlots { #structslots }

```cpp
TArray< FInstancedStruct > StructSlots
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:118

Typed storage for non-POD struct slots (ExposedParameter / ExposedVariable / InternalVariable / OutputPin / DefaultValue per-instance override of a USTRUCT containing FString / FText / TArray / TMap / TSet / object refs / delegates &ndash; anything [`IsBytewiseSafeStruct`](../free-functions/Functions.md#isbytewisesafestruct) rejects).

Each entry is owned (proper ctor / dtor) and GC-walked via AddPropertyReferencesWithStructARO in AddReferencedObjects. The various offset tables below (OutputPinOffsets, ExposedParameterOffsets, etc.) store synthetic offsets >= StructSlotsOffsetBase for non-POD struct entries; the dispatch in ReadValue / WriteValue / TryResolveInputPin detects this and routes to StructSlots[Offset - StructSlotsOffsetBase] instead of memcpying out of Storage.

Activation-time: BuildRuntimeDataLayout pre-allocates one slot per non-POD struct entry via InitializeAs(StructType). Per-frame copy-in (ApplyParameterBlock, WriteOutputPin, CopySlot) reuses the slot's existing memory via CopyScriptStruct &ndash; bounded one-time alloc when embedded FString members grow, no alloc when they fit existing capacity.

---

#### OutputPinOffsets { #outputpinoffsets }

```cpp
TMap< FComposableCameraPinKey, int32 > OutputPinOffsets
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:153

Lookup: (NodeIndex, PinName) for OUTPUT pins ->byte offset in Storage.

---

#### ExposedParameterOffsets { #exposedparameteroffsets }

```cpp
TMap< FName, int32 > ExposedParameterOffsets
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:156

Lookup: ExposedParameterName ->byte offset in Storage.

---

#### InternalVariableOffsets { #internalvariableoffsets }

```cpp
TMap< FName, int32 > InternalVariableOffsets
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:159

Lookup: InternalVariableName ->byte offset in Storage.

---

#### ActorReferenceSlots { #actorreferenceslots }

```cpp
TMap< int32, TObjectPtr< AActor > > ActorReferenceSlots
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:162

Authoritative Actor references. Storage bytes are only a write-time snapshot.

---

#### ObjectReferenceSlots { #objectreferenceslots }

```cpp
TMap< int32, TObjectPtr< UObject > > ObjectReferenceSlots
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:165

Authoritative Object references. Collectors may rewrite these entries later.

---

#### SlotShapes { #slotshapes }

```cpp
TMap< int32, FSlotShape > SlotShapes
```

Type: TMap< int32, [`FSlotShape`](FSlotShape.md#fslotshape) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:211

---

#### InputPinSourceOffsets { #inputpinsourceoffsets }

```cpp
TMap< FComposableCameraPinKey, int32 > InputPinSourceOffsets
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:218

Connection table: for each input pin, the offset of its source data. Key = (TargetNodeIndex, TargetPinName), Value = offset in Storage where the source output pin wrote its data.

---

#### ExposedInputPinOffsets { #exposedinputpinoffsets }

```cpp
TMap< FComposableCameraPinKey, int32 > ExposedInputPinOffsets
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:224

Exposure table: for each exposed input pin, the offset of the parameter slot. Key = (TargetNodeIndex, TargetPinName), Value = offset of the exposed parameter in Storage.

---

#### DefaultValueOffsets { #defaultvalueoffsets }

```cpp
TMap< FComposableCameraPinKey, int32 > DefaultValueOffsets
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:242

Per-instance default-value table: for each input pin that has an authored [FComposableCameraPinOverride::DefaultValueOverride](FComposableCameraPinOverride.md#defaultvalueoverride) (see Nodes/ComposableCameraNodePinTypes.h), the offset of the slot holding the pre-parsed typed bytes. Key = (TargetNodeIndex, PinName), Value = offset in Storage.

This is ranked below InputPinSourceOffsets (wired) and ExposedInputPinOffsets (exposed-as-parameter) by TryResolveInputPin. It exists so that per-frame default resolution is a pointer-lookup / memcpy instead of a string-parse, honoring the "no hot-path allocations" rule.

Pins without an authored override are simply absent from this map; their default is resolved by the node's own class-level fallback (e.g. a UPROPERTY on the node template) when TryResolveInputPin returns false.

---

#### ModifierOverrideOffsets { #modifieroverrideoffsets }

```cpp
TMap< FComposableCameraPinKey, int32 > ModifierOverrideOffsets
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), int32 >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:249

Event-time PCM Modifier override slots (`ReactivateCamera` and `ModifyExistingInstance`) for native non-UObject [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) instances. Ranked above wired connections, exposed parameters, and per-instance defaults.

---

#### FreeOverrideSlots { #freeoverrideslots }

```cpp
TArray< FReleasedOverrideSlot > FreeOverrideSlots
```

Type: TArray< [`FReleasedOverrideSlot`](FReleasedOverrideSlot.md#freleasedoverrideslot) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:268

---

#### DelegateBindings { #delegatebindings }

```cpp
TMap< FComposableCameraPinKey, FScriptDelegate > DelegateBindings
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), FScriptDelegate >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:271

Bound FScriptDelegates for exposed Delegate parameters across Camera and Compute nodes.

---

#### ResetSeedStorage { #resetseedstorage }

```cpp
TArray< uint8 > ResetSeedStorage
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:281

Per-instance reset seeds populated ONLY when the TypeAsset declares one or more `bResetEveryFrame == true` internal/exposed variables. Merging caller-supplied initial values for `bResetEveryFrame` exposed variables here once at activation / parameter-update time allows per-frame resets to run as pure byte/ref copies without touching persistent (`bResetEveryFrame == false`) exposed variables or animated Sequencer parameters.

---

#### ResetSeedStructSlots { #resetseedstructslots }

```cpp
TArray< FInstancedStruct > ResetSeedStructSlots
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:282

---

#### ResetSeedActorRefs { #resetseedactorrefs }

```cpp
TMap< int32, TObjectPtr< AActor > > ResetSeedActorRefs
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:283

---

#### ResetSeedObjectRefs { #resetseedobjectrefs }

```cpp
TMap< int32, TObjectPtr< UObject > > ResetSeedObjectRefs
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:284

---

#### InvalidSetVariableExecEntries { #invalidsetvariableexecentries }

```cpp
TSet< int32 > InvalidSetVariableExecEntries
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:305

Indices into the type asset's `FullExecChain` whose `SetVariable` entries failed type validation at activation time and must be skipped by the runtime SetVariable handler.

Without this gate, a stale exec entry whose source pin's type no longer matches its target variable (variable retyped after the Set node was wired, asset saved before validation existed, etc.) would reach `CopySlot(SourceOffset, VarOffset, VariableSlotSize)`. And the POD memcpy branch reads `VariableSlotSize` bytes from `SourceOffset` regardless of how many bytes actually live in the source slot. For a Float source (4B) -> Actor variable (8B), the memcpy reads 4 bytes past the float slot, then [`RefreshReferenceSlot`](#refreshreferenceslot) reinterprets those 8 bytes as `AActor*` and registers the resulting garbage pointer with the GC mirror. GC can crash on the next sweep.

Entries land in this set during `BuildRuntimeDataLayout` Phase 2's validation pass; the runtime check is one `TSet::Contains(EntryIdx)` per SetVariable entry per tick, with the typical empty set folding to a hashed-empty-bucket fast path.

---

#### InvalidSetVariableComputeExecEntries { #invalidsetvariablecomputeexecentries }

```cpp
TSet< int32 > InvalidSetVariableComputeExecEntries
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:310

Same as [`InvalidSetVariableExecEntries`](#invalidsetvariableexecentries), but for the type asset's `ComputeFullExecChain`. The parallel exec chain that runs at `ExecuteBeginPlay` time over compute nodes.

---

#### TotalSize { #totalsize }

```cpp
int32 TotalSize = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:313

Total allocated size.

---

#### CompiledBindingMapCount { #compiledbindingmapcount }

```cpp
int32 CompiledBindingMapCount = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:318

Snapshot of (InputPinSourceOffsets.Num() + ExposedInputPinOffsets.Num() + DefaultValueOffsets.Num()) captured when instantiated from [FComposableCameraCompiledLayout](FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout). Used in WITH_EDITOR to detect when a test manually mutates offset maps after instantiation so ResolveAllInputPins falls back cleanly.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsStructSlotOffset`](#isstructslotoffset) `const` `inline` | True if Offset addresses a non-POD struct slot in StructSlots. |
| `int32` | [`GetStructSlotIndex`](#getstructslotindex) `const` `inline` | Convert a synthetic offset to its StructSlots index. |
| `int32` | [`RegisterStructSlot`](#registerstructslot) `inline` | Reserve a fresh struct slot pre-initialized for StructType, returning the synthetic offset that should be stored in the relevant offset table (ExposedParameterOffsets / OutputPinOffsets / etc.). Called once per non-POD struct entry by BuildRuntimeDataLayout. |
| `bool` | [`HasUnmodifiedCompiledBindings`](#hasunmodifiedcompiledbindings) `const` `inline` |  |
| `T` | [`ReadValue`](#readvalue) `const` `inline` | Read a typed value from the storage at the given byte offset. POD path: memcpy out of Storage. Non-POD struct path (T is a USTRUCT and Offset >= StructSlotsOffsetBase): CopyScriptStruct out of the typed slot in StructSlots. |
| `void` | [`WriteValue`](#writevalue) `inline` | Write a typed value to the storage at the given byte offset. POD path: memcpy into Storage. Non-POD struct path: CopyScriptStruct into the existing struct slot's owned memory &ndash; no allocation unless an embedded FString grows beyond its existing capacity (see TechDoc.md Section 7.2 alloc characteristic). |
| `T` | [`ReadOutputPin`](#readoutputpin) `const` `inline` | Read a value for a specific output pin. |
| `void` | [`WriteOutputPin`](#writeoutputpin) `inline` | Write a value for a specific output pin. See [`ReadOutputPin`](#readoutputpin). |
| `bool` | [`TryResolveInputPin`](#tryresolveinputpin) `const` `inline` | Resolve an input pin's value. Checks in order: |
| `bool` | [`ResolveInputPinOffset`](#resolveinputpinoffset) `const` `inline` | Resolve an input pin to its source slot offset using the same three-tier priority as TryResolveInputPin (wired -> exposed ->per-instance default), but without copying the value out &ndash; useful for non-templated paths (auto-resolve Struct case, struct subobject pin dispatch) that need to decide between byte storage and FInstancedStruct slot at runtime. Returns true and writes OutOffset when a slot is found. |
| `bool` | [`ResolveEffectiveInputPinOffset`](#resolveeffectiveinputpinoffset) `const` `inline` | Resolve an input pin's effective runtime slot offset across ALL five layers: LiveEdit (WITH_EDITOR) > ModifierOverride > Wired > Exposed > DefaultValueOverride. |
| `int32` | [`GetOrAllocateOverrideSlot`](#getorallocateoverrideslot)  | Event-time helper: find or dynamically allocate an override slot in `OverrideMap` ([`ModifierOverrideOffsets`](#modifieroverrideoffsets) or `LiveEditOverrideOffsets`) for `(Key, PinType, StructType)`. Safe while evaluation is paused between ticks because `TNodeInput` stores integer offsets, never raw pointers into [`Storage`](#storage). |
| `void` | [`ReleaseOverrideSlot`](#releaseoverrideslot)  | Event-time helper: remove Key from OverrideMap, immediately clear any strong GC references / non-POD struct storage and zero POD bytes, and recycle the slot in FreeOverrideSlots for future [GetOrAllocateOverrideSlot()](#getorallocateoverrideslot) calls of the same shape. |
| `T` | [`ReadInternalVariable`](#readinternalvariable) `const` `inline` | Read an internal variable by name. |
| `void` | [`WriteInternalVariable`](#writeinternalvariable) `inline` | Write an internal variable by name. See [`ReadInternalVariable`](#readinternalvariable). |
| `bool` | [`HasInternalVariable`](#hasinternalvariable) `const` `inline` | Check if a specific internal variable exists. |
| `const FInstancedStruct *` | [`TryGetStructSlot`](#trygetstructslot) `const` `inline` | Direct access to the FInstancedStruct backing a non-POD struct slot. Used by auto-resolve / subobject-pin code paths whose dispatch happens on a runtime [EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype) value (not a compile-time T) &ndash; the templated ReadValue<T> path is preferred when T is known. |
| `FInstancedStruct *` | [`TryGetStructSlotMutable`](#trygetstructslotmutable) `inline` |  |
| `const FInstancedStruct &` | [`GetStructSlotChecked`](#getstructslotchecked) `const` `inline` |  |
| `FInstancedStruct &` | [`GetStructSlotMutableChecked`](#getstructslotmutablechecked) `inline` |  |
| `void` | [`RegisterReferenceSlot`](#registerreferenceslot)  |  |
| `void` | [`RefreshReferenceSlot`](#refreshreferenceslot)  | Export current canonical references to byte snapshots. Never import stale bytes. |
| `void` | [`RefreshAllReferenceSlots`](#refreshallreferenceslots)  |  |
| `bool` | [`CopySlotFrom`](#copyslotfrom)  | Shape-validated zero-allocation slot transfer from SourceBlock[SourceOffset] into this[DestOffset] (POD, StructSlot, ActorRef, ObjectRef). |
| `bool` | [`CopySlotFromIncludingResetSeed`](#copyslotfromincludingresetseed)  | CopySlotFrom + mirror into ResetSeed* tables so PerFrameVariableResetOps preserves live parent-driven bResetEveryFrame values. |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-15)  |  |
| `bool` | [`IsValid`](#isvalid) `const` `inline` | Check if storage has been allocated. |

---

#### IsStructSlotOffset { #isstructslotoffset }

`const` `inline`

```cpp
inline bool IsStructSlotOffset(int32 Offset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:127

True if Offset addresses a non-POD struct slot in StructSlots.

---

#### GetStructSlotIndex { #getstructslotindex }

`const` `inline`

```cpp
inline int32 GetStructSlotIndex(int32 Offset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:133

Convert a synthetic offset to its StructSlots index.

---

#### RegisterStructSlot { #registerstructslot }

`inline`

```cpp
inline int32 RegisterStructSlot(const UScriptStruct * StructType)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:142

Reserve a fresh struct slot pre-initialized for StructType, returning the synthetic offset that should be stored in the relevant offset table (ExposedParameterOffsets / OutputPinOffsets / etc.). Called once per non-POD struct entry by BuildRuntimeDataLayout.

---

#### HasUnmodifiedCompiledBindings { #hasunmodifiedcompiledbindings }

`const` `inline`

```cpp
inline bool HasUnmodifiedCompiledBindings() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:320

---

#### ReadValue { #readvalue }

`const` `inline`

```cpp
template<typename T> inline T ReadValue(int32 Offset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:348

Read a typed value from the storage at the given byte offset. POD path: memcpy out of Storage. Non-POD struct path (T is a USTRUCT and Offset >= StructSlotsOffsetBase): CopyScriptStruct out of the typed slot in StructSlots.

UObject-derived pointer T (e.g. `UCurveFloat*`, `AActor*`, `UComposableCameraTypeAsset*`): reads the GC-visible reference map, then checks the resolved pointer against `T::StaticClass()` via `IsA`. Mismatch -> returns nullptr. The data block stores object/actor pointers class-erased (every Object/Actor pin collapses to a single [`EComposableCameraPinType::Object`](../enumerations/Enumerations.md#ecomposablecamerapintype) or `Actor`), so a stale asset, a hand-edited connection, or a Blueprint-wildcard mismatch could deliver a wrong-class instance into the slot. The `AssignObjectPropertyChecked` helper in `ResolveAllInputPins` guards the auto-resolve UPROPERTY-write path; this branch symmetrically guards the explicit-template-read path used by node authors calling `GetInputPinValue<UCurveFloat*>` directly. Without it, the wrong-class pointer flows back as a typed `T` and the next member access reads a vtable / fields of a different layout and crashes. Returning nullptr surfaces the error as a clean nullcheck failure on the caller side.

---

#### WriteValue { #writevalue }

`inline`

```cpp
template<typename T> inline void WriteValue(int32 Offset, const T & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:475

Write a typed value to the storage at the given byte offset. POD path: memcpy into Storage. Non-POD struct path: CopyScriptStruct into the existing struct slot's owned memory &ndash; no allocation unless an embedded FString grows beyond its existing capacity (see TechDoc.md Section 7.2 alloc characteristic).

---

#### ReadOutputPin { #readoutputpin }

`const` `inline`

```cpp
template<typename T> inline T ReadOutputPin(int32 NodeIndex, FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:562

Read a value for a specific output pin.

Real `if`-with-return on the lookup miss -`check()` strips in Shipping, so a typo in a custom C++ node's pin name or a stale output pin (asset edited to remove the pin but the C++ node hasn't been rebuilt) would null-deref the missing offset. The low-level `ReadValue<T>` is now hard-guarded too, but this wrapper is the one node authors call, so the failure must be caught at the wrapper boundary. Returning `T{}` matches the ReadValue degradation pattern.

---

#### WriteOutputPin { #writeoutputpin }

`inline`

```cpp
template<typename T> inline void WriteOutputPin(int32 NodeIndex, FName PinName, const T & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:575

Write a value for a specific output pin. See [`ReadOutputPin`](#readoutputpin).

---

#### TryResolveInputPin { #tryresolveinputpin }

`const` `inline`

```cpp
template<typename T> inline bool TryResolveInputPin(int32 NodeIndex, FName PinName, T & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:599

Resolve an input pin's value. Checks in order:

1. Wired connection (InputPinSourceOffsets)
1. Exposed parameter (ExposedInputPinOffsets)
1. Per-instance default override (DefaultValueOffsets). Authoring-layer [FComposableCameraPinOverride::DefaultValueOverride](FComposableCameraPinOverride.md#defaultvalueoverride), pre-parsed by BuildRuntimeDataLayout.
1. Returns false if none of the above are found. Callers with a class-level fallback (e.g. a UPROPERTY on the node template) should read it in the false branch; see [UComposableCameraFieldOfViewNode::OnTickNode](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode) for the canonical pattern.

---

#### ResolveInputPinOffset { #resolveinputpinoffset }

`const` `inline`

```cpp
inline bool ResolveInputPinOffset(int32 NodeIndex, FName PinName, int32 & OutOffset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:633

Resolve an input pin to its source slot offset using the same three-tier priority as TryResolveInputPin (wired -> exposed ->per-instance default), but without copying the value out &ndash; useful for non-templated paths (auto-resolve Struct case, struct subobject pin dispatch) that need to decide between byte storage and FInstancedStruct slot at runtime. Returns true and writes OutOffset when a slot is found.

---

#### ResolveEffectiveInputPinOffset { #resolveeffectiveinputpinoffset }

`const` `inline`

```cpp
inline bool ResolveEffectiveInputPinOffset(int32 NodeIndex, FName PinName, int32 & OutOffset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:658

Resolve an input pin's effective runtime slot offset across ALL five layers: LiveEdit (WITH_EDITOR) > ModifierOverride > Wired > Exposed > DefaultValueOverride.

---

#### GetOrAllocateOverrideSlot { #getorallocateoverrideslot }

```cpp
int32 GetOrAllocateOverrideSlot(TMap< FComposableCameraPinKey, int32 > & OverrideMap, const FComposableCameraPinKey & Key, EComposableCameraPinType PinType, UScriptStruct * StructType)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:682

Event-time helper: find or dynamically allocate an override slot in `OverrideMap` ([`ModifierOverrideOffsets`](#modifieroverrideoffsets) or `LiveEditOverrideOffsets`) for `(Key, PinType, StructType)`. Safe while evaluation is paused between ticks because `TNodeInput` stores integer offsets, never raw pointers into [`Storage`](#storage).

---

#### ReleaseOverrideSlot { #releaseoverrideslot }

```cpp
void ReleaseOverrideSlot(TMap< FComposableCameraPinKey, int32 > & OverrideMap, const FComposableCameraPinKey & Key)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:693

Event-time helper: remove Key from OverrideMap, immediately clear any strong GC references / non-POD struct storage and zero POD bytes, and recycle the slot in FreeOverrideSlots for future [GetOrAllocateOverrideSlot()](#getorallocateoverrideslot) calls of the same shape.

---

#### ReadInternalVariable { #readinternalvariable }

`const` `inline`

```cpp
template<typename T> inline T ReadInternalVariable(FName VariableName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:699

Read an internal variable by name.

---

#### WriteInternalVariable { #writeinternalvariable }

`inline`

```cpp
template<typename T> inline void WriteInternalVariable(FName VariableName, const T & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:715

Write an internal variable by name. See [`ReadInternalVariable`](#readinternalvariable).

---

#### HasInternalVariable { #hasinternalvariable }

`const` `inline`

```cpp
inline bool HasInternalVariable(FName VariableName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:726

Check if a specific internal variable exists.

---

#### TryGetStructSlot { #trygetstructslot }

`const` `inline`

```cpp
inline const FInstancedStruct * TryGetStructSlot(int32 Offset, const UScriptStruct * ExpectedStruct = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:750

Direct access to the FInstancedStruct backing a non-POD struct slot. Used by auto-resolve / subobject-pin code paths whose dispatch happens on a runtime [EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype) value (not a compile-time T) &ndash; the templated ReadValue<T> path is preferred when T is known.

PREFERRED: `TryGetStructSlot(Offset, ExpectedStruct)` - failure-aware, returns nullptr on bad offset / bad index / shape mismatch. Use this from anywhere a wrong / stale offset is even remotely possible (every call site that doesn't carry a layout invariant proving the offset is correct).

The `*Checked` variants below now also harden against bad offsets in every build (they used to rely on `check()` only, which Shipping strips, leaving an out-of-bounds `StructSlots[Index]` read free to walk into adjacent heap then `CopyScriptStruct` on garbage). They `LowLevelFatalError` when something violates the documented precondition. Caller still gets the early-detection semantic in Debug, but Shipping no longer silently corrupts. New call sites should still prefer the Try* form unless the precondition is provably enforced upstream.

---

#### TryGetStructSlotMutable { #trygetstructslotmutable }

`inline`

```cpp
inline FInstancedStruct * TryGetStructSlotMutable(int32 Offset, const UScriptStruct * ExpectedStruct = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:773

---

#### GetStructSlotChecked { #getstructslotchecked }

`const` `inline`

```cpp
inline const FInstancedStruct & GetStructSlotChecked(int32 Offset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:796

---

#### GetStructSlotMutableChecked { #getstructslotmutablechecked }

`inline`

```cpp
inline FInstancedStruct & GetStructSlotMutableChecked(int32 Offset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:815

---

#### RegisterReferenceSlot { #registerreferenceslot }

```cpp
void RegisterReferenceSlot(EComposableCameraPinType PinType, int32 Offset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:829

---

#### RefreshReferenceSlot { #refreshreferenceslot }

```cpp
void RefreshReferenceSlot(int32 Offset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:831

Export current canonical references to byte snapshots. Never import stale bytes.

---

#### RefreshAllReferenceSlots { #refreshallreferenceslots }

```cpp
void RefreshAllReferenceSlots()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:832

---

#### CopySlotFrom { #copyslotfrom }

```cpp
bool CopySlotFrom(const FComposableCameraRuntimeDataBlock & SourceBlock, int32 SourceOffset, int32 DestOffset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:834

Shape-validated zero-allocation slot transfer from SourceBlock[SourceOffset] into this[DestOffset] (POD, StructSlot, ActorRef, ObjectRef).

---

#### CopySlotFromIncludingResetSeed { #copyslotfromincludingresetseed }

```cpp
bool CopySlotFromIncludingResetSeed(const FComposableCameraRuntimeDataBlock & SourceBlock, int32 SourceOffset, int32 DestOffset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:836

CopySlotFrom + mirror into ResetSeed* tables so PerFrameVariableResetOps preserves live parent-driven bResetEveryFrame values.

---

#### AddReferencedObjects { #addreferencedobjects-15 }

```cpp
void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:837

---

#### IsValid { #isvalid }

`const` `inline`

```cpp
inline bool IsValid() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:873

Check if storage has been allocated.

An asset can legitimately have ONLY non-POD struct slots (every exposed parameter / variable / output pin is a USTRUCT containing FString / TArray / object refs). In that case [`Storage`](#storage) stays empty and [`TotalSize`](#totalsize) stays 0, but the data block is still meaningfully populated via [`StructSlots`](#structslots). The byte-pool-only check would mark such an asset invalid and cause debug introspection / FullExecChain dispatch to silently fall back to legacy paths. Either pool counts.

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`StructSlotsOffsetBase`](#structslotsoffsetbase) `static` `constexpr` | Synthetic offsets >= this value index into StructSlots; offsets < this value are real byte offsets into Storage. INT32_MAX/2 is well outside any plausible Storage size and leaves the same headroom for synthetic range, so collisions are impossible without TotalSize crossing 1 GiB. |

---

#### StructSlotsOffsetBase { #structslotsoffsetbase }

`static` `constexpr`

```cpp
int32 StructSlotsOffsetBase = TNumericLimits<int32>::Max() / 2
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:124

Synthetic offsets >= this value index into StructSlots; offsets < this value are real byte offsets into Storage. INT32_MAX/2 is well outside any plausible Storage size and leaves the same headroom for synthetic range, so collisions are impossible without TotalSize crossing 1 GiB.
