
# FComposableCameraCompiledOutputPinSlot { #fcomposablecameracompiledoutputpinslot }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledOutputPinSlot
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:39

Pre-resolved output-pin slot descriptor for O(1) SetOutputPinValue writes without per-frame TMap hashing in OutputPinOffsets or SlotShapes.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PinName`](#pinname-7)  |  |
| `int32` | [`Offset`](#offset-3)  |  |
| `int32` | [`ByteSize`](#bytesize-3)  |  |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-8)  |  |

---

#### PinName { #pinname-7 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:41

---

#### Offset { #offset-3 }

```cpp
int32 Offset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:42

---

#### ByteSize { #bytesize-3 }

```cpp
int32 ByteSize = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:43

---

#### PinType { #pintype-8 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:44
