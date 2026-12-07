
# TSimpleSpringInterpolatorTraits { #tsimplespringinterpolatortraits }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
template<typename ValueType>
struct TSimpleSpringInterpolatorTraits
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:11

## TSimpleSpringInterpolatorTraits< double > { #tsimplespringinterpolatortraitsdouble }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
struct TSimpleSpringInterpolatorTraits< double >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:14

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`Damp`](#damp) `static` `inline` |  |

---

#### Damp { #damp }

`static` `inline`

```cpp
static inline double Damp(double CurrentValue, double TargetValue, float DeltaTime, float DampTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:16

## TSimpleSpringInterpolatorTraits< FRotator > { #tsimplespringinterpolatortraitsfrotator }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
struct TSimpleSpringInterpolatorTraits< FRotator >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:46

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FRotator` | [`Damp`](#damp-1) `static` `inline` |  |

---

#### Damp { #damp-1 }

`static` `inline`

```cpp
static inline FRotator Damp(const FRotator & CurrentValue, const FRotator & TargetValue, float DeltaTime, float DampTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:48

## TSimpleSpringInterpolatorTraits< FVector2d > { #tsimplespringinterpolatortraitsfvector2d }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
struct TSimpleSpringInterpolatorTraits< FVector2d >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:23

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector2d` | [`Damp`](#damp-2) `static` `inline` |  |

---

#### Damp { #damp-2 }

`static` `inline`

```cpp
static inline FVector2d Damp(const FVector2d & CurrentValue, const FVector2d & TargetValue, float DeltaTime, float DampTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:25

## TSimpleSpringInterpolatorTraits< FVector3d > { #tsimplespringinterpolatortraitsfvector3d }

```cpp
#include <ComposableCameraSimpleSpringInterpolator.h>
```

```cpp
struct TSimpleSpringInterpolatorTraits< FVector3d >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:34

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector3d` | [`Damp`](#damp-3) `static` `inline` |  |

---

#### Damp { #damp-3 }

`static` `inline`

```cpp
static inline FVector3d Damp(const FVector3d & CurrentValue, const FVector3d & TargetValue, float DeltaTime, float DampTime)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraSimpleSpringInterpolator.h:36
