# UComposableCameraModifierManager { #ucomposablecameramodifiermanager }

```cpp
#include <ComposableCameraModifierManager.h>
```

> **Inherits:** `UObject`

An object managing all camera modifiers for a player camera manager.

The manager selects effective modifier assets for the current camera and reports
whether a change should reactivate the camera or reconcile in-place value
bindings.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddModifier`](#addmodifier) | Register a modifier data asset. |
| `void` | [`RemoveModifier`](#removemodifier) | Remove a previously registered modifier data asset. |
| `FComposableCameraModifierData &` | [`GetModifierData`](#getmodifierdata) `inline` | Access registered candidates and current effective modifiers. |
| `const FComposableCameraModifierData &` | [`GetModifierData`](#getmodifierdata-1) `const` `inline` | Const overload for read-only access by debug tooling and inspectors. |

---

#### AddModifier { #addmodifier }

```cpp
void AddModifier(UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

---

#### RemoveModifier { #removemodifier }

```cpp
void RemoveModifier(UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

---

#### GetModifierData { #getmodifierdata }

`inline`

```cpp
inline FComposableCameraModifierData & GetModifierData()
```

---

#### GetModifierData { #getmodifierdata-1 }

`const` `inline`

```cpp
inline const FComposableCameraModifierData & GetModifierData() const
```

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-5) `static` | Adds references for modifier assets stored inside non-reflected nested maps. |

---

#### AddReferencedObjects { #addreferencedobjects-5 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FComposableCameraModifierData` | [`ModifierData`](#modifierdata) | Registered and effective modifier storage. |

---

#### ModifierData { #modifierdata }

```cpp
FComposableCameraModifierData ModifierData
```
