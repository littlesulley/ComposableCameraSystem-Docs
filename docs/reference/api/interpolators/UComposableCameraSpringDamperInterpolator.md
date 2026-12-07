
# UComposableCameraSpringDamperInterpolator { #ucomposablecameraspringdamperinterpolator }

```cpp
#include <ComposableCameraSpringDamperInterpolator.h>
```

```cpp
class UComposableCameraSpringDamperInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:47

> **Inherits:** [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase)

Spring damper interpolator.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`Frequency`](#frequency-1) | `variable` | Declared here |
| [`DampRatio`](#dampratio-1) | `variable` | Declared here |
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
| `float` | [`Frequency`](#frequency-1)  | Controls the frequency of oscillation and the speed of decay. |
| `float` | [`DampRatio`](#dampratio-1)  | Controls whether the spring is undamped (=0), underdamped (<1), critically damped (=1), or overdamped (>1). |

---

#### Frequency { #frequency-1 }

```cpp
float Frequency { 3.1415926 }
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:57

Controls the frequency of oscillation and the speed of decay.

---

#### DampRatio { #dampratio-1 }

```cpp
float DampRatio { 1.0 }
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:61

Controls whether the spring is undamped (=0), underdamped (<1), critically damped (=1), or overdamped (>1).
