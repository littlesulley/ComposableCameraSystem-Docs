
# UComposableCameraAutoDirectorAirborneCondition { #ucomposablecameraautodirectorairbornecondition }

```cpp
#include <ComposableCameraAutoDirectorDataAsset.h>
```

```cpp
class UComposableCameraAutoDirectorAirborneCondition
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:123

> **Inherits:** [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase)

Zero-allocation native condition matching whether the subject pawn is airborne/falling or grounded.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`bRequireFalling`](#brequirefalling) | `variable` | Declared here |
| [`EvaluateNative`](#evaluatenative-2) | `function` | Declared here |
| [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase-1) | `function` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |
| [`PostInitProperties`](UComposableCameraAutoDirectorConditionBase.md#postinitproperties-2) | `function` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |
| [`Evaluate`](UComposableCameraAutoDirectorConditionBase.md#evaluate-11) | `function` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |
| [`EvaluateNative`](UComposableCameraAutoDirectorConditionBase.md#evaluatenative) | `function` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |
| [`K2_EvaluateCondition`](UComposableCameraAutoDirectorConditionBase.md#k2_evaluatecondition) | `function` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |
| [`bHasBlueprintEvaluateOverride`](UComposableCameraAutoDirectorConditionBase.md#bhasblueprintevaluateoverride-1) | `variable` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |
| [`RefreshBlueprintOverrideFlag`](UComposableCameraAutoDirectorConditionBase.md#refreshblueprintoverrideflag) | `function` | Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) |

### Inherited from [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase-1)  |  |
| `function` | [`PostInitProperties`](UComposableCameraAutoDirectorConditionBase.md#postinitproperties-2) `virtual` `override` |  |
| `function` | [`Evaluate`](UComposableCameraAutoDirectorConditionBase.md#evaluate-11) `const` | Fast runtime entry point: avoids ProcessEvent unless a Blueprint subclass implements K2_EvaluateCondition. |
| `function` | [`EvaluateNative`](UComposableCameraAutoDirectorConditionBase.md#evaluatenative) `virtual` `const` `inline` | Native C++ predicate override. |
| `function` | [`K2_EvaluateCondition`](UComposableCameraAutoDirectorConditionBase.md#k2_evaluatecondition) `const` | Blueprint predicate override. Only called when implemented in a Blueprint subclass. |
| `variable` | [`bHasBlueprintEvaluateOverride`](UComposableCameraAutoDirectorConditionBase.md#bhasblueprintevaluateoverride-1)  |  |
| `function` | [`RefreshBlueprintOverrideFlag`](UComposableCameraAutoDirectorConditionBase.md#refreshblueprintoverrideflag)  |  |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bRequireFalling`](#brequirefalling)  | True = match when falling/airborne; False = match when grounded (not falling). |

---

#### bRequireFalling { #brequirefalling }

```cpp
bool bRequireFalling = true
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:130

True = match when falling/airborne; False = match when grounded (not falling).

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`EvaluateNative`](#evaluatenative-2) `virtual` `const` `override` | Native C++ predicate override. |

---

#### EvaluateNative { #evaluatenative-2 }

`virtual` `const` `override`

```cpp
virtual bool EvaluateNative(const AActor * SubjectActor, const AComposableCameraPlayerCameraManager * CameraManager) const override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:133

Native C++ predicate override.

##### Reimplements

- [`UComposableCameraAutoDirectorConditionBase::EvaluateNative`](UComposableCameraAutoDirectorConditionBase.md#evaluatenative)
