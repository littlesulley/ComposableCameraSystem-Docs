
# ComposableCameraPolynomial { #composablecamerapolynomial }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
template<size_t Order, typename ElementType>
class ComposableCameraPolynomial
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:15

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`ComposableCameraPolynomial`](#composablecamerapolynomial-1) `inline` |  |
| `ElementType` | [`Evaluate`](#evaluate-1) `inline` |  |

---

#### ComposableCameraPolynomial { #composablecamerapolynomial-1 }

`inline`

```cpp
template<class... CoefficientTypes> inline ComposableCameraPolynomial(CoefficientTypes &&... coefficients)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:19

---

#### Evaluate { #evaluate-1 }

`inline`

```cpp
inline ElementType Evaluate(float TimeStamp)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:24

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TStaticArray< ElementType, Order+1 >` | [`Coefficients`](#coefficients)  |  |

---

#### Coefficients { #coefficients }

```cpp
TStaticArray< ElementType, Order+1 > Coefficients
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:35
