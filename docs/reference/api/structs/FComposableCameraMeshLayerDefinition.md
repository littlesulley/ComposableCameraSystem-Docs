
# FComposableCameraMeshLayerDefinition { #fcomposablecamerameshlayerdefinition }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshLayerDefinition
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:14

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid-4)  | Stable authoring identity. Generated and maintained by the mesh-layer tool. |
| `FName` | [`Name`](#name-1)  |  |
| TObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile-2)  |  |
| `TEnumAsByte< ECollisionChannel >` | [`TraceChannel`](#tracechannel)  | Channel used to pick and project this Layer's authoring surface. Existing geometry is not reprojected on change. |
| `FLinearColor` | [`DebugColor`](#debugcolor)  |  |
| `bool` | [`bEnabled`](#benabled-4)  |  |
| `int32` | [`Priority`](#priority-1)  | Explicit layer priority. Higher priority wins before list row order across overlapping layers and sublevels. |
| `bool` | [`bTraceComplex`](#btracecomplex)  | When true (default), authoring projections trace complex mesh triangles. Disable for stairs/grates where runtime floor hits use simple collision ramps. |
| [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) | [`ParameterOverrides`](#parameteroverrides-2)  | Optional per-layer parameter overrides layered on top of Profile's parameters (supports level AActor* references). |

---

#### LayerId { #layerid-4 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:20

Stable authoring identity. Generated and maintained by the mesh-layer tool.

---

#### Name { #name-1 }

```cpp
FName Name = TEXT("Mesh Layer")
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:23

---

#### Profile { #profile-2 }

```cpp
TObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:26

---

#### TraceChannel { #tracechannel }

```cpp
TEnumAsByte< ECollisionChannel > TraceChannel = ECC_Visibility
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:30

Channel used to pick and project this Layer's authoring surface. Existing geometry is not reprojected on change.

---

#### DebugColor { #debugcolor }

```cpp
FLinearColor DebugColor = FLinearColor(0.1f, 0.65f, 1.0f, 0.5f)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:33

---

#### bEnabled { #benabled-4 }

```cpp
bool bEnabled = true
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:36

---

#### Priority { #priority-1 }

```cpp
int32 Priority = 0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:40

Explicit layer priority. Higher priority wins before list row order across overlapping layers and sublevels.

---

#### bTraceComplex { #btracecomplex }

```cpp
bool bTraceComplex = true
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:44

When true (default), authoring projections trace complex mesh triangles. Disable for stairs/grates where runtime floor hits use simple collision ramps.

---

#### ParameterOverrides { #parameteroverrides-2 }

```cpp
FComposableCameraExposedParameterValues ParameterOverrides
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:48

Optional per-layer parameter overrides layered on top of Profile's parameters (supports level AActor* references).
