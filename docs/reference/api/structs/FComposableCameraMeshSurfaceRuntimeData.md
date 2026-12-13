
# FComposableCameraMeshSurfaceRuntimeData { #fcomposablecamerameshsurfaceruntimedata }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshSurfaceRuntimeData
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:53

Cooked, replaceable query output. It is not a StaticMesh or collision asset.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< FVector3f >` | [`Vertices`](#vertices-1)  |  |
| `TArray< int32 >` | [`Indices`](#indices)  |  |
| `TArray< int32 >` | [`TriangleLayerIndices`](#trianglelayerindices)  | One layer-array index per triangle. |
| `FBox` | [`LocalBounds`](#localbounds)  |  |

---

#### Vertices { #vertices-1 }

```cpp
TArray< FVector3f > Vertices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:58

---

#### Indices { #indices }

```cpp
TArray< int32 > Indices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:61

---

#### TriangleLayerIndices { #trianglelayerindices }

```cpp
TArray< int32 > TriangleLayerIndices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:65

One layer-array index per triangle.

---

#### LocalBounds { #localbounds }

```cpp
FBox LocalBounds = FBox(ForceInit)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:68

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset-4)  |  |
| `bool` | [`IsConsistent`](#isconsistent) `const` |  |
| `void` | [`RebuildSpatialIndex`](#rebuildspatialindex)  | Build disposable acceleration after geometry changes, never during query. |
| `bool` | [`HasSpatialIndex`](#hasspatialindex) `const` |  |
| `bool` | [`QueryLocalRayLayers`](#querylocalraylayers) `const` | Finds every enabled Layer on the first surface along a local-space ray (or closest to PreferredRayDistance when >= 0). Results follow Layer array order (top row first). Optional OutTriangleTests counts exact predicates for pruning diagnostics. Optional OutLayerRayDistances reports each Layer's own chosen hit, aligned with OutLayerIndices. |

---

#### Reset { #reset-4 }

```cpp
void Reset()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:70

---

#### IsConsistent { #isconsistent }

`const`

```cpp
bool IsConsistent() const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:71

---

#### RebuildSpatialIndex { #rebuildspatialindex }

```cpp
void RebuildSpatialIndex()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:74

Build disposable acceleration after geometry changes, never during query.

---

#### HasSpatialIndex { #hasspatialindex }

`const`

```cpp
bool HasSpatialIndex() const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:75

---

#### QueryLocalRayLayers { #querylocalraylayers }

`const`

```cpp
bool QueryLocalRayLayers(const FVector & LocalOrigin, const FVector & LocalDirection, double MaxDistance, double SameSurfaceTolerance, TConstArrayView< FComposableCameraMeshLayerDefinition > Layers, TArray< int32, TInlineAllocator< 16 > > & OutLayerIndices, FVector & OutLocalSurfacePosition, double & OutRayDistance, int32 * OutTriangleTests = nullptr, TArray< double, TInlineAllocator< 16 > > * OutLayerRayDistances = nullptr, double PreferredRayDistance = -1.0) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:83

Finds every enabled Layer on the first surface along a local-space ray (or closest to PreferredRayDistance when >= 0). Results follow Layer array order (top row first). Optional OutTriangleTests counts exact predicates for pruning diagnostics. Optional OutLayerRayDistances reports each Layer's own chosen hit, aligned with OutLayerIndices.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< FSpatialNode >` | [`SpatialNodes`](#spatialnodes)  |  |
| `TArray< int32 >` | [`SpatialTriangleIndices`](#spatialtriangleindices)  |  |
| `int32` | [`IndexedVertexCount`](#indexedvertexcount)  |  |
| `int32` | [`IndexedIndexCount`](#indexedindexcount)  |  |
| `int32` | [`IndexedLayerIndexCount`](#indexedlayerindexcount)  |  |

---

#### SpatialNodes { #spatialnodes }

```cpp
TArray< FSpatialNode > SpatialNodes
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:110

---

#### SpatialTriangleIndices { #spatialtriangleindices }

```cpp
TArray< int32 > SpatialTriangleIndices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:111

---

#### IndexedVertexCount { #indexedvertexcount }

```cpp
int32 IndexedVertexCount = 0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:112

---

#### IndexedIndexCount { #indexedindexcount }

```cpp
int32 IndexedIndexCount = 0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:113

---

#### IndexedLayerIndexCount { #indexedlayerindexcount }

```cpp
int32 IndexedLayerIndexCount = 0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:114

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`BuildSpatialNode`](#buildspatialnode)  |  |

---

#### BuildSpatialNode { #buildspatialnode }

```cpp
int32 BuildSpatialNode(int32 FirstTriangle, int32 NumTriangles, TConstArrayView< FBox > TriangleBounds)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:106
