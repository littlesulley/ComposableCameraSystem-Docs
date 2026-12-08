
# FComposableCameraMeshPreviewPatch { #fcomposablecamerameshpreviewpatch }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshPreviewPatch
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:207

Editor-only derived polygons. GUIDs keep metadata/color independent of geometry.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid-1)  |  |
| `FVector` | [`Normal`](#normal-1)  |  |
| `TArray< FVector >` | [`Vertices`](#vertices)  |  |

---

#### LayerId { #layerid-1 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:210

---

#### Normal { #normal-1 }

```cpp
FVector Normal = FVector::UpVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:211

---

#### Vertices { #vertices }

```cpp
TArray< FVector > Vertices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:212
