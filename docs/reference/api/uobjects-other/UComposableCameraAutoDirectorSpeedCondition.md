
# UComposableCameraAutoDirectorSpeedCondition { #ucomposablecameraautodirectorspeedcondition }

```cpp
#include <ComposableCameraAutoDirectorDataAsset.h>
```

```cpp
class UComposableCameraAutoDirectorSpeedCondition
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:94

> **Inherits:** [`UComposableCameraAutoDirectorConditionBase`](UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase)

Zero-allocation native condition matching subject actor velocity magnitude (2D horizontal or 3D).

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`bHorizontalOnly`](#bhorizontalonly) | `variable` | Declared here |
| [`MinSpeed`](#minspeed) | `variable` | Declared here |
| [`bUseMaxSpeed`](#busemaxspeed) | `variable` | Declared here |
| [`MaxSpeed`](#maxspeed) | `variable` | Declared here |
| [`EvaluateNative`](#evaluatenative-1) | `function` | Declared here |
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
| `bool` | [`bHorizontalOnly`](#bhorizontalonly)  | Measure horizontal XY speed only (recommended so vertical jump/fall speed does not trigger sprint cameras). |
| `float` | [`MinSpeed`](#minspeed)  | Minimum speed in cm/s (inclusive). |
| `bool` | [`bUseMaxSpeed`](#busemaxspeed)  | Enable an upper speed bound. |
| `float` | [`MaxSpeed`](#maxspeed)  | Maximum speed in cm/s (inclusive) when bUseMaxSpeed is true. |

---

#### bHorizontalOnly { #bhorizontalonly }

```cpp
bool bHorizontalOnly = true
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:101

Measure horizontal XY speed only (recommended so vertical jump/fall speed does not trigger sprint cameras).

---

#### MinSpeed { #minspeed }

```cpp
float MinSpeed = 300.0f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:105

Minimum speed in cm/s (inclusive).

---

#### bUseMaxSpeed { #busemaxspeed }

```cpp
bool bUseMaxSpeed = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:109

Enable an upper speed bound.

---

#### MaxSpeed { #maxspeed }

```cpp
float MaxSpeed = 1200.0f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:113

Maximum speed in cm/s (inclusive) when bUseMaxSpeed is true.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`EvaluateNative`](#evaluatenative-1) `virtual` `const` `override` | Native C++ predicate override. |

---

#### EvaluateNative { #evaluatenative-1 }

`virtual` `const` `override`

```cpp
virtual bool EvaluateNative(const AActor * SubjectActor, const AComposableCameraPlayerCameraManager * CameraManager) const override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:116

Native C++ predicate override.

##### Reimplements

- [`UComposableCameraAutoDirectorConditionBase::EvaluateNative`](UComposableCameraAutoDirectorConditionBase.md#evaluatenative)
