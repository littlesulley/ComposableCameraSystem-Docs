
# FComposableCameraActivateParams { #fcomposablecameraactivateparams }

```cpp
#include <ComposableCameraCameraBase.h>
```

```cpp
struct FComposableCameraActivateParams
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:246

Parameters when activating a new camera.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bPreserveCameraPose`](#bpreservecamerapose)  |  |
| `FTransform` | [`InitialTransform`](#initialtransform)  |  |
| `bool` | [`bUseInitialTransformRotation`](#buseinitialtransformrotation)  |  |
| `bool` | [`bFreezeSourceCamera`](#bfreezesourcecamera)  |  |
| `bool` | [`bIsTransient`](#bistransient-1)  |  |
| `float` | [`LifeTime`](#lifetime-1)  |  |

---

#### bPreserveCameraPose { #bpreservecamerapose }

```cpp
bool bPreserveCameraPose { true }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:268

---

#### InitialTransform { #initialtransform }

```cpp
FTransform InitialTransform
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:272

---

#### bUseInitialTransformRotation { #buseinitialtransformrotation }

```cpp
bool bUseInitialTransformRotation { false }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:276

---

#### bFreezeSourceCamera { #bfreezesourcecamera }

```cpp
bool bFreezeSourceCamera { false }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:282

---

#### bIsTransient { #bistransient-1 }

```cpp
bool bIsTransient = false
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:286

---

#### LifeTime { #lifetime-1 }

```cpp
float LifeTime = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:290

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraActivateParams`](#fcomposablecameraactivateparams-1)  | Defaulted constructor. |
|  | [`FComposableCameraActivateParams`](#fcomposablecameraactivateparams-2) `inline` |  |
|  | [`FComposableCameraActivateParams`](#fcomposablecameraactivateparams-3) `inline` |  |

---

#### FComposableCameraActivateParams { #fcomposablecameraactivateparams-1 }

```cpp
FComposableCameraActivateParams() = default
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:250

Defaulted constructor.

---

#### FComposableCameraActivateParams { #fcomposablecameraactivateparams-2 }

`inline`

```cpp
inline FComposableCameraActivateParams(const FTransform & InInitialTransform)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:251

---

#### FComposableCameraActivateParams { #fcomposablecameraactivateparams-3 }

`inline`

```cpp
inline FComposableCameraActivateParams(bool bInPreserveCameraPose, const FTransform & InInitialTransform, bool bInUseInitialTransformRotation, bool bInIsTransient, float InLifeTime)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:252
