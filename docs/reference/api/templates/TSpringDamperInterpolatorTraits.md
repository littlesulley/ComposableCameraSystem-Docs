
# TSpringDamperInterpolatorTraits { #tspringdamperinterpolatortraits }

```cpp
#include <ComposableCameraSpringDamperInterpolator.h>
```

```cpp
template<typename ValueType>
struct TSpringDamperInterpolatorTraits
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:10

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > & | [`ConvertTo`](#convertto) `static` `inline` |  |
| [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< ValueType > & | [`ConvertFrom`](#convertfrom) `static` `inline` |  |

---

#### ConvertTo { #convertto }

`static` `inline`

```cpp
static inline TValueTypeWrapper< ValueType > & ConvertTo(TValueTypeWrapper< ValueType > & WrappedValue)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:14

---

#### ConvertFrom { #convertfrom }

`static` `inline`

```cpp
static inline TValueTypeWrapper< ValueType > & ConvertFrom(TValueTypeWrapper< ValueType > & WrappedValue)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:19

### Public Types

| Name | Description |
|------|-------------|
| [`IntermediateValueType`](#intermediatevaluetype-1)  |  |

---

#### IntermediateValueType { #intermediatevaluetype-1 }

```cpp
using IntermediateValueType = ValueType
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:12

## TSpringDamperInterpolatorTraits< FRotator > { #tspringdamperinterpolatortraitsfrotator }

```cpp
#include <ComposableCameraSpringDamperInterpolator.h>
```

```cpp
struct TSpringDamperInterpolatorTraits< FRotator >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:26

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< FVector > | [`ConvertTo`](#convertto-1) `static` `inline` |  |
| [`TValueTypeWrapper`](TValueTypeWrapper.md#tvaluetypewrapper)< FRotator > | [`ConvertFrom`](#convertfrom-1) `static` `inline` |  |

---

#### ConvertTo { #convertto-1 }

`static` `inline`

```cpp
static inline TValueTypeWrapper< FVector > ConvertTo(TValueTypeWrapper< FRotator > & WrappedValue)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:30

---

#### ConvertFrom { #convertfrom-1 }

`static` `inline`

```cpp
static inline TValueTypeWrapper< FRotator > ConvertFrom(TValueTypeWrapper< FVector > & WrappedValue)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:36

### Public Types

| Name | Description |
|------|-------------|
| [`IntermediateValueType`](#intermediatevaluetype-2)  |  |

---

#### IntermediateValueType { #intermediatevaluetype-2 }

```cpp
using IntermediateValueType = FVector
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSpringDamperInterpolator.h:28
