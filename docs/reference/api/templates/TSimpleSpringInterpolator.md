
# TSimpleSpringInterpolator { #tsimplespringinterpolator }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
template<typename ValueType>
class TSimpleSpringInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:72

> **Inherits:** [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype)

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`TSimpleSpringInterpolator`](#tsimplespringinterpolator-1) | `function` | Declared here |
| [`TSimpleSpringInterpolator`](#tsimplespringinterpolator-2) | `function` | Declared here |
| [`Run`](#run-2) | `function` | Declared here |
| [`OnReset`](#onreset-1) | `function` | Declared here |
| [`ConstValueType`](#constvaluetype-1) | `typedef` | Declared here |
| [`WrappedValueType`](#wrappedvaluetype-2) | `typedef` | Declared here |
| [`SimpleSpringInterpolator`](#simplespringinterpolator) | `variable` | Declared here |
| [`DampTime`](#damptime) | `variable` | Declared here |
| [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-1) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`~TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-2) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`Reset`](TCameraInterpolator.md#reset-6) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`Run`](TCameraInterpolator.md#run-5) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`ResetState`](TCameraInterpolator.md#resetstate-6) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`CurrentValue`](TCameraInterpolator.md#currentvalue-2) | `variable` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`TargetValue`](TCameraInterpolator.md#targetvalue-1) | `variable` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`OnReset`](TCameraInterpolator.md#onreset-5) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`ConstValueType`](TCameraInterpolator.md#constvaluetype-3) | `typedef` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`WrappedValueType`](TCameraInterpolator.md#wrappedvaluetype-4) | `typedef` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |

### Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-1) `inline` |  |
| `function` | [`~TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-2) `virtual` | Defaulted destructor. |
| `function` | [`Reset`](TCameraInterpolator.md#reset-6) `inline` |  |
| `function` | [`Run`](TCameraInterpolator.md#run-5) `virtual` |  |
| `function` | [`ResetState`](TCameraInterpolator.md#resetstate-6) `virtual` `inline` | Clear any persistent internal velocity / target-history state on discontinuous teleports. |
| `variable` | [`CurrentValue`](TCameraInterpolator.md#currentvalue-2)  |  |
| `variable` | [`TargetValue`](TCameraInterpolator.md#targetvalue-1)  |  |
| `function` | [`OnReset`](TCameraInterpolator.md#onreset-5) `virtual` |  |
| `typedef` | [`ConstValueType`](TCameraInterpolator.md#constvaluetype-3)  |  |
| `typedef` | [`WrappedValueType`](TCameraInterpolator.md#wrappedvaluetype-4)  |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TSimpleSpringInterpolator`](#tsimplespringinterpolator-1) `inline` |  |
|  | [`TSimpleSpringInterpolator`](#tsimplespringinterpolator-2) `inline` |  |
| `ValueType` | [`Run`](#run-2) `virtual` `inline` `override` |  |

---

#### TSimpleSpringInterpolator { #tsimplespringinterpolator-1 }

`inline`

```cpp
inline TSimpleSpringInterpolator(const UComposableCameraSimpleSpringInterpolator * Interpolator)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:75

---

#### TSimpleSpringInterpolator { #tsimplespringinterpolator-2 }

`inline`

```cpp
inline TSimpleSpringInterpolator(const float DampTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:81

---

#### Run { #run-2 }

`virtual` `inline` `override`

```cpp
virtual inline ValueType Run(const float DeltaTime) override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:90

##### Reimplements

- [`TCameraInterpolator< TValueTypeWrapper< ValueType > >::Run`](TCameraInterpolator.md#run-5)

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnReset`](#onreset-1) `virtual` `inline` `override` |  |

---

#### OnReset { #onreset-1 }

`virtual` `inline` `override`

```cpp
virtual inline void OnReset(ConstValueType OldCurrentValue, ConstValueType OldTargetValue, ConstValueType NewCurrentValue, ConstValueType NewTargetValue) override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:102

### Public Types

| Name | Description |
|------|-------------|
| [`ConstValueType`](#constvaluetype-1)  |  |
| [`WrappedValueType`](#wrappedvaluetype-2)  |  |

---

#### ConstValueType { #constvaluetype-1 }

```cpp
using ConstValueType = typename TCameraInterpolator< TValueTypeWrapper< ValueType > >::ConstValueType
```

Type: typename [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > >::ConstValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:87

---

#### WrappedValueType { #wrappedvaluetype-2 }

```cpp
using WrappedValueType = typename TCameraInterpolator< TValueTypeWrapper< ValueType > >::WrappedValueType
```

Type: typename [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > >::WrappedValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:88

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< const [`UComposableCameraSimpleSpringInterpolator`](../interpolators/UComposableCameraSimpleSpringInterpolator.md#ucomposablecamerasimplespringinterpolator) > | [`SimpleSpringInterpolator`](#simplespringinterpolator)  |  |
| `float` | [`DampTime`](#damptime)  |  |

---

#### SimpleSpringInterpolator { #simplespringinterpolator }

```cpp
TWeakObjectPtr< const UComposableCameraSimpleSpringInterpolator > SimpleSpringInterpolator
```

Type: TWeakObjectPtr< const [`UComposableCameraSimpleSpringInterpolator`](../interpolators/UComposableCameraSimpleSpringInterpolator.md#ucomposablecamerasimplespringinterpolator) >

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:106

---

#### DampTime { #damptime }

```cpp
float DampTime = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:107
