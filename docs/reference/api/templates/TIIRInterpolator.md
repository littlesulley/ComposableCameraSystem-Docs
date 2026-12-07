
# TIIRInterpolator { #tiirinterpolator }

```cpp
#include <ComposableCameraIIRInterpolator.h>
```

```cpp
template<typename ValueType>
class TIIRInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:59

> **Inherits:** [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype)

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`TIIRInterpolator`](#tiirinterpolator-1) | `function` | Declared here |
| [`TIIRInterpolator`](#tiirinterpolator-2) | `function` | Declared here |
| [`Run`](#run) | `function` | Declared here |
| [`OnReset`](#onreset) | `function` | Declared here |
| [`RunSubstep`](#runsubstep) | `function` | Declared here |
| [`ConstValueType`](#constvaluetype) | `typedef` | Declared here |
| [`WrappedValueType`](#wrappedvaluetype) | `typedef` | Declared here |
| [`IIRInterpolator`](#iirinterpolator) | `variable` | Declared here |
| [`Speed`](#speed) | `variable` | Declared here |
| [`bUseFixedStep`](#busefixedstep) | `variable` | Declared here |
| [`LastTargetValue`](#lasttargetvalue) | `variable` | Declared here |
| [`MaxSubstepTime`](#maxsubsteptime) | `variable` | Declared here |
| [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-1) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`~TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-2) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`Reset`](TCameraInterpolator.md#reset-5) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`Run`](TCameraInterpolator.md#run-3) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`CurrentValue`](TCameraInterpolator.md#currentvalue-1) | `variable` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`TargetValue`](TCameraInterpolator.md#targetvalue-1) | `variable` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`OnReset`](TCameraInterpolator.md#onreset-3) | `function` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`ConstValueType`](TCameraInterpolator.md#constvaluetype-3) | `typedef` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |
| [`WrappedValueType`](TCameraInterpolator.md#wrappedvaluetype-3) | `typedef` | Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype) |

### Inherited from [`TCameraInterpolator< TValueTypeWrapper< ValueType > >`](TCameraInterpolator.md#tcamerainterpolatortvaluetypewrappervaluetype)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-1) `inline` |  |
| `function` | [`~TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator-2) `virtual` | Defaulted destructor. |
| `function` | [`Reset`](TCameraInterpolator.md#reset-5) `inline` |  |
| `function` | [`Run`](TCameraInterpolator.md#run-3) `virtual` |  |
| `variable` | [`CurrentValue`](TCameraInterpolator.md#currentvalue-1)  |  |
| `variable` | [`TargetValue`](TCameraInterpolator.md#targetvalue-1)  |  |
| `function` | [`OnReset`](TCameraInterpolator.md#onreset-3) `virtual` |  |
| `typedef` | [`ConstValueType`](TCameraInterpolator.md#constvaluetype-3)  |  |
| `typedef` | [`WrappedValueType`](TCameraInterpolator.md#wrappedvaluetype-3)  |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TIIRInterpolator`](#tiirinterpolator-1) `inline` |  |
|  | [`TIIRInterpolator`](#tiirinterpolator-2) `inline` |  |
| `ValueType` | [`Run`](#run) `virtual` `inline` `override` |  |

---

#### TIIRInterpolator { #tiirinterpolator-1 }

`inline`

```cpp
inline TIIRInterpolator(const UComposableCameraIIRInterpolator * Interpolator)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:62

---

#### TIIRInterpolator { #tiirinterpolator-2 }

`inline`

```cpp
inline TIIRInterpolator(const float InSpeed, const bool InUseFixedStep)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:69

---

#### Run { #run }

`virtual` `inline` `override`

```cpp
virtual inline ValueType Run(const float DeltaTime) override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:79

##### Reimplements

- [`TCameraInterpolator< TValueTypeWrapper< ValueType > >::Run`](TCameraInterpolator.md#run-3)

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnReset`](#onreset) `virtual` `inline` `override` |  |
| `ValueType` | [`RunSubstep`](#runsubstep) `inline` |  |

---

#### OnReset { #onreset }

`virtual` `inline` `override`

```cpp
virtual inline void OnReset(ConstValueType OldCurrentValue, ConstValueType OldTargetValue, ConstValueType NewCurrentValue, ConstValueType NewTargetValue) override
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:117

---

#### RunSubstep { #runsubstep }

`inline`

```cpp
inline ValueType RunSubstep(ValueType SubstepTargetValue, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:122

### Public Types

| Name | Description |
|------|-------------|
| [`ConstValueType`](#constvaluetype)  |  |
| [`WrappedValueType`](#wrappedvaluetype)  |  |

---

#### ConstValueType { #constvaluetype }

```cpp
using ConstValueType = typename TCameraInterpolator< TValueTypeWrapper< ValueType > >::ConstValueType
```

Type: typename [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > >::ConstValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:76

---

#### WrappedValueType { #wrappedvaluetype }

```cpp
using WrappedValueType = typename TCameraInterpolator< TValueTypeWrapper< ValueType > >::WrappedValueType
```

Type: typename [`TCameraInterpolator`](TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > >::WrappedValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:77

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| const [`UComposableCameraIIRInterpolator`](../interpolators/UComposableCameraIIRInterpolator.md#ucomposablecameraiirinterpolator) * | [`IIRInterpolator`](#iirinterpolator)  |  |
| `float` | [`Speed`](#speed)  |  |
| `bool` | [`bUseFixedStep`](#busefixedstep)  |  |
| [`WrappedValueType`](#wrappedvaluetype) | [`LastTargetValue`](#lasttargetvalue)  |  |

---

#### IIRInterpolator { #iirinterpolator }

```cpp
const UComposableCameraIIRInterpolator * IIRInterpolator
```

Type: const [`UComposableCameraIIRInterpolator`](../interpolators/UComposableCameraIIRInterpolator.md#ucomposablecameraiirinterpolator) *

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:130

---

#### Speed { #speed }

```cpp
float Speed = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:131

---

#### bUseFixedStep { #busefixedstep }

```cpp
bool bUseFixedStep = false
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:132

---

#### LastTargetValue { #lasttargetvalue }

```cpp
WrappedValueType LastTargetValue {}
```

Type: [`WrappedValueType`](#wrappedvaluetype)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:134

### Private Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`MaxSubstepTime`](#maxsubsteptime) `static` `constexpr` |  |

---

#### MaxSubstepTime { #maxsubsteptime }

`static` `constexpr`

```cpp
float MaxSubstepTime = 1.f / 120.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:128
