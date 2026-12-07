
# UComposableCameraIIRInterpolator { #ucomposablecameraiirinterpolator }

```cpp
#include <ComposableCameraIIRInterpolator.h>
```

```cpp
class UComposableCameraIIRInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:43

> **Inherits:** [`UComposableCameraInterpolatorBase`](UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase)

IIR interpolator.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`Speed`](#speed-1) | `variable` | Declared here |
| [`bUseFixedStep`](#busefixedstep-1) | `variable` | Declared here |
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
| `float` | [`Speed`](#speed-1)  |  |
| `bool` | [`bUseFixedStep`](#busefixedstep-1)  |  |

---

#### Speed { #speed-1 }

```cpp
float Speed = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:52

---

#### bUseFixedStep { #busefixedstep-1 }

```cpp
bool bUseFixedStep = true
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:55
