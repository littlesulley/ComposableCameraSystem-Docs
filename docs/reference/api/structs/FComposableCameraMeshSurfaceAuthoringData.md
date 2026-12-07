
# FComposableCameraMeshSurfaceAuthoringData { #fcomposablecamerameshsurfaceauthoringdata }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshSurfaceAuthoringData
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:147

Full-fidelity tool source. Future simplification must never overwrite it.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< FVector3f >` | [`Vertices`](#vertices-2)  |  |
| `TArray< int32 >` | [`Indices`](#indices-1)  |  |
| `TArray< FGuid >` | [`TriangleLayerIds`](#trianglelayerids)  | Stable layer GUID per triangle. |

---

#### Vertices { #vertices-2 }

```cpp
TArray< FVector3f > Vertices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:152

---

#### Indices { #indices-1 }

```cpp
TArray< int32 > Indices
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:155

---

#### TriangleLayerIds { #trianglelayerids }

```cpp
TArray< FGuid > TriangleLayerIds
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:159

Stable layer GUID per triangle.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset-4) `inline` |  |
| `bool` | [`IsConsistent`](#isconsistent-1) `const` `inline` |  |

---

#### Reset { #reset-4 }

`inline`

```cpp
inline void Reset()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:170

---

#### IsConsistent { #isconsistent-1 }

`const` `inline`

```cpp
inline bool IsConsistent() const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:181
