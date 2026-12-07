
# FComposableCameraModifierUpdateResult { #fcomposablecameramodifierupdateresult }

```cpp
#include <ComposableCameraModifierManager.h>
```

```cpp
struct FComposableCameraModifierUpdateResult
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:16

Result of one effective-Modifier selection pass for the current camera.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bChanged`](#bchanged-1)  |  |
| `bool` | [`bRequiresCameraReactivation`](#brequirescamerareactivation)  |  |
| `FString` | [`ReactivationReason`](#reactivationreason)  | First legacy edge that requested reactivation; diagnostic only. |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`CameraTransition`](#cameratransition)  |  |

---

#### bChanged { #bchanged-1 }

```cpp
bool bChanged = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:18

---

#### bRequiresCameraReactivation { #brequirescamerareactivation }

```cpp
bool bRequiresCameraReactivation = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:19

---

#### ReactivationReason { #reactivationreason }

```cpp
FString ReactivationReason
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:21

First legacy edge that requested reactivation; diagnostic only.

---

#### CameraTransition { #cameratransition }

```cpp
UComposableCameraTransitionBase * CameraTransition = nullptr
```

Type: [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) *

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraModifierManager.h:22
