# FComposableCameraIndoorSurfaceAuthoringData { #fcomposablecameraindoorsurfaceauthoringdata }

```cpp
#include <ComposableCameraIndoorSurfaceTypes.h>
```

Full-fidelity indoor surface source data used by the editor tool. Future simplification must never overwrite this authoring source.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< FVector3f >` | [`Vertices`](#vertices) | Local-space authoring vertices. |
| `TArray< int32 >` | [`Indices`](#indices) | Triangle indices. |
| `TArray< FGuid >` | [`TriangleLayerIds`](#trianglelayerids) | Stable layer GUID per triangle. |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset) `inline` | Clears authoring data. |
| `bool` | [`IsConsistent`](#isconsistent) `const` `inline` | Validates triangle/index array shape. |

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

#### TriangleLayerIds { #trianglelayerids }

```cpp
TArray< FGuid > TriangleLayerIds
```

---

#### Reset { #reset }

`inline`

```cpp
inline void Reset()
```

---

#### IsConsistent { #isconsistent }

`const` `inline`

```cpp
inline bool IsConsistent() const
```
