# AComposableCameraMeshSurfaceStorageActor { #acomposablecamerameshsurfacestorageactor }

```cpp
#include <ComposableCameraMeshSurfaceStorageActor.h>
```

> **Inherits:** `AActor`

Invisible, tool-owned Level data container. Users do not place or edit this actor directly. Its transform anchors all surface data to the owning Level or Level Instance.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| | [`AComposableCameraMeshSurfaceStorageActor`](#acomposablecamerameshsurfacestorageactor-1) | Constructor. |
| `void` | [`BeginPlay`](#beginplay) `virtual` | Registers the actor with the mesh world subsystem. |
| `void` | [`EndPlay`](#endplay) `virtual` | Unregisters the actor from the mesh world subsystem. |
| `const TArray< FComposableCameraMeshLayerDefinition > &` | [`GetLayers`](#getlayers) `const` `inline` | Returns serialized layer definitions. |
| `const FComposableCameraMeshSurfaceRuntimeData &` | [`GetRuntimeData`](#getruntimedata) `const` `inline` | Returns cooked query data. |
| `bool` | [`QueryLayer`](#querylayer) `const` | Queries the winning mesh layer below a world position. |

---

#### AComposableCameraMeshSurfaceStorageActor { #acomposablecamerameshsurfacestorageactor-1 }

```cpp
AComposableCameraMeshSurfaceStorageActor()
```

---

#### BeginPlay { #beginplay }

`virtual`

```cpp
virtual void BeginPlay()
```

---

#### EndPlay { #endplay }

`virtual`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason)
```

---

#### GetLayers { #getlayers }

`const` `inline`

```cpp
inline const TArray< FComposableCameraMeshLayerDefinition > & GetLayers() const
```

---

#### GetRuntimeData { #getruntimedata }

`const` `inline`

```cpp
inline const FComposableCameraMeshSurfaceRuntimeData & GetRuntimeData() const
```

---

#### QueryLayer { #querylayer }

`const`

```cpp
bool QueryLayer(
    const FVector & WorldPosition,
    double MaxWorldDistance,
    double SameSurfaceTolerance,
    FComposableCameraMeshLayerQueryResult & OutResult) const
```

### Editor-Only Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsListedInSceneOutliner`](#islistedinsceneoutliner) `virtual` `const` `inline` | Returns false so the tool-owned actor stays hidden. |
| `const FComposableCameraMeshSurfaceAuthoringData &` | [`GetAuthoringData`](#getauthoringdata) `const` `inline` | Returns full-fidelity authoring data. |
| `void` | [`SetAuthoringData`](#setauthoringdata) | Copies tool source and rebuilds runtime query data. |
| `void` | [`RebuildRuntimeData`](#rebuildruntimedata) | Rebuilds cooked runtime data from authoring data. |

---

#### IsListedInSceneOutliner { #islistedinsceneoutliner }

`virtual` `const` `inline`

```cpp
virtual inline bool IsListedInSceneOutliner() const
```

---

#### GetAuthoringData { #getauthoringdata }

`const` `inline`

```cpp
inline const FComposableCameraMeshSurfaceAuthoringData & GetAuthoringData() const
```

---

#### SetAuthoringData { #setauthoringdata }

```cpp
void SetAuthoringData(
    const TArray< FComposableCameraMeshLayerDefinition > & InLayers,
    const FComposableCameraMeshSurfaceAuthoringData & InAuthoringData)
```

---

#### RebuildRuntimeData { #rebuildruntimedata }

```cpp
void RebuildRuntimeData()
```
