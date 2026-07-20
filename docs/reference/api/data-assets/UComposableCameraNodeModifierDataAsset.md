# UComposableCameraNodeModifierDataAsset { #ucomposablecameranodemodifierdataasset }

```cpp
#include <ComposableCameraModifierDataAsset.h>
```

> **Inherits:** `UDataAsset`

Data asset for node modifiers. Every entry is a fixed base wrapper selecting either a generic node-property override or a custom modifier subclass. Modifiers can only be applied to non-transient cameras.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< TObjectPtr< UComposableCameraModifierBase > >` | [`Modifiers`](#modifiers-1) | Modifier wrappers. |
| `TObjectPtr< UComposableCameraTransitionBase >` | [`OverrideEnterTransition`](#overrideentertransition) | Transition used when this group is applied; falls back to the camera default when null. |
| `TObjectPtr< UComposableCameraTransitionBase >` | [`OverrideExitTransition`](#overrideexittransition) | Transition used when this group is removed; falls back to the camera default when null. |
| `FGameplayTagQuery` | [`CameraTagQuery`](#cameratagquery) | Boolean gameplay-tag expression selecting cameras. Empty means all cameras. |
| `FGameplayTagContainer` | [`CameraTags`](#cameratags) | Deprecated exact-match legacy list migrated to an ANY query during `PostLoad`. |
| `int32` | [`Priority`](#priority) | Higher priority wins when several assets target the same node class. |

---

#### Modifiers { #modifiers-1 }

```cpp
TArray< TObjectPtr< UComposableCameraModifierBase > > Modifiers
```

---

#### OverrideEnterTransition { #overrideentertransition }

```cpp
TObjectPtr< UComposableCameraTransitionBase > OverrideEnterTransition
```

---

#### OverrideExitTransition { #overrideexittransition }

```cpp
TObjectPtr< UComposableCameraTransitionBase > OverrideExitTransition
```

---

#### CameraTagQuery { #cameratagquery }

```cpp
FGameplayTagQuery CameraTagQuery
```

---

#### CameraTags { #cameratags }

```cpp
FGameplayTagContainer CameraTags
```

---

#### Priority { #priority }

```cpp
int32 Priority { 0 }
```

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`MatchesCameraTags`](#matchescameratags) `const` | Empty queries match every camera. |
| `void` | [`PostLoad`](#postload) `virtual` | Migrates legacy `CameraTags` data. |

---

#### MatchesCameraTags { #matchescameratags }

`const`

```cpp
bool MatchesCameraTags(const FGameplayTagContainer & InCameraTags) const
```

---

#### PostLoad { #postload }

`virtual`

```cpp
virtual void PostLoad()
```
