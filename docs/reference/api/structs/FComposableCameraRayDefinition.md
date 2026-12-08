
# FComposableCameraRayDefinition { #fcomposablecameraraydefinition }

```cpp
#include <ComposableCameraCylindricalTransition.h>
```

```cpp
struct FComposableCameraRayDefinition
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCylindricalTransition.h:15

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Origin`](#origin)  |  |
| `FVector` | [`Direction`](#direction)  |  |
| `float` | [`MinimumDistance`](#minimumdistance)  |  |

---

#### Origin { #origin }

```cpp
FVector Origin
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCylindricalTransition.h:132

---

#### Direction { #direction }

```cpp
FVector Direction
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCylindricalTransition.h:135

---

#### MinimumDistance { #minimumdistance }

```cpp
float MinimumDistance
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCylindricalTransition.h:138

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraRayDefinition`](#fcomposablecameraraydefinition-1) `inline` |  |
| [`FComposableCameraNearestPointsOnRaysResult`](FComposableCameraNearestPointsOnRaysResult.md#fcomposablecameranearestpointsonraysresult) | [`FindNearestPointsByOtherRay`](#findnearestpointsbyotherray) `inline` |  |

---

#### FComposableCameraRayDefinition { #fcomposablecameraraydefinition-1 }

`inline`

```cpp
inline FComposableCameraRayDefinition(FVector InOrigin, FVector InDirection, float InMinimumDistance)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCylindricalTransition.h:17

---

#### FindNearestPointsByOtherRay { #findnearestpointsbyotherray }

`inline`

```cpp
inline FComposableCameraNearestPointsOnRaysResult FindNearestPointsByOtherRay(const FComposableCameraRayDefinition & OtherRay)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCylindricalTransition.h:21
