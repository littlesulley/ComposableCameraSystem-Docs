
# UComposableCameraAutoDirectorConditionBase { #ucomposablecameraautodirectorconditionbase }

```cpp
#include <ComposableCameraAutoDirectorDataAsset.h>
```

```cpp
class UComposableCameraAutoDirectorConditionBase
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:61

> **Inherits:** `UObject`
> **Subclassed by:** [`UComposableCameraAutoDirectorAirborneCondition`](UComposableCameraAutoDirectorAirborneCondition.md#ucomposablecameraautodirectorairbornecondition), [`UComposableCameraAutoDirectorCompoundCondition`](UComposableCameraAutoDirectorCompoundCondition.md#ucomposablecameraautodirectorcompoundcondition), [`UComposableCameraAutoDirectorSpeedCondition`](UComposableCameraAutoDirectorSpeedCondition.md#ucomposablecameraautodirectorspeedcondition)

Optional instanced condition predicate evaluated alongside a rule's GameplayTagQuery. Native C++ subclasses execute via direct vtable dispatch with zero ProcessEvent overhead; Blueprint subclasses override Evaluate Condition (K2_EvaluateCondition).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraAutoDirectorConditionBase`](#ucomposablecameraautodirectorconditionbase-1)  |  |
| `void` | [`PostInitProperties`](#postinitproperties-2) `virtual` `override` |  |
| `bool` | [`Evaluate`](#evaluate-11) `const` | Fast runtime entry point: avoids ProcessEvent unless a Blueprint subclass implements K2_EvaluateCondition. |

---

#### UComposableCameraAutoDirectorConditionBase { #ucomposablecameraautodirectorconditionbase-1 }

```cpp
UComposableCameraAutoDirectorConditionBase()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:66

---

#### PostInitProperties { #postinitproperties-2 }

`virtual` `override`

```cpp
virtual void PostInitProperties() override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:68

---

#### Evaluate { #evaluate-11 }

`const`

```cpp
bool Evaluate(const AActor * SubjectActor, const AComposableCameraPlayerCameraManager * CameraManager) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:71

Fast runtime entry point: avoids ProcessEvent unless a Blueprint subclass implements K2_EvaluateCondition.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`EvaluateNative`](#evaluatenative) `virtual` `const` `inline` | Native C++ predicate override. |
| `bool` | [`K2_EvaluateCondition`](#k2_evaluatecondition) `const` | Blueprint predicate override. Only called when implemented in a Blueprint subclass. |

---

#### EvaluateNative { #evaluatenative }

`virtual` `const` `inline`

```cpp
virtual inline bool EvaluateNative(const AActor * SubjectActor, const AComposableCameraPlayerCameraManager * CameraManager) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:75

Native C++ predicate override.

##### Reimplemented by

- [`UComposableCameraAutoDirectorAirborneCondition::EvaluateNative`](UComposableCameraAutoDirectorAirborneCondition.md#evaluatenative-2)
- [`UComposableCameraAutoDirectorCompoundCondition::EvaluateNative`](UComposableCameraAutoDirectorCompoundCondition.md#evaluatenative-3)
- [`UComposableCameraAutoDirectorSpeedCondition::EvaluateNative`](UComposableCameraAutoDirectorSpeedCondition.md#evaluatenative-1)

---

#### K2_EvaluateCondition { #k2_evaluatecondition }

`const`

```cpp
bool K2_EvaluateCondition(const AActor * SubjectActor, const AComposableCameraPlayerCameraManager * CameraManager) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:82

Blueprint predicate override. Only called when implemented in a Blueprint subclass.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bHasBlueprintEvaluateOverride`](#bhasblueprintevaluateoverride-1)  |  |

---

#### bHasBlueprintEvaluateOverride { #bhasblueprintevaluateoverride-1 }

```cpp
bool bHasBlueprintEvaluateOverride = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:87

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RefreshBlueprintOverrideFlag`](#refreshblueprintoverrideflag)  |  |

---

#### RefreshBlueprintOverrideFlag { #refreshblueprintoverrideflag }

```cpp
void RefreshBlueprintOverrideFlag()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:85
