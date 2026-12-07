
# UComposableCameraSimpleSpringInterpolator { #ucomposablecamerasimplespringinterpolator }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
class UComposableCameraSimpleSpringInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:60

> **Inherits:** [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase)

Simple exact spring interpolator.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`DampTime`](#damptime-1) | `variable` | Declared here |
| [`COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR`](#composablecamerasystem_declare_camera_interpolator-1) | `function` | Declared here |
| [`BuildDoubleInterpolator`](UComposableCameraInterpolatorBase.md#builddoubleinterpolator) | `function` | Inherited from [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) |
| [`BuildVector3dInterpolator`](UComposableCameraInterpolatorBase.md#buildvector3dinterpolator) | `function` | Inherited from [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) |
| [`BuildRotatorInterpolator`](UComposableCameraInterpolatorBase.md#buildrotatorinterpolator) | `function` | Inherited from [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) |

### Inherited from [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`BuildDoubleInterpolator`](UComposableCameraInterpolatorBase.md#builddoubleinterpolator) `virtual` `const` `inline` |  |
| `function` | [`BuildVector3dInterpolator`](UComposableCameraInterpolatorBase.md#buildvector3dinterpolator) `virtual` `const` `inline` |  |
| `function` | [`BuildRotatorInterpolator`](UComposableCameraInterpolatorBase.md#buildrotatorinterpolator) `virtual` `const` `inline` |  |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`DampTime`](#damptime-1)  |  |

---

#### DampTime { #damptime-1 }

```cpp
float DampTime { 1.f }
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:68

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR`](#composablecamerasystem_declare_camera_interpolator-1)  |  |

---

#### COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR { #composablecamerasystem_declare_camera_interpolator-1 }

```cpp
COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:64
