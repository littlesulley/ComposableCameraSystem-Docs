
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
| `FName` | [`PinName`](#pinname-9)  |  |
| `const FProperty *` | [`Property`](#property-3)  |  |
| `int32` | [`FieldOffset`](#fieldoffset-2)  |  |
| `FName` | [`PropertyName`](#propertyname-1)  |  |

---

#### PinName { #pinname-9 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:70

---

#### Property { #property-3 }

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

---

#### PropertyName { #propertyname-1 }

```cpp
FName PropertyName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:73
