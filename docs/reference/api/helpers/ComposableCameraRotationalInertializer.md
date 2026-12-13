
# ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
struct ComposableCameraRotationalInertializer
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:180

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-1)  | Defaulted constructor. |
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-2)  | Defaulted constructor. |
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-3)  | Defaulted constructor. |
| [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer) & | [`operator=`](#operator-27)  | Defaulted assignment operator. |
| [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer) & | [`operator=`](#operator-28)  | Defaulted assignment operator. |
|  | [`ComposableCameraRotationalInertializer`](#composablecamerarotationalinertializer-4) `inline` |  |
| `FRotator` | [`Evaluate`](#evaluate-9) `inline` |  |
| `FRotator` | [`Evaluate`](#evaluate-10) `inline` |  |

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-1 }

```cpp
ComposableCameraRotationalInertializer() = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:183

Defaulted constructor.

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-2 }

```cpp
ComposableCameraRotationalInertializer(const ComposableCameraRotationalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:184

Defaulted constructor.

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-3 }

```cpp
ComposableCameraRotationalInertializer(ComposableCameraRotationalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:185

Defaulted constructor.

---

#### operator= { #operator-27 }

```cpp
ComposableCameraRotationalInertializer & operator=(const ComposableCameraRotationalInertializer &) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:186

Defaulted assignment operator.

---

#### operator= { #operator-28 }

```cpp
ComposableCameraRotationalInertializer & operator=(ComposableCameraRotationalInertializer &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:187

Defaulted assignment operator.

---

#### ComposableCameraRotationalInertializer { #composablecamerarotationalinertializer-4 }

`inline`

```cpp
inline ComposableCameraRotationalInertializer(const FComposableCameraPose & LastSourceCameraPose, const FComposableCameraPose & ThisSourceCameraPose, const FComposableCameraPose & ThisTargetCameraPose, float BlendTime, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:189

---

#### Evaluate { #evaluate-9 }

`inline`

```cpp
inline FRotator Evaluate(float BlendDuration, FRotator TargetRotation)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:231

---

#### Evaluate { #evaluate-10 }

`inline`

```cpp
inline FRotator Evaluate(float BlendDuration, FRotator TargetRotation, float BlendCurveValue, float BlendWeight)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:237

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

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:246

---

#### Poly { #poly }

```cpp
ComposableCameraPolynomial< 5, FVector > Poly
```

Type: [`ComposableCameraPolynomial`](ComposableCameraPolynomial.md#composablecamerapolynomial)< 5, FVector >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:247
