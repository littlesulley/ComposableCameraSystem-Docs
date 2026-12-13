
# FComposableCameraCompiledOutputPinSlot { #fcomposablecameracompiledoutputpinslot }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledOutputPinSlot
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:41

Pre-resolved output-pin slot descriptor for O(1) SetOutputPinValue writes without per-frame TMap hashing in OutputPinOffsets or SlotShapes.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PinName`](#pinname-8)  |  |
| `int32` | [`Offset`](#offset-4)  |  |
| `int32` | [`ByteSize`](#bytesize-3)  |  |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-9)  |  |

---

#### PinName { #pinname-8 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:43

---

#### Offset { #offset-4 }

```cpp
int32 Offset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:44

---

#### ByteSize { #bytesize-3 }

```cpp
int32 ByteSize = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:45

---

#### PinType { #pintype-9 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:46
