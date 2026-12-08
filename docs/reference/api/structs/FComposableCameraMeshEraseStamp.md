
# FComposableCameraMeshEraseStamp { #fcomposablecameramesherasestamp }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshEraseStamp
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:126

Document-local affine coordinates for a bounded circular eraser.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Center`](#center)  |  |
| `FVector` | [`AxisX`](#axisx)  |  |
| `FVector` | [`AxisY`](#axisy)  |  |
| `FVector` | [`AxisZ`](#axisz)  |  |
| `double` | [`Radius`](#radius-3)  |  |
| `double` | [`Depth`](#depth)  |  |

---

#### Center { #center }

```cpp
FVector Center = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:130

---

#### AxisX { #axisx }

```cpp
FVector AxisX = FVector::ForwardVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:131

---

#### AxisY { #axisy }

```cpp
FVector AxisY = FVector::RightVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:132

---

#### AxisZ { #axisz }

```cpp
FVector AxisZ = FVector::UpVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:133

---

#### Radius { #radius-3 }

```cpp
double Radius = 150.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:134

---

#### Depth { #depth }

```cpp
double Depth = 100.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:135
