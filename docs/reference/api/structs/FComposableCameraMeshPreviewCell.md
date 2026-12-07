
# FComposableCameraMeshPreviewCell { #fcomposablecamerameshpreviewcell }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshPreviewCell
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:203

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Position`](#position-2)  |  |
| `FVector` | [`Normal`](#normal)  |  |
| `FGuid` | [`LayerId`](#layerid)  |  |
| `bool` | [`bFullCoverage`](#bfullcoverage)  |  |
| TArray< [`FComposableCameraMeshPreviewPatch`](FComposableCameraMeshPreviewPatch.md#fcomposablecamerameshpreviewpatch) > | [`Patches`](#patches-2)  |  |

---

#### Position { #position-2 }

```cpp
FVector Position = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:206

---

#### Normal { #normal }

```cpp
FVector Normal = FVector::UpVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:207

---

#### LayerId { #layerid }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:208

---

#### bFullCoverage { #bfullcoverage }

```cpp
bool bFullCoverage = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:209

---

#### Patches { #patches-2 }

```cpp
TArray< FComposableCameraMeshPreviewPatch > Patches
```

Type: TArray< [`FComposableCameraMeshPreviewPatch`](FComposableCameraMeshPreviewPatch.md#fcomposablecamerameshpreviewpatch) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:210
