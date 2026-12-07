
# FComposableCameraMeshLayerQueryResult { #fcomposablecamerameshlayerqueryresult }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshLayerQueryResult
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:236

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid-5)  |  |
| `FName` | [`LayerName`](#layername-1)  |  |
| `int32` | [`LayerOrder`](#layerorder)  | Zero-based order in the Mesh Camera Layers list. Lower draws above higher. |
| TObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile-3)  |  |
| `FVector` | [`SurfacePosition`](#surfaceposition)  | This Layer's own saved triangle intersection at the supplied ground XY. Never replaced by GroundHit.ImpactPoint. |
| `double` | [`VerticalDistance`](#verticaldistance)  | Absolute world-Z separation from GroundHit.ImpactPoint, in cm. Low-level storage ray queries report distance from their ray origin. |
| TObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) > | [`StorageActor`](#storageactor-1)  | Runtime identity. Layer GUIDs can repeat across instanced storage actors. |

---

#### LayerId { #layerid-5 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:241

---

#### LayerName { #layername-1 }

```cpp
FName LayerName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:244

---

#### LayerOrder { #layerorder }

```cpp
int32 LayerOrder = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:248

Zero-based order in the Mesh Camera Layers list. Lower draws above higher.

---

#### Profile { #profile-3 }

```cpp
TObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:251

---

#### SurfacePosition { #surfaceposition }

```cpp
FVector SurfacePosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:255

This Layer's own saved triangle intersection at the supplied ground XY. Never replaced by GroundHit.ImpactPoint.

---

#### VerticalDistance { #verticaldistance }

```cpp
double VerticalDistance = 0.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:259

Absolute world-Z separation from GroundHit.ImpactPoint, in cm. Low-level storage ray queries report distance from their ray origin.

---

#### StorageActor { #storageactor-1 }

```cpp
TObjectPtr< AComposableCameraMeshSurfaceStorageActor > StorageActor
```

Type: TObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:263

Runtime identity. Layer GUIDs can repeat across instanced storage actors.
