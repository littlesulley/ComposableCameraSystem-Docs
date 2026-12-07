
# TIIRInterpolatorTraits { #tiirinterpolatortraits }

```cpp
#include <ComposableCameraIIRInterpolator.h>
```

```cpp
template<typename ValueType>
struct TIIRInterpolatorTraits
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:10

## TIIRInterpolatorTraits< double > { #tiirinterpolatortraitsdouble }

```cpp
#include <ComposableCameraIIRInterpolator.h>
```

```cpp
struct TIIRInterpolatorTraits< double >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:13

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`InterpTo`](#interpto) `static` `inline` |  |

---

#### InterpTo { #interpto }

`static` `inline`

```cpp
static inline double InterpTo(double CurrentValue, double TargetValue, float DeltaTime, double Speed)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:15

## TIIRInterpolatorTraits< FRotator > { #tiirinterpolatortraitsfrotator }

```cpp
#include <ComposableCameraIIRInterpolator.h>
```

```cpp
struct TIIRInterpolatorTraits< FRotator >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:31

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FRotator` | [`InterpTo`](#interpto-1) `static` `inline` |  |

---

#### InterpTo { #interpto-1 }

`static` `inline`

```cpp
static inline FRotator InterpTo(const FRotator & CurrentValue, const FRotator & TargetValue, float DeltaTime, double Speed)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:33

## TIIRInterpolatorTraits< FVector3d > { #tiirinterpolatortraitsfvector3d }

```cpp
#include <ComposableCameraIIRInterpolator.h>
```

```cpp
struct TIIRInterpolatorTraits< FVector3d >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:22

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector3d` | [`InterpTo`](#interpto-2) `static` `inline` |  |

---

#### InterpTo { #interpto-2 }

`static` `inline`

```cpp
static inline FVector3d InterpTo(const FVector3d & CurrentValue, const FVector3d & TargetValue, float DeltaTime, double Speed)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraIIRInterpolator.h:24
