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
| `UComposableCameraModifierTransitionBase *` | [`ModifierTransition`](#modifiertransition) | Compatibility summary for callers that still force one value transition over an entire update. PCM production evaluation derives property-local Enter / Replace / Exit transitions from the effective assets. |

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

Compatibility summary for callers that still force one value transition over an
entire update. PCM production evaluation derives property-local Enter / Replace
/ Exit transitions from the effective assets.
