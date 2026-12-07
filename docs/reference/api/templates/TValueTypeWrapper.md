
# TValueTypeWrapper { #tvaluetypewrapper }

```cpp
#include <ComposableCameraInterpolatorBase.h>
```

```cpp
template<typename ValueType>
struct TValueTypeWrapper
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:12

### Friends

| Name | Description |
|------|-------------|
| [`operator-`](#operator) `inline` |  |
| [`operator+`](#operator-1) `inline` |  |
| [`operator*`](#operator-2) `inline` |  |

---

#### operator- { #operator }

`inline`

```cpp
friend inline TValueTypeWrapper operator-(const TValueTypeWrapper & LHS, const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:39

---

#### operator+ { #operator-1 }

`inline`

```cpp
friend inline TValueTypeWrapper operator+(const TValueTypeWrapper & LHS, const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:43

---

#### operator* { #operator-2 }

`inline`

```cpp
friend inline TValueTypeWrapper operator*(double Multiplier, const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:47

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `ValueType` | [`Value`](#value)  |  |

---

#### Value { #value }

```cpp
ValueType Value {}
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:60

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TValueTypeWrapper`](#tvaluetypewrapper-1) `inline` |  |
|  | [`TValueTypeWrapper`](#tvaluetypewrapper-2) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator-=`](#operator-3) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator+=`](#operator-4) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator*=`](#operator-5) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator-`](#operator-6) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) | [`operator*`](#operator-7) `const` `inline` |  |

---

#### TValueTypeWrapper { #tvaluetypewrapper-1 }

`inline`

```cpp
inline TValueTypeWrapper()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:14

---

#### TValueTypeWrapper { #tvaluetypewrapper-2 }

`inline`

```cpp
inline TValueTypeWrapper(const ValueType & Value)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:16

---

#### operator-= { #operator-3 }

`inline`

```cpp
inline TValueTypeWrapper & operator-=(const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:19

---

#### operator+= { #operator-4 }

`inline`

```cpp
inline TValueTypeWrapper & operator+=(const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:24

---

#### operator*= { #operator-5 }

`inline`

```cpp
inline TValueTypeWrapper & operator*=(double Multiplier)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:29

---

#### operator- { #operator-6 }

`inline`

```cpp
inline TValueTypeWrapper & operator-()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:34

---

#### operator* { #operator-7 }

`const` `inline`

```cpp
inline TValueTypeWrapper operator*(double Multiplier) const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:51

## TValueTypeWrapper< FRotator > { #tvaluetypewrapperfrotator }

```cpp
#include <ComposableCameraInterpolatorBase.h>
```

```cpp
struct TValueTypeWrapper< FRotator >
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:64

### Friends

| Name | Description |
|------|-------------|
| [`operator-`](#operator-12) `inline` |  |
| [`operator+`](#operator-13) `inline` |  |

---

#### operator- { #operator-12 }

`inline`

```cpp
friend inline TValueTypeWrapper operator-(const TValueTypeWrapper & LHS, const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:86

---

#### operator+ { #operator-13 }

`inline`

```cpp
friend inline TValueTypeWrapper operator+(const TValueTypeWrapper & LHS, const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:90

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FRotator` | [`Value`](#value-6)  |  |

---

#### Value { #value-6 }

```cpp
FRotator Value {}
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:99

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TValueTypeWrapper`](#tvaluetypewrapper-3) `inline` |  |
|  | [`TValueTypeWrapper`](#tvaluetypewrapper-4) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator-=`](#operator-14) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator+=`](#operator-15) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) & | [`operator*=`](#operator-16) `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) | [`operator*`](#operator-17) `const` `inline` |  |
| [`TValueTypeWrapper`](#tvaluetypewrapper) | [`operator/`](#operator-18) `const` `inline` |  |

---

#### TValueTypeWrapper { #tvaluetypewrapper-3 }

`inline`

```cpp
inline TValueTypeWrapper()
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:66

---

#### TValueTypeWrapper { #tvaluetypewrapper-4 }

`inline`

```cpp
inline TValueTypeWrapper(const FRotator & Value)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:68

---

#### operator-= { #operator-14 }

`inline`

```cpp
inline TValueTypeWrapper & operator-=(const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:71

---

#### operator+= { #operator-15 }

`inline`

```cpp
inline TValueTypeWrapper & operator+=(const TValueTypeWrapper & RHS)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:76

---

#### operator*= { #operator-16 }

`inline`

```cpp
inline TValueTypeWrapper & operator*=(double Multiplier)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:81

---

#### operator* { #operator-17 }

`const` `inline`

```cpp
inline TValueTypeWrapper operator*(double Multiplier) const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:94

---

#### operator/ { #operator-18 }

`const` `inline`

```cpp
inline TValueTypeWrapper operator/(double Multiplier, double Multiplier) const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:55
