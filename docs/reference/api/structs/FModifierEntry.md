
# FModifierEntry { #fmodifierentry }

```cpp
#include <ComposableCameraNamespaces.h>
```

```cpp
struct FModifierEntry
```

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:19

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraModifierBase`](../modifiers/UComposableCameraModifierBase.md#ucomposablecameramodifierbase) > | [`Modifier`](#modifier)  |  |
| TObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) > | [`Asset`](#asset)  |  |
| `uint64` | [`RegistrationOrder`](#registrationorder)  |  |

---

#### Modifier { #modifier }

```cpp
TObjectPtr< UComposableCameraModifierBase > Modifier
```

Type: TObjectPtr< [`UComposableCameraModifierBase`](../modifiers/UComposableCameraModifierBase.md#ucomposablecameramodifierbase) >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:24

---

#### Asset { #asset }

```cpp
TObjectPtr< UComposableCameraNodeModifierDataAsset > Asset
```

Type: TObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:25

---

#### RegistrationOrder { #registrationorder }

```cpp
uint64 RegistrationOrder = 0
```

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:26

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`operator==`](#operator-10) `const` `inline` |  |
| `bool` | [`operator!=`](#operator-11) `const` `inline` |  |

---

#### operator== { #operator-10 }

`const` `inline`

```cpp
inline bool operator==(const FModifierEntry & Other) const
```

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:28

---

#### operator!= { #operator-11 }

`const` `inline`

```cpp
inline bool operator!=(const FModifierEntry & Other) const
```

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:33
