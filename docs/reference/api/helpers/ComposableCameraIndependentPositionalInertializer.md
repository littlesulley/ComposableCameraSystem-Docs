
# ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
struct ComposableCameraIndependentPositionalInertializer
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:116

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-1)  | Defaulted constructor. |
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-2)  | Defaulted constructor. |
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-3)  | Defaulted constructor. |
| [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer) & | [`operator=`](#operator-21)  | Defaulted assignment operator. |
| [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer) & | [`operator=`](#operator-22)  | Defaulted assignment operator. |
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-4) `inline` |  |
| `FVector` | [`Evaluate`](#evaluate-13) `inline` |  |
| `FVector` | [`Evaluate`](#evaluate-14) `inline` |  |

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-1 }

```cpp
ComposableCameraIndependentPositionalInertializer() = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:119

Defaulted constructor.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-2 }

```cpp
ComposableCameraIndependentPositionalInertializer(const ComposableCameraIndependentPositionalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:120

Defaulted constructor.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-3 }

```cpp
ComposableCameraIndependentPositionalInertializer(ComposableCameraIndependentPositionalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:121

Defaulted constructor.

---

#### operator= { #operator-21 }

```cpp
ComposableCameraIndependentPositionalInertializer & operator=(const ComposableCameraIndependentPositionalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:122

Defaulted assignment operator.

---

#### operator= { #operator-22 }

```cpp
ComposableCameraIndependentPositionalInertializer & operator=(ComposableCameraIndependentPositionalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:123

Defaulted assignment operator.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-4 }

`inline`

```cpp
inline ComposableCameraIndependentPositionalInertializer(const FComposableCameraPose & LastSourceCameraPose, const FComposableCameraPose & ThisSourceCameraPose, const FComposableCameraPose & ThisTargetCameraPose, float BlendTime, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:125

---

#### Evaluate { #evaluate-13 }

`inline`

```cpp
inline FVector Evaluate(float BlendDuration, FVector TargetLocation)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:161

---

#### Evaluate { #evaluate-14 }

`inline`

```cpp
inline FVector Evaluate(float BlendDuration, FVector TargetLocation, float BlendCurveValue, float BlendWeight)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:167

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`_InitialDirection`](#_initialdirection-1)  |  |
| [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector > | [`Poly`](#poly-1)  |  |

---

#### _InitialDirection { #_initialdirection-1 }

```cpp
FVector _InitialDirection
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:175

---

#### Poly { #poly-1 }

```cpp
ComposableCameraPolynomial< 5, FVector > Poly
```

Type: [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:176
