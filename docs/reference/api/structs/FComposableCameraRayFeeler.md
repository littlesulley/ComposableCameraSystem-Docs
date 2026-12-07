
# FComposableCameraRayFeeler { #fcomposablecamerarayfeeler }

```cpp
#include <ComposableCameraDynamicDeocclusionTransition.h>
```

```cpp
struct FComposableCameraRayFeeler
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:13

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`Yaw`](#yaw)  |  |
| `float` | [`Pitch`](#pitch)  |  |
| `float` | [`Length`](#length)  |  |
| `float` | [`Radius`](#radius)  |  |
| `FVector` | [`Offset`](#offset)  |  |
| `TObjectPtr< UCurveFloat >` | [`StrengthCurve`](#strengthcurve)  |  |

---

#### Yaw { #yaw }

```cpp
float Yaw { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:19

---

#### Pitch { #pitch }

```cpp
float Pitch { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:22

---

#### Length { #length }

```cpp
float Length { 100.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:25

---

#### Radius { #radius }

```cpp
float Radius { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:28

---

#### Offset { #offset }

```cpp
FVector Offset { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:31

---

#### StrengthCurve { #strengthcurve }

```cpp
TObjectPtr< UCurveFloat > StrengthCurve { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:34

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`GetRayStartPosition`](#getraystartposition) `const` `inline` |  |
| `FVector` | [`GetRayEndPosition`](#getrayendposition) `const` `inline` |  |

---

#### GetRayStartPosition { #getraystartposition }

`const` `inline`

```cpp
inline FVector GetRayStartPosition(const FComposableCameraPose & Pose) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:37

---

#### GetRayEndPosition { #getrayendposition }

`const` `inline`

```cpp
inline FVector GetRayEndPosition(const FComposableCameraPose & Pose) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraDynamicDeocclusionTransition.h:42
