
# FComposableCameraParameterBlock { #fcomposablecameraparameterblock }

```cpp
#include <ComposableCameraParameterBlock.h>
```

```cpp
struct FComposableCameraParameterBlock
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:208

Container for parameter values passed by callers when activating a camera from a type asset.

The K2Node fills this automatically from its dynamic pins. C++ callers fill it manually. DataTable callers fill it by parsing row data.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TMap< FName, [`FComposableCameraParameterValue`](FComposableCameraParameterValue.md#fcomposablecameraparametervalue) > | [`Values`](#values)  | Typed object references and POD parameter values, keyed by name. Delegates are stored in DelegateValues instead. |
| `TMap< FName, TObjectPtr< AActor > >` | [`ActorValues`](#actorvalues)  | Compatibility mirror. Values.ObjectReference owns reads and copies. |
| `TMap< FName, TObjectPtr< UObject > >` | [`ObjectValues`](#objectvalues)  | Compatibility mirror. Never import this map during ordinary reads or copies. |
| `TMap< FName, FScriptDelegate >` | [`DelegateValues`](#delegatevalues)  | Parallel storage for single-cast delegate bindings. Delegates are not POD and cannot be stored in the byte-array-based [FComposableCameraParameterValue](FComposableCameraParameterValue.md#fcomposablecameraparametervalue). They are applied at activation time via ApplyDelegateBindings (on the type asset), which writes them into the target node's FDelegateProperty UPROPERTY via reflection. |
| `TMap< FName, FInstancedStruct >` | [`StructValues`](#structvalues)  | Parallel storage for non-POD struct values (USTRUCTs containing FString / FText / TArray / object refs / delegates &ndash; anything [`IsBytewiseSafeStruct`](../free-functions/Functions.md#isbytewisesafestruct) rejects). The byte-array [`Values`](#values) map cannot transport these because raw memcpy aliases heap-owned storage and makes the GC blind to embedded references; FInstancedStruct owns its memory, runs proper constructors / destructors, and surfaces UObject references via AddStructReferencedObjects. POD struct values (FVector / FRotator / FTransform / etc.) still go through the byte-array [`Values`](#values) map &ndash; they're memcpy-safe and the existing offset tables in RuntimeDataBlock are tighter. |

---

#### Values { #values }

```cpp
TMap< FName, FComposableCameraParameterValue > Values
```

Type: TMap< FName, [`FComposableCameraParameterValue`](FComposableCameraParameterValue.md#fcomposablecameraparametervalue) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:215

Typed object references and POD parameter values, keyed by name. Delegates are stored in DelegateValues instead.

---

#### ActorValues { #actorvalues }

```cpp
TMap< FName, TObjectPtr< AActor > > ActorValues
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:219

Compatibility mirror. Values.ObjectReference owns reads and copies.

---

#### ObjectValues { #objectvalues }

```cpp
TMap< FName, TObjectPtr< UObject > > ObjectValues
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:223

Compatibility mirror. Never import this map during ordinary reads or copies.

---

#### DelegateValues { #delegatevalues }

```cpp
TMap< FName, FScriptDelegate > DelegateValues
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:230

