
# FComposableCameraParameterValue { #fcomposablecameraparametervalue }

```cpp
#include <ComposableCameraParameterBlock.h>
```

```cpp
struct FComposableCameraParameterValue
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:37

A single parameter value in a ParameterBlock. POD values use bytes; object values use a GC-visible reference field.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-1)  | The pin type of this value. |
| `TArray< uint8, TInlineAllocator< 96 > >` | [`Data`](#data)  | POD bytes (up to FTransform 96B inline without heap allocation), or an object-address snapshot. Object reads must use ObjectReference. |
| `TObjectPtr< UScriptStruct >` | [`StructType`](#structtype-1)  | Exact source type for generic POD Struct bytes; null for other pin types. |
| `TObjectPtr< UObject >` | [`ObjectReference`](#objectreference)  | Authoritative object storage: collectors may rewrite this field after ARO returns. |
| `bool` | [`bHasObjectReference`](#bhasobjectreference)  | Distinguishes legacy serialized entries from a canonical explicit null. |

---

#### PinType { #pintype-1 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:43

The pin type of this value.

---

#### Data { #data }

```cpp
TArray< uint8, TInlineAllocator< 96 > > Data
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:47

POD bytes (up to FTransform 96B inline without heap allocation), or an object-address snapshot. Object reads must use ObjectReference.

---

#### StructType { #structtype-1 }

```cpp
TObjectPtr< UScriptStruct > StructType = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:51

Exact source type for generic POD Struct bytes; null for other pin types.

---

#### ObjectReference { #objectreference }

```cpp
TObjectPtr< UObject > ObjectReference = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:55

Authoritative object storage: collectors may rewrite this field after ARO returns.

---

#### bHasObjectReference { #bhasobjectreference }

```cpp
bool bHasObjectReference = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:59

Distinguishes legacy serialized entries from a canonical explicit null.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PostSerialize`](#postserialize-1)  |  |
| `void` | [`Set`](#set) `inline` | Set a typed bytewise value. Generic Struct values requiring GC or typed ownership are rejected; use [FComposableCameraParameterBlock::SetStruct](FComposableCameraParameterBlock.md#setstruct). |
| `bool` | [`Get`](#get-2) `const` `inline` | Get a typed value. Returns false on: |

---

#### PostSerialize { #postserialize-1 }

```cpp
void PostSerialize(const FArchive & Ar)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:61

---

#### Set { #set }

`inline`

```cpp
template<typename T> inline void Set(EComposableCameraPinType InPinType, const T & Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:66

Set a typed bytewise value. Generic Struct values requiring GC or typed ownership are rejected; use [FComposableCameraParameterBlock::SetStruct](FComposableCameraParameterBlock.md#setstruct).

---

#### Get { #get-2 }

`const` `inline`

```cpp
template<typename T> inline bool Get(T & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:104

Get a typed value. Returns false on:

* byte-size mismatch (`Data.Num() != sizeof(T)`),
* PinType mismatch (e.g. `Get<float>` on an Int32 entry. Same size, wrong meaning),
* unsupported T (no PinType maps to this template parameter),
* for UObject pointers, when the stored pointer fails `IsA<T>()`.

Strict validation rationale: the prior signature only checked `Data.Num()`, so any same-size cross-type read silently succeeded -`Get<float>` would read an `int32` entry's bit pattern as a float, `Get<UCurveFloat*>` would return any `UObject*` cast to `UCurveFloat*` regardless of actual class. The runtime path is already guarded by `CopyRawTo`'s PinType + size check; this validates the public C++ template entry point so manual callers cannot type-pun through it either.
