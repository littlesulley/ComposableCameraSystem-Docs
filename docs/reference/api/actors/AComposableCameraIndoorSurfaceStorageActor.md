# AComposableCameraIndoorSurfaceStorageActor { #acomposablecameraindoorsurfacestorageactor }

```cpp
#include <ComposableCameraIndoorSurfaceStorageActor.h>
```

> **Inherits:** `AActor`

Invisible, tool-owned Level data container. Users do not place or edit this actor directly. Its transform anchors all surface data to the owning Level or Level Instance.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| | [`AComposableCameraIndoorSurfaceStorageActor`](#acomposablecameraindoorsurfacestorageactor-1) | Constructor. |
| `void` | [`BeginPlay`](#beginplay) `virtual` | Registers the actor with the indoor world subsystem. |
| `void` | [`EndPlay`](#endplay) `virtual` | Unregisters the actor from the indoor world subsystem. |
| `const TArray< FComposableCameraIndoorLayerDefinition > &` | [`GetLayers`](#getlayers) `const` `inline` | Returns serialized layer definitions. |
| `const FComposableCameraIndoorSurfaceRuntimeData &` | [`GetRuntimeData`](#getruntimedata) `const` `inline` | Returns cooked query data. |
| `bool` | [`QueryLayer`](#querylayer) `const` | Queries the winning indoor layer below a world position. |

---

#### AComposableCameraIndoorSurfaceStorageActor { #acomposablecameraindoorsurfacestorageactor-1 }

```cpp
AComposableCameraIndoorSurfaceStorageActor()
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
inline const TArray< FComposableCameraIndoorLayerDefinition > & GetLayers() const
```

---

#### GetRuntimeData { #getruntimedata }

`const` `inline`

```cpp
inline const FComposableCameraIndoorSurfaceRuntimeData & GetRuntimeData() const
```

---

#### QueryLayer { #querylayer }

`const`

```cpp
bool QueryLayer(
    const FVector & WorldPosition,
    double MaxWorldDistance,
    double SameSurfaceTolerance,
    FComposableCameraIndoorLayerQueryResult & OutResult) const
```

### Editor-Only Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsListedInSceneOutliner`](#islistedinsceneoutliner) `virtual` `const` `inline` | Returns false so the tool-owned actor stays hidden. |
| `const FComposableCameraIndoorSurfaceAuthoringData &` | [`GetAuthoringData`](#getauthoringdata) `const` `inline` | Returns full-fidelity authoring data. |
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
inline const FComposableCameraIndoorSurfaceAuthoringData & GetAuthoringData() const
```

---

#### SetAuthoringData { #setauthoringdata }

```cpp
void SetAuthoringData(
    const TArray< FComposableCameraIndoorLayerDefinition > & InLayers,
    const FComposableCameraIndoorSurfaceAuthoringData & InAuthoringData)
```

---

#### RebuildRuntimeData { #rebuildruntimedata }

```cpp
void RebuildRuntimeData()
```
