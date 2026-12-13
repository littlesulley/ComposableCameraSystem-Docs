
# UComposableCameraModifierManager { #ucomposablecameramodifiermanager }

```cpp
#include <ComposableCameraModifierManager.h>
```

```cpp
class UComposableCameraModifierManager
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:29

> **Inherits:** `UObject`

An actor managing all camera modifiers.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddModifier`](#addmodifier)  |  |
| `void` | [`RemoveModifier`](#removemodifier)  |  |
| [`FComposableCameraModifierData`](../structs/FComposableCameraModifierData.md#fcomposablecameramodifierdata) & | [`GetModifierData`](#getmodifierdata) `inline` |  |
| const [`FComposableCameraModifierData`](../structs/FComposableCameraModifierData.md#fcomposablecameramodifierdata) & | [`GetModifierData`](#getmodifierdata-1) `const` `inline` | Const overload for read-only access (debug tooling / inspectors). Returns the same struct by const reference - callers can iterate the ModifierData / EffectiveModifiers maps but cannot mutate them. |

---

#### AddModifier { #addmodifier }

```cpp
void AddModifier(UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:41

---

#### RemoveModifier { #removemodifier }

```cpp
void RemoveModifier(UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:42

---

#### GetModifierData { #getmodifierdata }

`inline`

```cpp
inline FComposableCameraModifierData & GetModifierData()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:73

---

#### GetModifierData { #getmodifierdata-1 }

`const` `inline`

```cpp
inline const FComposableCameraModifierData & GetModifierData() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:78

Const overload for read-only access (debug tooling / inspectors). Returns the same struct by const reference - callers can iterate the ModifierData / EffectiveModifiers maps but cannot mutate them.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-12) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-12 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:39

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraModifierData`](../structs/FComposableCameraModifierData.md#fcomposablecameramodifierdata) | [`ModifierData`](#modifierdata)  |  |
| `uint64` | [`NextRegistrationOrder`](#nextregistrationorder)  |  |

---

#### ModifierData { #modifierdata }

```cpp
FComposableCameraModifierData ModifierData
```

Type: [`FComposableCameraModifierData`](../structs/FComposableCameraModifierData.md#fcomposablecameramodifierdata)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:81

---

#### NextRegistrationOrder { #nextregistrationorder }

```cpp
uint64 NextRegistrationOrder = 1
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:82
