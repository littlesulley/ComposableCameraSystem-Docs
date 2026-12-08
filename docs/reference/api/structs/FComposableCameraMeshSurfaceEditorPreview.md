
# FComposableCameraMeshSurfaceEditorPreview { #fcomposablecamerameshsurfaceeditorpreview }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshSurfaceEditorPreview
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:228

Stored only in the actor's WITH_EDITORONLY_DATA property; legacy Levels have Version=0.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`Version`](#version)  |  |
| `double` | [`CellSize`](#cellsize)  |  |
| `FBox2D` | [`Bounds`](#bounds-1)  |  |
| TArray< [`FComposableCameraMeshPreviewCell`](FComposableCameraMeshPreviewCell.md#fcomposablecamerameshpreviewcell) > | [`Cells`](#cells)  |  |

---

#### Version { #version }

```cpp
int32 Version = 0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:231

---

#### CellSize { #cellsize }

```cpp
double CellSize = 10.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:232

---

#### Bounds { #bounds-1 }

```cpp
FBox2D Bounds = FBox2D(ForceInit)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:233

---

#### Cells { #cells }

```cpp
TArray< FComposableCameraMeshPreviewCell > Cells
```

Type: TArray< [`FComposableCameraMeshPreviewCell`](FComposableCameraMeshPreviewCell.md#fcomposablecamerameshpreviewcell) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:234

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`Serialize`](#serialize-4)  |  |

---

#### Serialize { #serialize-4 }

```cpp
bool Serialize(FArchive & Ar)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:236
