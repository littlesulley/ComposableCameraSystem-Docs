
# FSlotShape { #fslotshape }

```cpp
#include <ComposableCameraRuntimeDataBlock.h>
```

`AllocateSlot` records the pin type and byte size for every byte-backed slot and synthetic struct offset. `ReadValue<T>` and `WriteValue<T>` check this metadata before accessing the slot.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `EComposableCameraPinType` | [`PinType`](#pintype-3)  |  |
| `int32` | [`Size`](#size)  |  |
| `TObjectPtr< UScriptStruct >` | [`StructType`](#structtype-3) | Exact reflected type for a Struct slot. |

---

#### PinType { #pintype-3 }

```cpp
EComposableCameraPinType PinType = 
```

---

#### Size { #size }

```cpp
int32 Size = 0
```

---

#### StructType { #structtype-3 }

```cpp
TObjectPtr< UScriptStruct > StructType = nullptr
```

For Struct slots, the requested type's `StaticStruct()` must match before `CopyScriptStruct` runs. The check applies in every build configuration.
