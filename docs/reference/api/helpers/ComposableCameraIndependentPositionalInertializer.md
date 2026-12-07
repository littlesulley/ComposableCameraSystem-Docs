
# ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
struct ComposableCameraIndependentPositionalInertializer
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:104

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

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:107

Defaulted constructor.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-2 }

```cpp
ComposableCameraIndependentPositionalInertializer(const ComposableCameraIndependentPositionalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:108

Defaulted constructor.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-3 }

```cpp
ComposableCameraIndependentPositionalInertializer(ComposableCameraIndependentPositionalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:109

Defaulted constructor.

---

#### operator= { #operator-21 }

```cpp
ComposableCameraIndependentPositionalInertializer & operator=(const ComposableCameraIndependentPositionalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:110

Defaulted assignment operator.

---

#### operator= { #operator-22 }

```cpp
ComposableCameraIndependentPositionalInertializer & operator=(ComposableCameraIndependentPositionalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:111

Defaulted assignment operator.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-4 }

`inline`

```cpp
inline ComposableCameraIndependentPositionalInertializer(const FComposableCameraPose & LastSourceCameraPose, const FComposableCameraPose & ThisSourceCameraPose, const FComposableCameraPose & ThisTargetCameraPose, float BlendTime, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:113

---

#### Evaluate { #evaluate-13 }

`inline`

```cpp
inline FVector Evaluate(float BlendDuration, FVector TargetLocation)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:138

---

#### Evaluate { #evaluate-14 }

`inline`

```cpp
inline FVector Evaluate(float BlendDuration, FVector TargetLocation, float BlendCurveValue, float BlendWeight)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:144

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

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:152

---

#### Poly { #poly-1 }

```cpp
ComposableCameraPolynomial< 5, FVector > Poly
```

Type: [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:153
