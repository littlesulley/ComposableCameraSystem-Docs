
# AComposableCameraMeshSurfaceStorageActor { #acomposablecamerameshsurfacestorageactor }

```cpp
#include <ComposableCameraMeshSurfaceStorageActor.h>
```

```cpp
class AComposableCameraMeshSurfaceStorageActor
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:15

> **Inherits:** `AActor`

Invisible, tool-owned Level data container. Users never place or edit it. Its transform anchors all surface data to the owning Level / Level Instance.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`AComposableCameraMeshSurfaceStorageActor`](#acomposablecamerameshsurfacestorageactor-1)  |  |
| `void` | [`PostLoad`](#postload-7) `virtual` `override` |  |
| `void` | [`BeginPlay`](#beginplay-5) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-6) `virtual` `override` |  |
| const TArray< [`FComposableCameraMeshLayerDefinition`](../structs/FComposableCameraMeshLayerDefinition.md#fcomposablecamerameshlayerdefinition) > & | [`GetLayers`](#getlayers) `const` `inline` |  |
| const [`FComposableCameraMeshSurfaceRuntimeData`](../structs/FComposableCameraMeshSurfaceRuntimeData.md#fcomposablecamerameshsurfaceruntimedata) & | [`GetRuntimeData`](#getruntimedata) `const` `inline` |  |
| `bool` | [`QueryLayers`](#querylayers) `const` | Returns all enabled Layers covering the nearest floor surface (or closest to PreferredWorldDistance when >= 0). |

---

#### AComposableCameraMeshSurfaceStorageActor { #acomposablecamerameshsurfacestorageactor-1 }

```cpp
AComposableCameraMeshSurfaceStorageActor()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:20

---

#### PostLoad { #postload-7 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:22

---

#### BeginPlay { #beginplay-5 }

`virtual` `override`

```cpp
virtual void BeginPlay() override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:23

---

#### EndPlay { #endplay-6 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:24

---

#### GetLayers { #getlayers }

`const` `inline`

```cpp
inline const TArray< FComposableCameraMeshLayerDefinition > & GetLayers() const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:26

---

#### GetRuntimeData { #getruntimedata }

`const` `inline`

```cpp
inline const FComposableCameraMeshSurfaceRuntimeData & GetRuntimeData() const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:27

---

#### QueryLayers { #querylayers }

`const`

```cpp
bool QueryLayers(const FVector & WorldPosition, double MaxWorldDistance, double SameSurfaceTolerance, FComposableCameraMeshLayerQueryResults & OutResults, double PreferredWorldDistance = -1.0) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:30

Returns all enabled Layers covering the nearest floor surface (or closest to PreferredWorldDistance when >= 0).

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraMeshLayerDefinition`](../structs/FComposableCameraMeshLayerDefinition.md#fcomposablecamerameshlayerdefinition) > | [`LayerDefinitions`](#layerdefinitions)  |  |
| [`FComposableCameraMeshSurfaceRuntimeData`](../structs/FComposableCameraMeshSurfaceRuntimeData.md#fcomposablecamerameshsurfaceruntimedata) | [`RuntimeData`](#runtimedata)  |  |

---

#### LayerDefinitions { #layerdefinitions }

```cpp
TArray< FComposableCameraMeshLayerDefinition > LayerDefinitions
```

Type: TArray< [`FComposableCameraMeshLayerDefinition`](../structs/FComposableCameraMeshLayerDefinition.md#fcomposablecamerameshlayerdefinition) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:63

---

#### RuntimeData { #runtimedata }

```cpp
FComposableCameraMeshSurfaceRuntimeData RuntimeData
```

Type: [`FComposableCameraMeshSurfaceRuntimeData`](../structs/FComposableCameraMeshSurfaceRuntimeData.md#fcomposablecamerameshsurfaceruntimedata)

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:66

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RebuildQueryResources`](#rebuildqueryresources)  |  |

---

#### RebuildQueryResources { #rebuildqueryresources }

```cpp
void RebuildQueryResources(bool bRebuildSpatialIndex = true)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceStorageActor.h:60
