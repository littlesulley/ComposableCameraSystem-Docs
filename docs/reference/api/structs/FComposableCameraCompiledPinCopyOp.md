
# FComposableCameraCompiledPinCopyOp { #fcomposablecameracompiledpincopyop }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledPinCopyOp
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:21

Pre-folded per-frame input-pin copy instruction.

Built once when [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) compiles its layout: Wired / Variable-Get > Exposed Parameter > Per-Instance Default Override. Pins with none of those three sources emit NO instruction at all (the node keeps its duplicated template UPROPERTY value with zero per-frame work).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`SourceDataOffset`](#sourcedataoffset)  |  |
| `int32` | [`DestPropertyOffset`](#destpropertyoffset)  |  |
| `int32` | [`ByteSize`](#bytesize-2)  |  |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-6)  |  |
| `uint8` | [`EnumDestWidth`](#enumdestwidth)  | Destination integer width in bytes (1, 2, 4, or 8) when PinType == Enum. |
| `bool` | [`bIsNativeBool`](#bisnativebool)  | True when PinType == Bool and BackingProperty is a native C++ bool (false for uint8 : 1 bitfields). |
| `FName` | [`PinName`](#pinname-5)  |  |
| `const FProperty *` | [`BackingProperty`](#backingproperty-1)  |  |

---

#### SourceDataOffset { #sourcedataoffset }

```cpp
int32 SourceDataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:23

---

#### DestPropertyOffset { #destpropertyoffset }

```cpp
int32 DestPropertyOffset = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:24

---

#### ByteSize { #bytesize-2 }

```cpp
int32 ByteSize = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:25

---

#### PinType { #pintype-6 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:26

---

#### EnumDestWidth { #enumdestwidth }

```cpp
uint8 EnumDestWidth = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:28

Destination integer width in bytes (1, 2, 4, or 8) when PinType == Enum.

---

#### bIsNativeBool { #bisnativebool }

```cpp
bool bIsNativeBool = true
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:30

True when PinType == Bool and BackingProperty is a native C++ bool (false for uint8 : 1 bitfields).

---

#### PinName { #pinname-5 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:31

---

#### BackingProperty { #backingproperty-1 }

```cpp
const FProperty * BackingProperty = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:32
