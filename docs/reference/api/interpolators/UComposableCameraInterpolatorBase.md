
# UComposableCameraInterpolatorBase { #ucomposablecamerainterpolatorbase }

```cpp
#include <ComposableCameraInterpolatorBase.h>
```

```cpp
class UComposableCameraInterpolatorBase
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:142

> **Inherits:** `UObject`
> **Subclassed by:** [`UComposableCameraIIRInterpolator`](UComposableCameraIIRInterpolator.md#ucomposablecameraiirinterpolator), [`UComposableCameraSimpleSpringInterpolator`](UComposableCameraSimpleSpringInterpolator.md#ucomposablecamerasimplespringinterpolator), [`UComposableCameraSpringDamperInterpolator`](UComposableCameraSpringDamperInterpolator.md#ucomposablecameraspringdamperinterpolator)

Base interpolator.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > > | [`BuildDoubleInterpolator`](#builddoubleinterpolator) `virtual` `const` `inline` |  |
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< FVector3d > > > | [`BuildVector3dInterpolator`](#buildvector3dinterpolator) `virtual` `const` `inline` |  |
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< FRotator > > > | [`BuildRotatorInterpolator`](#buildrotatorinterpolator) `virtual` `const` `inline` |  |

---

#### BuildDoubleInterpolator { #builddoubleinterpolator }

`virtual` `const` `inline`

```cpp
virtual inline TUniquePtr< TCameraInterpolator< TValueTypeWrapper< double > > > BuildDoubleInterpolator() const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:148

---

#### BuildVector3dInterpolator { #buildvector3dinterpolator }

`virtual` `const` `inline`

```cpp
virtual inline TUniquePtr< TCameraInterpolator< TValueTypeWrapper< FVector3d > > > BuildVector3dInterpolator() const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:149

---

#### BuildRotatorInterpolator { #buildrotatorinterpolator }

`virtual` `const` `inline`

```cpp
virtual inline TUniquePtr< TCameraInterpolator< TValueTypeWrapper< FRotator > > > BuildRotatorInterpolator() const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:150
