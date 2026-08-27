# FComposableCameraModifierPinOverrideBinding { #fcomposablecameramodifierpinoverridebinding }

```cpp
#include <ComposableCameraCameraNodeBase.h>
```

Cached pin/property identity for an active in-place Modifier override.

`UComposableCameraCameraNodeBase` stores these bindings while a
`ModifyExistingInstance` Modifier owns a pin-backed property. Explicit
`GetInputPinValue<T>()` calls consult this cache before reading the lower
RuntimeDataBlock layer, so node code sees the current Modifier value until the
override is released.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PinName`](#pinname) | Input pin read through the in-place override. |
| `const FProperty *` | [`Property`](#property) | Reflected node property currently owned by the in-place Modifier. |
| `int32` | [`FieldOffset`](#fieldoffset) | Byte offset used to unregister the override when the property exits. |

---

#### PinName { #pinname }

```cpp
FName PinName
```

Input pin read through the in-place override.

---

#### Property { #property }

```cpp
const FProperty * Property = nullptr
```

Reflected node property currently owned by the in-place Modifier.

---

#### FieldOffset { #fieldoffset }

```cpp
int32 FieldOffset = INDEX_NONE
```

Byte offset used to unregister the override when the property exits.
