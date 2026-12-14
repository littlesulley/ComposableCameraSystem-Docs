
# FComposableCameraActivateParams { #fcomposablecameraactivateparams }

```cpp
#include <ComposableCameraCameraBase.h>
```

```cpp
struct FComposableCameraActivateParams
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:255

Parameters when activating a new camera.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bPreserveCameraPose`](#bpreservecamerapose)  | Use the current view and [compatible pivot history](../../../user-guide/transitions-and-blending.md#preserving-pivot-motion) if the destination Camera Type also enables `bDefaultPreserveCameraPose`. |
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

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:277

---

#### InitialTransform { #initialtransform }

```cpp
FTransform InitialTransform
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:281

---

#### bUseInitialTransformRotation { #buseinitialtransformrotation }

```cpp
bool bUseInitialTransformRotation { false }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:285

---

#### bFreezeSourceCamera { #bfreezesourcecamera }

```cpp
bool bFreezeSourceCamera { false }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:291

---

#### bIsTransient { #bistransient-1 }

```cpp
bool bIsTransient = false
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:295

---

#### LifeTime { #lifetime-1 }

```cpp
float LifeTime = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:299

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

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:259

Defaulted constructor.

---

#### FComposableCameraActivateParams { #fcomposablecameraactivateparams-2 }

`inline`

```cpp
inline FComposableCameraActivateParams(const FTransform & InInitialTransform)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:260

---

#### FComposableCameraActivateParams { #fcomposablecameraactivateparams-3 }

`inline`

```cpp
inline FComposableCameraActivateParams(bool bInPreserveCameraPose, const FTransform & InInitialTransform, bool bInUseInitialTransformRotation, bool bInIsTransient, float InLifeTime)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:261
