# FComposableCameraModifierData { #fcomposablecameramodifierdata }

```cpp
#include <ComposableCameraModifierManager.h>
```

Modifier manager storage for all registered candidates and the current
effective modifier set.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `T_NodeModifierArray` | [`ModifierData`](#modifierdata-1) | All registered candidates grouped by exact target node class. Each candidate's `CameraTagQuery` is evaluated when the active camera changes. |
| `T_NodeModifier` | [`EffectiveModifiers`](#effectivemodifiers) | Effective modifiers used by the current camera. For each node type, the highest-priority matching modifier is tracked. |

---

#### ModifierData { #modifierdata-1 }

```cpp
T_NodeModifierArray ModifierData
```

---

#### EffectiveModifiers { #effectivemodifiers }

```cpp
T_NodeModifier EffectiveModifiers
```

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `FComposableCameraModifierUpdateResult` | [`UpdateEffectiveModifiers`](#updateeffectivemodifiers) | Update `EffectiveModifiers` and classify the change as camera reactivation or in-place value mutation. |
| `T_NodeModifier &` | [`GetEffectiveModifiers`](#geteffectivemodifiers) `inline` | Get current effective modifiers. |

---

#### UpdateEffectiveModifiers { #updateeffectivemodifiers }

```cpp
FComposableCameraModifierUpdateResult UpdateEffectiveModifiers(
    AComposableCameraCameraBase * Camera)
```

---

#### GetEffectiveModifiers { #geteffectivemodifiers }

`inline`

```cpp
inline T_NodeModifier & GetEffectiveModifiers()
```
