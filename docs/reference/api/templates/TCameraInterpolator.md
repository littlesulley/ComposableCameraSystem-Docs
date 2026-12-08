
# TCameraInterpolator { #tcamerainterpolator }

```cpp
template<typename WrapperType>
class TCameraInterpolator
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:103

## TCameraInterpolator< TValueTypeWrapper< ValueType > > { #tcamerainterpolatortvaluetypewrappervaluetype }

```cpp
#include <ComposableCameraInterpolatorBase.h>
```

```cpp
template<typename ValueType>
class TCameraInterpolator< TValueTypeWrapper< ValueType > >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:106

> **Subclassed by:** [`TIIRInterpolator< ValueType >`](TIIRInterpolator.md#tiirinterpolator), [`TSimpleSpringInterpolator< ValueType >`](TSimpleSpringInterpolator.md#tsimplespringinterpolator), [`TSpringDamperInterpolator< ValueType >`](TSpringDamperInterpolator.md#tspringdamperinterpolator)

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TCameraInterpolator`](#tcamerainterpolator-1) `inline` |  |
|  | [`~TCameraInterpolator`](#tcamerainterpolator-2) `virtual` | Defaulted destructor. |
| `void` | [`Reset`](#reset-5) `inline` |  |
| `ValueType` | [`Run`](#run-3) `virtual` |  |
| `void` | [`ResetState`](#resetstate-3) `virtual` `inline` | Clear any persistent internal velocity / target-history state on discontinuous teleports. |

---

#### TCameraInterpolator { #tcamerainterpolator-1 }

`inline`

```cpp
inline TCameraInterpolator()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:112

---

#### ~TCameraInterpolator { #tcamerainterpolator-2 }

`virtual`

```cpp
virtual ~TCameraInterpolator() = default
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:117

Defaulted destructor.

---

#### Reset { #reset-5 }

`inline`

```cpp
inline void Reset(ConstValueType NewCurrentValue, ConstValueType NewTargetValue)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:119

---

#### Run { #run-3 }

`virtual`

```cpp
virtual ValueType Run(const float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:128

##### Reimplemented by

- [`TIIRInterpolator::Run`](TIIRInterpolator.md#run)
- [`TSimpleSpringInterpolator::Run`](TSimpleSpringInterpolator.md#run-1)
- [`TSpringDamperInterpolator::Run`](TSpringDamperInterpolator.md#run-2)

---

#### ResetState { #resetstate-3 }

`virtual` `inline`

```cpp
virtual inline void ResetState()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:131

Clear any persistent internal velocity / target-history state on discontinuous teleports.

##### Reimplemented by

- [`TIIRInterpolator::ResetState`](TIIRInterpolator.md#resetstate)
- [`TSpringDamperInterpolator::ResetState`](TSpringDamperInterpolator.md#resetstate-1)

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`WrappedValueType`](#wrappedvaluetype-3) | [`CurrentValue`](#currentvalue-1)  |  |
| [`WrappedValueType`](#wrappedvaluetype-3) | [`TargetValue`](#targetvalue-1)  |  |

---

#### CurrentValue { #currentvalue-1 }

```cpp
WrappedValueType CurrentValue
```

Type: [`WrappedValueType`](#wrappedvaluetype-3)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:137

---

#### TargetValue { #targetvalue-1 }

```cpp
WrappedValueType TargetValue
```

Type: [`WrappedValueType`](#wrappedvaluetype-3)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:138

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnReset`](#onreset-3) `virtual` |  |

---

#### OnReset { #onreset-3 }

`virtual`

```cpp
virtual void OnReset(ConstValueType OldCurrentValue, ConstValueType OldTargetValue, ConstValueType NewCurrentValue, ConstValueType NewTargetValue)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:134

### Public Types

| Name | Description |
|------|-------------|
| [`ConstValueType`](#constvaluetype-3)  |  |
| [`WrappedValueType`](#wrappedvaluetype-3)  |  |

---

#### ConstValueType { #constvaluetype-3 }

```cpp
using ConstValueType = const ValueType
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:109

---

#### WrappedValueType { #wrappedvaluetype-3 }

```cpp
using WrappedValueType = TValueTypeWrapper< ValueType >
```

Type: [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType >

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:110
