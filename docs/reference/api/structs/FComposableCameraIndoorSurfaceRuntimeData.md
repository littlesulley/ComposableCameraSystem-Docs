# FComposableCameraIndoorSurfaceRuntimeData { #fcomposablecameraindoorsurfaceruntimedata }

```cpp
#include <ComposableCameraIndoorSurfaceTypes.h>
```

Cooked indoor surface query output. It is replaceable runtime data, not a StaticMesh or collision asset.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< FVector3f >` | [`Vertices`](#vertices) | Local-space runtime vertices. |
| `TArray< int32 >` | [`Indices`](#indices) | Triangle indices. |
| `TArray< int32 >` | [`TriangleLayerIndices`](#trianglelayerindices) | One layer-array index per triangle. |
| `FBox` | [`LocalBounds`](#localbounds) | Local bounds of the runtime surface data. |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset) | Clears runtime data. |
| `bool` | [`IsConsistent`](#isconsistent) `const` | Validates triangle/index array shape. |
| `bool` | [`QueryLocalRay`](#querylocalray) `const` | Finds the first surface along a local-space ray, resolving same-distance layers by priority. |

---

#### Vertices { #vertices }

```cpp
TArray< FVector3f > Vertices
```

---

#### Indices { #indices }

```cpp
TArray< int32 > Indices
```

---

#### TriangleLayerIndices { #trianglelayerindices }

```cpp
TArray< int32 > TriangleLayerIndices
```

---

#### LocalBounds { #localbounds }

```cpp
FBox LocalBounds = FBox(ForceInit)
```

---

#### Reset { #reset }

```cpp
void Reset()
```

---

#### IsConsistent { #isconsistent }

`const`

```cpp
bool IsConsistent() const
```

---

#### QueryLocalRay { #querylocalray }

`const`

```cpp
bool QueryLocalRay(
    const FVector & LocalOrigin,
    const FVector & LocalDirection,
    double MaxDistance,
    double SameSurfaceTolerance,
    TConstArrayView< FComposableCameraIndoorLayerDefinition > Layers,
    int32 & OutLayerIndex,
    FVector & OutLocalSurfacePosition,
    double & OutRayDistance) const
```
