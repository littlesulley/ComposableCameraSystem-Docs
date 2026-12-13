
# TSpringDamperInterpolator { #tspringdamperinterpolator }

```cpp
#include <ComposableCameraSpringDamperInterpolator.h>
```

```cpp
template<typename ValueType>
class TSpringDamperInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:65

> **Inherits:** [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype)

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`TSpringDamperInterpolator`](#tspringdamperinterpolator-1) | `function` | Declared here |
| [`Run`](#run-3) | `function` | Declared here |
| [`ResetVelocity`](#resetvelocity) | `function` | Declared here |
| [`ResetState`](#resetstate-2) | `function` | Declared here |
| [`OnReset`](#onreset-2) | `function` | Declared here |
| [`ConstValueType`](#constvaluetype-2) | `typedef` | Declared here |
| [`WrappedValueType`](#wrappedvaluetype-3) | `typedef` | Declared here |
| [`IntermediateValueType`](#intermediatevaluetype-1) | `typedef` | Declared here |
| [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype-1) | `typedef` | Declared here |
| [`SpringDamperInterpolator`](#springdamperinterpolator) | `variable` | Declared here |
| [`Frequency`](#frequency) | `variable` | Declared here |
| [`DampRatio`](#dampratio) | `variable` | Declared here |
| [`Velocity`](#velocity-1) | `variable` | Declared here |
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
|  | [`TSpringDamperInterpolator`](#tspringdamperinterpolator-1) `inline` |  |
| `ValueType` | [`Run`](#run-3) `virtual` `inline` `override` |  |
| `void` | [`ResetVelocity`](#resetvelocity) `inline` |  |
| `void` | [`ResetState`](#resetstate-2) `virtual` `inline` `override` | Clear any persistent internal velocity / target-history state on discontinuous teleports. |

---

#### TSpringDamperInterpolator { #tspringdamperinterpolator-1 }

`inline`

```cpp
inline TSpringDamperInterpolator(const UComposableCameraSpringDamperInterpolator * Interpolator)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:69

---

#### Run { #run-3 }

`virtual` `inline` `override`

```cpp
virtual inline ValueType Run(const float DeltaTime) override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:81

##### Reimplements

- [`TCameraInterpolator< TValueTypeWrapper< ValueType > >::Run`](TCameraInterpolator.md#run-5)

---

#### ResetVelocity { #resetvelocity }

`inline`

```cpp
inline void ResetVelocity()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:157

---

#### ResetState { #resetstate-2 }

`virtual` `inline` `override`

```cpp
virtual inline void ResetState() override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:162

Clear any persistent internal velocity / target-history state on discontinuous teleports.

##### Reimplements

- [`TCameraInterpolator< TValueTypeWrapper< ValueType > >::ResetState`](TCameraInterpolator.md#resetstate-6)

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnReset`](#onreset-2) `virtual` `inline` `override` |  |

---

#### OnReset { #onreset-2 }

`virtual` `inline` `override`

```cpp
virtual inline void OnReset(ConstValueType OldCurrentValue, ConstValueType OldTargetValue, ConstValueType NewCurrentValue, ConstValueType NewTargetValue) override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:168

### Public Types

| Name | Description |
|------|-------------|
| [`ConstValueType`](#constvaluetype-2)  |  |
| [`WrappedValueType`](#wrappedvaluetype-3)  |  |
| [`IntermediateValueType`](#intermediatevaluetype-1)  |  |
| [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype-1)  |  |

---

#### ConstValueType { #constvaluetype-2 }

```cpp
using ConstValueType = typename TCameraInterpolator< TValueTypeWrapper< ValueType > >::ConstValueType
```

Type: typename [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > >::ConstValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:76

---

#### WrappedValueType { #wrappedvaluetype-3 }

```cpp
using WrappedValueType = typename TCameraInterpolator< TValueTypeWrapper< ValueType > >::WrappedValueType
```

Type: typename [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > >::WrappedValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:77

---

#### IntermediateValueType { #intermediatevaluetype-1 }

```cpp
using IntermediateValueType = typename TSpringDamperInterpolatorTraits< ValueType >::IntermediateValueType
```

Type: typename [`TSpringDamperInterpolatorTraits`](TSpringDamperInterpolatorTraits.md#tspringdamperinterpolatortraits)< ValueType >::IntermediateValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:78

---

#### WrappedIntermediateValueType { #wrappedintermediatevaluetype-1 }

```cpp
using WrappedIntermediateValueType = TValueTypeWrapper< IntermediateValueType >
```

Type: [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< [`IntermediateValueType`](#intermediatevaluetype-1) >

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:79

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< const [`UComposableCameraSpringDamperInterpolator`](../interpolators/UComposableCameraSpringDamperInterpolator.md#ucomposablecameraspringdamperinterpolator) > | [`SpringDamperInterpolator`](#springdamperinterpolator)  |  |
| `float` | [`Frequency`](#frequency)  |  |
| `float` | [`DampRatio`](#dampratio)  |  |
| [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype-1) | [`Velocity`](#velocity-1)  |  |

---

#### SpringDamperInterpolator { #springdamperinterpolator }

```cpp
TWeakObjectPtr< const UComposableCameraSpringDamperInterpolator > SpringDamperInterpolator
```

Type: TWeakObjectPtr< const [`UComposableCameraSpringDamperInterpolator`](../interpolators/UComposableCameraSpringDamperInterpolator.md#ucomposablecameraspringdamperinterpolator) >

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:172

---

#### Frequency { #frequency }

```cpp
float Frequency
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:173

---

#### DampRatio { #dampratio }

```cpp
float DampRatio
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:174

---

#### Velocity { #velocity-1 }

```cpp
WrappedIntermediateValueType Velocity {}
```

Type: [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype-1)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:176
