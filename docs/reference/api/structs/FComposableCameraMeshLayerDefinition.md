
# FComposableCameraMeshLayerDefinition { #fcomposablecamerameshlayerdefinition }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshLayerDefinition
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:13

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid-4)  | Stable authoring identity. Generated and maintained by the mesh-layer tool. |
| `FName` | [`Name`](#name-1)  |  |
| TObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile-2)  |  |
| `TEnumAsByte< ECollisionChannel >` | [`TraceChannel`](#tracechannel)  | Channel used to pick and project this Layer's authoring surface. Existing geometry is not reprojected on change. |
| `FLinearColor` | [`DebugColor`](#debugcolor)  |  |
| `bool` | [`bEnabled`](#benabled-1)  |  |

---

#### LayerId { #layerid-4 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:19

Stable authoring identity. Generated and maintained by the mesh-layer tool.

---

#### Name { #name-1 }

```cpp
FName Name = TEXT("Mesh Layer")
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:22

---

#### Profile { #profile-2 }

```cpp
TObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:25

---

#### TraceChannel { #tracechannel }

```cpp
TEnumAsByte< ECollisionChannel > TraceChannel = ECC_Visibility
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:29

Channel used to pick and project this Layer's authoring surface. Existing geometry is not reprojected on change.

---

#### DebugColor { #debugcolor }

```cpp
FLinearColor DebugColor = FLinearColor(0.1f, 0.65f, 1.0f, 0.5f)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:32

---

#### bEnabled { #benabled-1 }

```cpp
bool bEnabled = true
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:35
