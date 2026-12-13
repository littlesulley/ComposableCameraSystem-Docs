
# ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
struct ComposableCameraIndependentPositionalInertializer
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:117

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-1)  | Defaulted constructor. |
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-2)  | Defaulted constructor. |
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-3)  | Defaulted constructor. |
| [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer) & | [`operator=`](#operator-29)  | Defaulted assignment operator. |
| [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer) & | [`operator=`](#operator-30)  | Defaulted assignment operator. |
|  | [`ComposableCameraIndependentPositionalInertializer`](#composablecameraindependentpositionalinertializer-4) `inline` |  |
| `FVector` | [`Evaluate`](#evaluate-15) `inline` |  |
| `FVector` | [`Evaluate`](#evaluate-16) `inline` |  |

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-1 }

```cpp
ComposableCameraIndependentPositionalInertializer() = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:120

Defaulted constructor.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-2 }

```cpp
ComposableCameraIndependentPositionalInertializer(const ComposableCameraIndependentPositionalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:121

Defaulted constructor.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-3 }

```cpp
ComposableCameraIndependentPositionalInertializer(ComposableCameraIndependentPositionalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:122

Defaulted constructor.

---

#### operator= { #operator-29 }

```cpp
ComposableCameraIndependentPositionalInertializer & operator=(const ComposableCameraIndependentPositionalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:123

Defaulted assignment operator.

---

#### operator= { #operator-30 }

```cpp
ComposableCameraIndependentPositionalInertializer & operator=(ComposableCameraIndependentPositionalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:124

Defaulted assignment operator.

---

#### ComposableCameraIndependentPositionalInertializer { #composablecameraindependentpositionalinertializer-4 }

`inline`

```cpp
inline ComposableCameraIndependentPositionalInertializer(const FComposableCameraPose & LastSourceCameraPose, const FComposableCameraPose & ThisSourceCameraPose, const FComposableCameraPose & ThisTargetCameraPose, float BlendTime, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:126

---

#### Evaluate { #evaluate-15 }

`inline`

```cpp
inline FVector Evaluate(float BlendDuration, FVector TargetLocation)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:162

---

#### Evaluate { #evaluate-16 }

`inline`

```cpp
inline FVector Evaluate(float BlendDuration, FVector TargetLocation, float BlendCurveValue, float BlendWeight)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:168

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

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:176

---

#### Poly { #poly-1 }

```cpp
ComposableCameraPolynomial< 5, FVector > Poly
```

Type: [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:177
