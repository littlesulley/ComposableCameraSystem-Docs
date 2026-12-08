
# FComposableCameraMeshAuthoredShape { #fcomposablecamerameshauthoredshape }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshAuthoredShape
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:140

Retained editor source; rectangle/circle use two controls, polygons use vertices.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`ShapeId`](#shapeid)  |  |
| `FGuid` | [`LayerId`](#layerid-2)  |  |
| [`EComposableCameraMeshShapeType`](../enumerations/Enumerations.md#ecomposablecamerameshshapetype) | [`Type`](#type-3)  |  |
| `TArray< FVector2D >` | [`ControlPoints`](#controlpoints-1)  |  |
| `FVector` | [`PlaneOrigin`](#planeorigin)  |  |
| `FVector` | [`PlaneNormal`](#planenormal)  |  |
| `double` | [`SampleSpacing`](#samplespacing)  |  |
| `double` | [`ProjectionDistance`](#projectiondistance)  |  |
| `double` | [`MinimumFloorNormalZ`](#minimumfloornormalz)  |  |
| `int32` | [`CircleSegments`](#circlesegments)  |  |
| TArray< [`FComposableCameraMeshEraseStamp`](FComposableCameraMeshEraseStamp.md#fcomposablecameramesherasestamp) > | [`Erasures`](#erasures)  | Reapplied when controls change, so editing never resurrects erased coverage. |

---

#### ShapeId { #shapeid }

```cpp
FGuid ShapeId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:144

---

#### LayerId { #layerid-2 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:145

---

#### Type { #type-3 }

```cpp
EComposableCameraMeshShapeType Type = EComposableCameraMeshShapeType::Rectangle
```

Type: [`EComposableCameraMeshShapeType`](../enumerations/Enumerations.md#ecomposablecamerameshshapetype)

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:146

---

#### ControlPoints { #controlpoints-1 }

```cpp
TArray< FVector2D > ControlPoints
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:147

---

#### PlaneOrigin { #planeorigin }

```cpp
FVector PlaneOrigin = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:148

---

#### PlaneNormal { #planenormal }

```cpp
FVector PlaneNormal = FVector::UpVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:149

---

#### SampleSpacing { #samplespacing }

```cpp
double SampleSpacing = 100.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:150

---

#### ProjectionDistance { #projectiondistance }

```cpp
double ProjectionDistance = 100.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:151

---

#### MinimumFloorNormalZ { #minimumfloornormalz }

```cpp
double MinimumFloorNormalZ = 0.25
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:152

---

#### CircleSegments { #circlesegments }

```cpp
int32 CircleSegments = 64
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:153

---

#### Erasures { #erasures }

```cpp
TArray< FComposableCameraMeshEraseStamp > Erasures
```

Type: TArray< [`FComposableCameraMeshEraseStamp`](FComposableCameraMeshEraseStamp.md#fcomposablecameramesherasestamp) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:155

Reapplied when controls change, so editing never resurrects erased coverage.
