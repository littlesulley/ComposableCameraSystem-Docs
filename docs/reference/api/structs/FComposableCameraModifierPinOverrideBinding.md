
# FComposableCameraModifierPinOverrideBinding { #fcomposablecameramodifierpinoverridebinding }

```cpp
#include <ComposableCameraCameraNodeBase.h>
```

```cpp
struct FComposableCameraModifierPinOverrideBinding
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:68

Cached pin/property identity for an active Modifier override.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PinName`](#pinname-7)  |  |
| `const FProperty *` | [`Property`](#property-2)  |  |
| `int32` | [`FieldOffset`](#fieldoffset-2)  |  |

---

#### PinName { #pinname-7 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:70

---

#### Property { #property-2 }

```cpp
const FProperty * Property = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:71

---

#### FieldOffset { #fieldoffset-2 }

```cpp
int32 FieldOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:72
