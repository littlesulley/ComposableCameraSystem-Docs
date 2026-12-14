
# TCameraInterpolatorState { #tcamerainterpolatorstate }

```cpp
#include <ComposableCameraInterpolatorState.h>
```

```cpp
template<typename ValueType>
class TCameraInterpolatorState
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:87

Zero-heap, non-virtual, Arena-embeddable interpolator state replacing per-activation DuplicateObject(UComposableCameraInterpolatorBase) + MakeUnique<TCameraInterpolator>.

Separates genuine world-space target tracking ([`Run`](#run-1)) from per-frame residual error damping ([`DampDelta`](#dampdelta)) so fixed-step IIR substeps never synthesize a fake backward target velocity when damping a shrinking error toward a stationary target.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TCameraInterpolatorState`](#tcamerainterpolatorstate-1)  | Defaulted constructor. |
|  | [`TCameraInterpolatorState`](#tcamerainterpolatorstate-2) `inline` `explicit` |  |
| `void` | [`ConfigureFromAsset`](#configurefromasset) `inline` |  |
| `void` | [`SetParams`](#setparams) `inline` |  |
| const [`FComposableCameraInterpolatorParams`](../structs/FComposableCameraInterpolatorParams.md#fcomposablecamerainterpolatorparams) & | [`GetParams`](#getparams) `const` `inline` |  |
| [`FComposableCameraInterpolatorParams`](../structs/FComposableCameraInterpolatorParams.md#fcomposablecamerainterpolatorparams) & | [`GetMutableParams`](#getmutableparams) `inline` |  |
| `bool` | [`IsActive`](#isactive) `const` `inline` |  |
| `void` | [`ResetState`](#resetstate-1) `inline` |  |
| `void` | [`CopyHistoryFrom`](#copyhistoryfrom) `inline` | Keep this camera's tuning. Only matching integrators can interpret the same history. |
| `void` | [`ShiftLastTarget`](#shiftlasttarget) `inline` | Shift tracked target reference by Offset when wrapping periodic domains (e.g. Spline loop [0, 1)) without losing velocity continuity. |
| `ValueType` | [`Run`](#run-1) `inline` | Step from CurrentValue toward a genuine world/reference-space TargetValue. Fixed-step IIR estimates target velocity from (TargetValue - LastTargetValue) / DeltaTime. |
| `ValueType` | [`DampDelta`](#dampdelta) `inline` | Step from zero toward RemainingDelta (returning the damped step to add to a stored state, or use `Current + DampDelta(Target - Current, dt)`). Fixed-step IIR substeps against a stationary target `RemainingDelta` without synthesizing backward equilibrium velocity from frame-to-frame error shrinkage. |

---

#### TCameraInterpolatorState { #tcamerainterpolatorstate-1 }

```cpp
TCameraInterpolatorState() = default
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:94

Defaulted constructor.

---

#### TCameraInterpolatorState { #tcamerainterpolatorstate-2 }

`inline` `explicit`

```cpp
inline explicit TCameraInterpolatorState(const UComposableCameraInterpolatorBase * Asset)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:96

---

#### ConfigureFromAsset { #configurefromasset }

`inline`

```cpp
inline void ConfigureFromAsset(const UComposableCameraInterpolatorBase * Asset)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:101

---

#### SetParams { #setparams }

`inline`

```cpp
inline void SetParams(const FComposableCameraInterpolatorParams & InParams)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:111

---

#### GetParams { #getparams }

`const` `inline`

```cpp
inline const FComposableCameraInterpolatorParams & GetParams() const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:120

---

#### GetMutableParams { #getmutableparams }

`inline`

```cpp
inline FComposableCameraInterpolatorParams & GetMutableParams()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:121

---

#### IsActive { #isactive }

`const` `inline`

```cpp
inline bool IsActive() const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:122

---

#### ResetState { #resetstate-1 }

`inline`

```cpp
inline void ResetState()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:124

---

#### CopyHistoryFrom { #copyhistoryfrom }

`inline`

```cpp
inline void CopyHistoryFrom(const TCameraInterpolatorState & Source)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:132

Keep this camera's tuning. Only matching integrators can interpret the same history.

---

#### ShiftLastTarget { #shiftlasttarget }

`inline`

```cpp
inline void ShiftLastTarget(const ValueType & Offset)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:143

Shift tracked target reference by Offset when wrapping periodic domains (e.g. Spline loop [0, 1)) without losing velocity continuity.

---

#### Run { #run-1 }

`inline`

```cpp
inline ValueType Run(const ValueType & CurrentValue, const ValueType & TargetValue, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:155

Step from CurrentValue toward a genuine world/reference-space TargetValue. Fixed-step IIR estimates target velocity from (TargetValue - LastTargetValue) / DeltaTime.

---

#### DampDelta { #dampdelta }

`inline`

```cpp
inline ValueType DampDelta(const ValueType & RemainingDelta, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:189

Step from zero toward RemainingDelta (returning the damped step to add to a stored state, or use `Current + DampDelta(Target - Current, dt)`). Fixed-step IIR substeps against a stationary target `RemainingDelta` without synthesizing backward equilibrium velocity from frame-to-frame error shrinkage.

### Public Types

| Name | Description |
|------|-------------|
| [`WrappedValueType`](#wrappedvaluetype-1)  |  |
| [`IntermediateValueType`](#intermediatevaluetype)  |  |
| [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype)  |  |

---

#### WrappedValueType { #wrappedvaluetype-1 }

```cpp
using WrappedValueType = TValueTypeWrapper< ValueType >
```

Type: [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType >

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:90

---

#### IntermediateValueType { #intermediatevaluetype }

```cpp
using IntermediateValueType = typename TSpringDamperInterpolatorTraits< ValueType >::IntermediateValueType
```

Type: typename [`TSpringDamperInterpolatorTraits`](TSpringDamperInterpolatorTraits.md#tspringdamperinterpolatortraits)< ValueType >::IntermediateValueType

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:91

---

#### WrappedIntermediateValueType { #wrappedintermediatevaluetype }

```cpp
using WrappedIntermediateValueType = TValueTypeWrapper< IntermediateValueType >
```

Type: [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< [`IntermediateValueType`](#intermediatevaluetype) >

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:92

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraInterpolatorParams`](../structs/FComposableCameraInterpolatorParams.md#fcomposablecamerainterpolatorparams) | [`Params`](#params)  |  |
| [`WrappedValueType`](#wrappedvaluetype-1) | [`LastTargetValue`](#lasttargetvalue-1)  |  |
| [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype) | [`Velocity`](#velocity)  |  |
| `bool` | [`bHasLastTarget`](#bhaslasttarget-1)  |  |

---

#### Params { #params }

```cpp
FComposableCameraInterpolatorParams Params
```

Type: [`FComposableCameraInterpolatorParams`](../structs/FComposableCameraInterpolatorParams.md#fcomposablecamerainterpolatorparams)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:361

---

#### LastTargetValue { #lasttargetvalue-1 }

```cpp
WrappedValueType LastTargetValue {}
```

Type: [`WrappedValueType`](#wrappedvaluetype-1)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:362

---

#### Velocity { #velocity }

```cpp
WrappedIntermediateValueType Velocity {}
```

Type: [`WrappedIntermediateValueType`](#wrappedintermediatevaluetype)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:363

---

#### bHasLastTarget { #bhaslasttarget-1 }

```cpp
bool bHasLastTarget = false
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:364

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `ValueType` | [`StepIIR`](#stepiir) `inline` |  |
| `ValueType` | [`StepSpringDamper`](#stepspringdamper) `inline` |  |

---

#### StepIIR { #stepiir }

`inline`

```cpp
inline ValueType StepIIR(const ValueType & InCurrent, const ValueType & InTarget, float DeltaTime, bool bTrackTargetVelocity)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:222

---

#### StepSpringDamper { #stepspringdamper }

`inline`

```cpp
inline ValueType StepSpringDamper(const ValueType & InCurrent, const ValueType & InTarget, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:290

### Private Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`MaxSubstepTime`](#maxsubsteptime-1) `static` `constexpr` |  |
| `int32` | [`MaxSubsteps`](#maxsubsteps-1) `static` `constexpr` |  |

---

#### MaxSubstepTime { #maxsubsteptime-1 }

`static` `constexpr`

```cpp
float MaxSubstepTime = 1.f / 120.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:219

---

#### MaxSubsteps { #maxsubsteps-1 }

`static` `constexpr`

```cpp
int32 MaxSubsteps = 16
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:220
