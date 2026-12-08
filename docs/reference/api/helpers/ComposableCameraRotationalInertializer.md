
# ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
struct ComposableCameraRotationalInertializer
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:179

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-1)  | Defaulted constructor. |
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-2)  | Defaulted constructor. |
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-3)  | Defaulted constructor. |
| [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer) & | [`operator=`](#operator-19)  | Defaulted assignment operator. |
| [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer) & | [`operator=`](#operator-20)  | Defaulted assignment operator. |
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-4) `inline` |  |
| `FRotator` | [`Evaluate`](#evaluate-8) `inline` |  |
| `FRotator` | [`Evaluate`](#evaluate-9) `inline` |  |

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-1 }

```cpp
ComposableCameraRotationalInertializer() = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:182

Defaulted constructor.

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-2 }

```cpp
ComposableCameraRotationalInertializer(const ComposableCameraRotationalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:183

Defaulted constructor.

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-3 }

```cpp
ComposableCameraRotationalInertializer(ComposableCameraRotationalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:184

Defaulted constructor.

---

#### operator= { #operator-19 }

```cpp
ComposableCameraRotationalInertializer & operator=(const ComposableCameraRotationalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:185

Defaulted assignment operator.

---

#### operator= { #operator-20 }

```cpp
ComposableCameraRotationalInertializer & operator=(ComposableCameraRotationalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:186

Defaulted assignment operator.

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-4 }

`inline`

```cpp
inline ComposableCameraRotationalInertializer(const FComposableCameraPose & LastSourceCameraPose, const FComposableCameraPose & ThisSourceCameraPose, const FComposableCameraPose & ThisTargetCameraPose, float BlendTime, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:188

---

#### Evaluate { #evaluate-8 }

`inline`

```cpp
inline FRotator Evaluate(float BlendDuration, FRotator TargetRotation)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:230

---

#### Evaluate { #evaluate-9 }

`inline`

```cpp
inline FRotator Evaluate(float BlendDuration, FRotator TargetRotation, float BlendCurveValue, float BlendWeight)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:236

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`_InitialDirection`](#_initialdirection)  |  |
| [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector > | [`Poly`](#poly)  |  |

---

#### _InitialDirection { #_initialdirection }

```cpp
FVector _InitialDirection
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:245

---

#### Poly { #poly }

```cpp
ComposableCameraPolynomial< 5, FVector > Poly
```

Type: [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:246
