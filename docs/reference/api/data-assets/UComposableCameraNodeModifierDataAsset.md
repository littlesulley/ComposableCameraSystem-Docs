
# UComposableCameraNodeModifierDataAsset { #ucomposablecameranodemodifierdataasset }

```cpp
#include <ComposableCameraModifierDataAsset.h>
```

```cpp
class UComposableCameraNodeModifierDataAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:31

> **Inherits:** `UDataAsset`

Data asset for node modifiers. Every entry is a fixed base wrapper selecting either a generic node-property override or a custom Modifier subclass. Modifiers can only be applied to non-transient cameras.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraModifierApplyMode`](../enumerations/Enumerations.md#ecomposablecameramodifierapplymode) | [`ApplyMode`](#applymode)  | Existing assets deserialize to ReactivateCamera because it is value zero. ModifyExistingInstance is opt-in and never inserts nodes into the Evaluation Tree. |
| TArray< TObjectPtr< [`UComposableCameraModifierBase`](../modifiers/UComposableCameraModifierBase.md#ucomposablecameramodifierbase) > > | [`Modifiers`](#modifiers-1)  |  |
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`OverrideEnterTransition`](#overrideentertransition)  |  |
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`OverrideExitTransition`](#overrideexittransition)  |  |
| TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) > | [`OverrideEnterValueTransition`](#overrideentervaluetransition)  | Value transition for properties owned only by this newly effective in-place Modifier. Null means immediate. |
| TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) > | [`OverrideReplaceValueTransition`](#overridereplacevaluetransition)  | Value transition used when a property is overridden by both the old and new effective in-place Modifiers. Null preserves legacy selection: desired Enter when its priority is at least the previous priority, otherwise previous Exit. Use a zero-duration transition for an explicitly immediate replacement. |
| TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) > | [`OverrideExitValueTransition`](#overrideexitvaluetransition)  | Value transition for properties owned only by this previous in-place Modifier. Null means immediate. |
| `FGameplayTagQuery` | [`CameraTagQuery`](#cameratagquery)  | Boolean gameplay-tag expression selecting cameras for this modifier group. Empty means all cameras. Supports nested ALL / ANY / NONE expressions. |
| `FGameplayTagContainer` | [`CameraTags`](#cameratags-3)  | Legacy exact-match list. Migrated to an ANY query during PostLoad. |
| `int32` | [`Priority`](#priority-2)  |  |

---

#### ApplyMode { #applymode }

```cpp
EComposableCameraModifierApplyMode ApplyMode =
EComposableCameraModifierApplyMode::ReactivateCamera
```

Type: [`EComposableCameraModifierApplyMode`](../enumerations/Enumerations.md#ecomposablecameramodifierapplymode)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:48

Existing assets deserialize to ReactivateCamera because it is value zero. ModifyExistingInstance is opt-in and never inserts nodes into the Evaluation Tree.

---

#### Modifiers { #modifiers-1 }

```cpp
TArray< TObjectPtr< UComposableCameraModifierBase > > Modifiers
```

Type: TArray< TObjectPtr< [`UComposableCameraModifierBase`](../modifiers/UComposableCameraModifierBase.md#ucomposablecameramodifierbase) > >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:53

---

#### OverrideEnterTransition { #overrideentertransition }

```cpp
TObjectPtr< UComposableCameraTransitionBase > OverrideEnterTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:58

---

#### OverrideExitTransition { #overrideexittransition }

```cpp
TObjectPtr< UComposableCameraTransitionBase > OverrideExitTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:63

---

#### OverrideEnterValueTransition { #overrideentervaluetransition }

```cpp
TObjectPtr< UComposableCameraModifierTransitionBase > OverrideEnterValueTransition
```

Type: TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:69

Value transition for properties owned only by this newly effective in-place Modifier. Null means immediate.

---

#### OverrideReplaceValueTransition { #overridereplacevaluetransition }

```cpp
TObjectPtr< UComposableCameraModifierTransitionBase > OverrideReplaceValueTransition
```

Type: TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:80

Value transition used when a property is overridden by both the old and new effective in-place Modifiers. Null preserves legacy selection: desired Enter when its priority is at least the previous priority, otherwise previous Exit. Use a zero-duration transition for an explicitly immediate replacement.

---

#### OverrideExitValueTransition { #overrideexitvaluetransition }

```cpp
TObjectPtr< UComposableCameraModifierTransitionBase > OverrideExitValueTransition
```

Type: TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:86

Value transition for properties owned only by this previous in-place Modifier. Null means immediate.

---

#### CameraTagQuery { #cameratagquery }

```cpp
FGameplayTagQuery CameraTagQuery
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:91

Boolean gameplay-tag expression selecting cameras for this modifier group. Empty means all cameras. Supports nested ALL / ANY / NONE expressions.

---

#### CameraTags { #cameratags-3 }

```cpp
FGameplayTagContainer CameraTags
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:96

Legacy exact-match list. Migrated to an ANY query during PostLoad.

---

#### Priority { #priority-2 }

```cpp
int32 Priority { 0 }
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:101

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`MatchesCameraTags`](#matchescameratags) `const` | Empty queries match every camera. |
| `void` | [`PostLoad`](#postload-4) `virtual` `override` |  |

---

#### MatchesCameraTags { #matchescameratags }

`const`

```cpp
bool MatchesCameraTags(const FGameplayTagContainer & InCameraTags) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:104

Empty queries match every camera.

---

#### PostLoad { #postload-4 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:106
