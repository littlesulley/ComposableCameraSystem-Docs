# FComposableCameraModifierUpdateResult { #fcomposablecameramodifierupdateresult }

```cpp
#include <ComposableCameraModifierManager.h>
```

Result of one effective-Modifier selection pass for the current camera.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bChanged`](#bchanged) | True when the selected effective modifier set changed. |
| `bool` | [`bRequiresCameraReactivation`](#brequirescamerareactivation) | True when the change must rebuild the current camera. |
| `UComposableCameraTransitionBase *` | [`CameraTransition`](#cameratransition) | Camera-pose transition selected for `ReactivateCamera` changes. |
| `UComposableCameraModifierTransitionBase *` | [`ModifierTransition`](#modifiertransition) | Value transition selected for `ModifyExistingInstance` changes. |

---

#### bChanged { #bchanged }

```cpp
bool bChanged = false
```

---

#### bRequiresCameraReactivation { #brequirescamerareactivation }

```cpp
bool bRequiresCameraReactivation = false
```

---

#### CameraTransition { #cameratransition }

```cpp
UComposableCameraTransitionBase * CameraTransition = nullptr
```

---

#### ModifierTransition { #modifiertransition }

```cpp
UComposableCameraModifierTransitionBase * ModifierTransition = nullptr
```