Parallel storage for single-cast delegate bindings. Delegates are not POD and cannot be stored in the byte-array-based [FComposableCameraParameterValue](FComposableCameraParameterValue.md#fcomposablecameraparametervalue). They are applied at activation time via ApplyDelegateBindings (on the type asset), which writes them into the target node's FDelegateProperty UPROPERTY via reflection.

---

#### StructValues { #structvalues }

```cpp
TMap< FName, FInstancedStruct > StructValues
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:242

Parallel storage for non-POD struct values (USTRUCTs containing FString / FText / TArray / object refs / delegates &ndash; anything [`IsBytewiseSafeStruct`](../free-functions/Functions.md#isbytewisesafestruct) rejects). The byte-array [`Values`](#values) map cannot transport these because raw memcpy aliases heap-owned storage and makes the GC blind to embedded references; FInstancedStruct owns its memory, runs proper constructors / destructors, and surfaces UObject references via AddStructReferencedObjects. POD struct values (FVector / FRotator / FTransform / etc.) still go through the byte-array [`Values`](#values) map &ndash; they're memcpy-safe and the existing offset tables in RuntimeDataBlock are tighter.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reserve`](#reserve) `inline` |  |
| `void` | [`Reset`](#reset-2) `inline` | Clear all entries while retaining hash-table bucket capacity for zero-alloc per-frame reuse. |
| `bool` | [`IsEmpty`](#isempty) `const` `inline` |  |
| `void` | [`RemoveValue`](#removevalue) `inline` | Drop any value stored under Name across every storage class (Values / ActorValues / ObjectValues / StructValues / DelegateValues). After this call, `HasValue(Name)` returns false and downstream reads fall through to the type asset's authored default. |
| `void` | [`StoreValue`](#storevalue) `inline` |  |
| `void` | [`SetStruct`](#setstruct) `inline` | Set a non-POD struct parameter. The struct is copied into a fresh FInstancedStruct via InitializeAs(StructType, Memory), which runs the proper per-property copy (FString operator=, TArray copy, UObject ptr etc.) and owns the result for the lifetime of this map entry. The parallel [`Values`](#values) / [`ActorValues`](#actorvalues) / [`ObjectValues`](#objectvalues) / [`DelegateValues`](#delegatevalues) entries under the same Name are cleared so a subsequent Get-by-name cannot read a stale POD-shaped entry for what is now a struct value. |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-11)  |  |
| `void` | [`PostSerialize`](#postserialize)  |  |
| `void` | [`AddStructReferencedObjects`](#addstructreferencedobjects-1) `const` `inline` | Engine reflection hook. Called automatically by `AddPropertyReferencesWithStructARO` (and any UPROPERTY-driven GC walk that reaches this struct) once the matching `TStructOpsTypeTraits` opt-in is declared below. Without this hook, embedding the struct as a UPROPERTY (`UComposableCameraPatchInstance::CachedParameters`, [`UComposableCameraLevelSequenceComponent`](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent) overlay surfaces, ...) only walked the struct's reflected fields -[`ActorValues`](#actorvalues) / [`ObjectValues`](#objectvalues) / [`StructValues`](#structvalues) are `UPROPERTY` so reflection sees them, but [`DelegateValues`](#delegatevalues) is non-`UPROPERTY` and the `FScriptDelegate`'s bound target's strong-mark step (see [`AddReferencedObjects`](#addreferencedobjects-11) body) was therefore unreachable from any reflection-driven owner. Same hole for the [`StructValues`](#structvalues)-side `UScriptStruct` mark: reflection walks members, not type identity. Routing through [`AddReferencedObjects`](#addreferencedobjects-11) closes both gaps. |
| `void` | [`SetBool`](#setbool) `inline` | Set a bool parameter. |
| `void` | [`SetInt32`](#setint32) `inline` | Set an int32 parameter. |
| `void` | [`SetFloat`](#setfloat) `inline` | Set a float parameter. |
| `void` | [`SetDouble`](#setdouble) `inline` | Set a double parameter. |
| `void` | [`SetVector`](#setvector) `inline` | Set a Vector parameter. |
| `void` | [`SetRotator`](#setrotator) `inline` | Set a Rotator parameter. |
| `void` | [`SetTransform`](#settransform) `inline` | Set a Transform parameter. |
| `void` | [`SetActor`](#setactor) `inline` | Set an Actor pointer parameter. |
| `void` | [`SetObject`](#setobject) `inline` | Set a UObject pointer parameter. |
| `void` | [`SetName`](#setname) `inline` | Set an FName parameter. FName is POD (NAME_INDEX + NAME_NUMBER, 8 bytes) and is memcpy-safe in the type-erased data storage. |
| `void` | [`SetEnum`](#setenum) `inline` | Set an enum parameter. Enums are always normalized to int64 in the data storage, regardless of the backing property's actual underlying width. The narrow-cast into the final storage happens at resolve time, where the owning FProperty is known (see WriteEnumInt64ToProperty). |
| `void` | [`SetDelegate`](#setdelegate) `inline` | Set a single-cast delegate binding. The delegate is stored in a parallel map (not the POD byte array) and applied at activation time via ApplyDelegateBindings on the type asset. |
| `bool` | [`HasValue`](#hasvalue) `const` `inline` | Check if a parameter exists by name (POD / actor / object / struct / delegate). |
| `bool` | [`Get`](#get-3) `const` `inline` | Try to get a typed value. Returns false if not found or type mismatch. |
| `int32` | [`CopyRawTo`](#copyrawto) `const` `inline` | Copy a parameter's raw bytes into a destination buffer, with strict PinType + exact-size validation, plus exact type identity for generic Structs. |

---

#### Reserve { #reserve }

`inline`

```cpp
inline void Reserve(int32 Num)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:244

---

#### Reset { #reset-2 }

`inline`

```cpp
inline void Reset()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:252

Clear all entries while retaining hash-table bucket capacity for zero-alloc per-frame reuse.

---

#### IsEmpty { #isempty }

`const` `inline`

```cpp
inline bool IsEmpty() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:261

---

#### RemoveValue { #removevalue }

`inline`

```cpp
inline void RemoveValue(FName Name)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:280

Drop any value stored under Name across every storage class (Values / ActorValues / ObjectValues / StructValues / DelegateValues). After this call, `HasValue(Name)` returns false and downstream reads fall through to the type asset's authored default.

Used by failure paths in [`SetStruct`](#setstruct) so a refused setter call does not silently leave a previous-shape stale value live under the same name - the contract is "failed setter = no value here", not "old value
preserved". Public so callers that want to explicitly clear a slot (e.g. a designer-driven "reset to default" affordance) have a single entry point that handles all five maps.

---

#### StoreValue { #storevalue }

`inline`

```cpp
inline void StoreValue(FName Name, FComposableCameraParameterValue && Entry)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:289

---

#### SetStruct { #setstruct }

`inline`

```cpp
inline void SetStruct(FName Name, const UScriptStruct * Struct, const void * Memory)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:319

Set a non-POD struct parameter. The struct is copied into a fresh FInstancedStruct via InitializeAs(StructType, Memory), which runs the proper per-property copy (FString operator=, TArray copy, UObject ptr etc.) and owns the result for the lifetime of this map entry. The parallel [`Values`](#values) / [`ActorValues`](#actorvalues) / [`ObjectValues`](#objectvalues) / [`DelegateValues`](#delegatevalues) entries under the same Name are cleared so a subsequent Get-by-name cannot read a stale POD-shaped entry for what is now a struct value.

---

#### AddReferencedObjects { #addreferencedobjects-11 }

```cpp
void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:392

---

#### PostSerialize { #postserialize }

```cpp
void PostSerialize(const FArchive & Ar)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:393

---

#### AddStructReferencedObjects { #addstructreferencedobjects-1 }

`const` `inline`

```cpp
inline void AddStructReferencedObjects(FReferenceCollector & Collector) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:416

Engine reflection hook. Called automatically by `AddPropertyReferencesWithStructARO` (and any UPROPERTY-driven GC walk that reaches this struct) once the matching `TStructOpsTypeTraits` opt-in is declared below. Without this hook, embedding the struct as a UPROPERTY (`UComposableCameraPatchInstance::CachedParameters`, [`UComposableCameraLevelSequenceComponent`](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent) overlay surfaces, ...) only walked the struct's reflected fields -[`ActorValues`](#actorvalues) / [`ObjectValues`](#objectvalues) / [`StructValues`](#structvalues) are `UPROPERTY` so reflection sees them, but [`DelegateValues`](#delegatevalues) is non-`UPROPERTY` and the `FScriptDelegate`'s bound target's strong-mark step (see [`AddReferencedObjects`](#addreferencedobjects-11) body) was therefore unreachable from any reflection-driven owner. Same hole for the [`StructValues`](#structvalues)-side `UScriptStruct` mark: reflection walks members, not type identity. Routing through [`AddReferencedObjects`](#addreferencedobjects-11) closes both gaps.

Const because the trait expects `const`; the implementation `const_cast`s through to the non-const [`AddReferencedObjects`](#addreferencedobjects-11) since `FReferenceCollector::AddReferencedObject` needs a mutable `TObjectPtr<>&` reference.

---

#### SetBool { #setbool }

`inline`

```cpp
inline void SetBool(FName Name, bool Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:422

Set a bool parameter.

---

#### SetInt32 { #setint32 }

`inline`

```cpp
inline void SetInt32(FName Name, int32 Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:430

Set an int32 parameter.

---

#### SetFloat { #setfloat }

`inline`

```cpp
inline void SetFloat(FName Name, float Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:438

Set a float parameter.

---

#### SetDouble { #setdouble }

`inline`

```cpp
inline void SetDouble(FName Name, double Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:446

Set a double parameter.

---

#### SetVector { #setvector }

`inline`

```cpp
inline void SetVector(FName Name, const FVector & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:454

Set a Vector parameter.

---

#### SetRotator { #setrotator }

`inline`

```cpp
inline void SetRotator(FName Name, const FRotator & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:462

Set a Rotator parameter.

---

#### SetTransform { #settransform }

`inline`

```cpp
inline void SetTransform(FName Name, const FTransform & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:470

Set a Transform parameter.

---

#### SetActor { #setactor }

`inline`

```cpp
inline void SetActor(FName Name, AActor * Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:478

Set an Actor pointer parameter.

---

#### SetObject { #setobject }

`inline`

```cpp
inline void SetObject(FName Name, UObject * Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:486

Set a UObject pointer parameter.

---

#### SetName { #setname }

`inline`

```cpp
inline void SetName(FName Name, FName Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:495

Set an FName parameter. FName is POD (NAME_INDEX + NAME_NUMBER, 8 bytes) and is memcpy-safe in the type-erased data storage.

---

#### SetEnum { #setenum }

`inline`

```cpp
inline void SetEnum(FName Name, int64 Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:506

Set an enum parameter. Enums are always normalized to int64 in the data storage, regardless of the backing property's actual underlying width. The narrow-cast into the final storage happens at resolve time, where the owning FProperty is known (see WriteEnumInt64ToProperty).

---

#### SetDelegate { #setdelegate }

`inline`

```cpp
inline void SetDelegate(FName Name, const FScriptDelegate & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:516

Set a single-cast delegate binding. The delegate is stored in a parallel map (not the POD byte array) and applied at activation time via ApplyDelegateBindings on the type asset.

---

#### HasValue { #hasvalue }

`const` `inline`

```cpp
inline bool HasValue(FName Name) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:526

Check if a parameter exists by name (POD / actor / object / struct / delegate).

---

#### Get { #get-3 }

`const` `inline`

```cpp
template<typename T> inline bool Get(FName Name, T & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:534

Try to get a typed value. Returns false if not found or type mismatch.

---

#### CopyRawTo { #copyrawto }

`const` `inline`

```cpp
inline int32 CopyRawTo(FName Name, uint8 * Dest, int32 DestSize, EComposableCameraPinType ExpectedPinType, const UScriptStruct * ExpectedStructType = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:567

Copy a parameter's raw bytes into a destination buffer, with strict PinType + exact-size validation, plus exact type identity for generic Structs.

Returns the number of bytes copied (== DestSize on success), or 0 on any of: parameter not found, PinType mismatch, Data.Num() != DestSize, or a generic Struct with missing/mismatched source or destination type.

Strict validation rationale: the prior signature accepted any source size `<= DestSize` and silently memcpy'd. A stale row entry that stored a Float (4 B Data) under a name now bound to an Actor target slot (8 B Dest) landed 4 bytes of float data in the lower half of the slot and left the upper 4 bytes whatever was already there; the immediately following `RefreshReferenceSlot` reinterpreted the result as `AActor*` and registered a fake pointer with the GC mirror. Next sweep crashed. Equality-on-size plus a PinType match forces a clean miss for any shape-wrong entry, and the caller's existing zero-init of the destination keeps the slot empty rather than half-populated.

Generic Struct callers must provide ExpectedStructType. Equal byte sizes do not establish compatibility: FGuid and FLinearColor both occupy 16 B. Missing identity is rejected rather than inferred from the destination. Structs requiring typed storage are also rejected, including hand-authored or legacy byte entries that bypassed ParameterValue::Set.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`ApplyStringValue`](#applystringvalue) `static` | Parse a serialized string into a typed entry and store it under ParameterName. |

---

#### ApplyStringValue { #applystringvalue }

`static`

```cpp
static bool ApplyStringValue(FComposableCameraParameterBlock & OutBlock, FName ParameterName, EComposableCameraPinType PinType, UScriptStruct * StructType, UEnum * EnumType, const FString & ValueString, FString * OutError = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:647

Parse a serialized string into a typed entry and store it under ParameterName.

This is the single string-to-typed-value entry point shared by the DataTable activation path and the DataTable row property-type customization. The two sides must round-trip through the same parser so that anything you can type in the editor is accepted identically at runtime.

Supported types: Bool, Int32, Float, Double: LexFromString Vector2D/3D/4, Rotator, Transform: ImportText on the matching core struct Struct: ImportText on the provided StructType Object: Resolved via FSoftObjectPath and sync-loaded Name: FName::FromString (no Unicode canonicalization) Enum: UEnum::GetValueByNameString, stored as int64

Unsupported (returns false, writes OutError): Actor. Actors are world-scoped and cannot be resolved from a DataTable asset. Use Object with a soft path to a CDO/archetype instead if you need a class reference.

**Returns**

true on success, false otherwise. On failure the OutBlock is left untouched for this key.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `OutBlock` | [`FComposableCameraParameterBlock`](#fcomposablecameraparameterblock) & | Parameter block to write into. |
| `ParameterName` | `FName` | Key the entry is stored under in OutBlock.Values. |
| `PinType` | [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | Target pin type. Dispatches the parse branch. |
| `StructType` | `UScriptStruct *` | Only read when PinType == Struct; ignored otherwise. |
| `EnumType` | `UEnum *` | Only read when PinType == Enum; ignored otherwise. Used to parse the display / authored name back to an int64 value (UEnum::GetValueByNameString). |
| `ValueString` | `const FString &` | The serialized value. Empty input is treated as a parse failure so callers can decide whether to fall back to the node pin's authored default. |
| `OutError` | `FString *` | Optional human-readable error written on failure. |
