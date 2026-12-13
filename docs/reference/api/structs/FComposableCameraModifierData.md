
# FComposableCameraModifierData { #fcomposablecameramodifierdata }

```cpp
#include <ComposableCameraModifierManager.h>
```

```cpp
struct FComposableCameraModifierData
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:45

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`ComposableCameraModifier::T_NodeModifierArray`](../helpers/ComposableCameraModifier.md#t_nodemodifierarray) | [`ModifierData`](#modifierdata-1)  |  |
| [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier) | [`EffectiveModifiers`](#effectivemodifiers)  |  |

---

#### ModifierData { #modifierdata-1 }

```cpp
ComposableCameraModifier::T_NodeModifierArray ModifierData
```

Type: [`ComposableCameraModifier::T_NodeModifierArray`](../helpers/ComposableCameraModifier.md#t_nodemodifierarray)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:49

---

#### EffectiveModifiers { #effectivemodifiers }

```cpp
ComposableCameraModifier::T_EffectiveModifier EffectiveModifiers
```

Type: [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:54

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraModifierUpdateResult`](FComposableCameraModifierUpdateResult.md#fcomposablecameramodifierupdateresult) | [`UpdateEffectiveModifiers`](#updateeffectivemodifiers)  |  |
| [`FComposableCameraModifierUpdateResult`](FComposableCameraModifierUpdateResult.md#fcomposablecameramodifierupdateresult) | [`UpdateEffectiveModifiers`](#updateeffectivemodifiers-1)  |  |
| [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier) & | [`GetEffectiveModifiers`](#geteffectivemodifiers) `inline` |  |

---

#### UpdateEffectiveModifiers { #updateeffectivemodifiers }

```cpp
FComposableCameraModifierUpdateResult UpdateEffectiveModifiers(FComposableCameraEvaluator & Evaluator, bool bCommitToEvaluator = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:59

---

#### UpdateEffectiveModifiers { #updateeffectivemodifiers-1 }

```cpp
FComposableCameraModifierUpdateResult UpdateEffectiveModifiers(UComposableCameraInstance * Camera, bool bCommitToEvaluator = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:62

---

#### GetEffectiveModifiers { #geteffectivemodifiers }

`inline`

```cpp
inline ComposableCameraModifier::T_EffectiveModifier & GetEffectiveModifiers()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:67

## FComposableCameraModifierData { #fcomposablecameramodifierdata }

```cpp
#include <ComposableCameraModifierManager.h>
```

```cpp
struct FComposableCameraModifierData
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:45

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`ComposableCameraModifier::T_NodeModifierArray`](../helpers/ComposableCameraModifier.md#t_nodemodifierarray) | [`ModifierData`](#modifierdata-1)  |  |
| [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier) | [`EffectiveModifiers`](#effectivemodifiers)  |  |

---

#### ModifierData { #modifierdata-1 }

```cpp
ComposableCameraModifier::T_NodeModifierArray ModifierData
```

Type: [`ComposableCameraModifier::T_NodeModifierArray`](../helpers/ComposableCameraModifier.md#t_nodemodifierarray)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:49

---

#### EffectiveModifiers { #effectivemodifiers }

```cpp
ComposableCameraModifier::T_EffectiveModifier EffectiveModifiers
```

Type: [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:54

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraModifierUpdateResult`](FComposableCameraModifierUpdateResult.md#fcomposablecameramodifierupdateresult) | [`UpdateEffectiveModifiers`](#updateeffectivemodifiers)  |  |
| [`FComposableCameraModifierUpdateResult`](FComposableCameraModifierUpdateResult.md#fcomposablecameramodifierupdateresult) | [`UpdateEffectiveModifiers`](#updateeffectivemodifiers-1)  |  |
| [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier) & | [`GetEffectiveModifiers`](#geteffectivemodifiers) `inline` |  |

---

#### UpdateEffectiveModifiers { #updateeffectivemodifiers }

```cpp
FComposableCameraModifierUpdateResult UpdateEffectiveModifiers(FComposableCameraEvaluator & Evaluator, bool bCommitToEvaluator = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:59

---

#### UpdateEffectiveModifiers { #updateeffectivemodifiers-1 }

```cpp
FComposableCameraModifierUpdateResult UpdateEffectiveModifiers(UComposableCameraInstance * Camera, bool bCommitToEvaluator = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:62

---

#### GetEffectiveModifiers { #geteffectivemodifiers }

`inline`

```cpp
inline ComposableCameraModifier::T_EffectiveModifier & GetEffectiveModifiers()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:67
