# UComposableCameraMeshWorldSubsystem { #ucomposablecamerameshworldsubsystem }

```cpp
#include <ComposableCameraMeshWorldSubsystem.h>
```

> **Inherits:** `UTickableWorldSubsystem`

Queries loaded mesh surface documents and applies their modifier profiles to local player camera managers.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Initialize`](#initialize) `virtual` | Initializes subsystem state. |
| `void` | [`Deinitialize`](#deinitialize) `virtual` | Removes subsystem state. |
| `void` | [`Tick`](#tick) `virtual` | Updates local player mesh profile state. |
| `TStatId` | [`GetStatId`](#getstatid) `virtual` `const` | Tick stat id. |
| `void` | [`RegisterStorageActor`](#registerstorageactor) | Registers a loaded mesh storage actor. |
| `void` | [`UnregisterStorageActor`](#unregisterstorageactor) | Removes a storage actor. |
| `bool` | [`QueryMeshLayer`](#querymeshlayer) `const` | Blueprint-callable diagnostic query for the winning mesh layer. |

---

#### Initialize { #initialize }

`virtual`

```cpp
virtual void Initialize(FSubsystemCollectionBase & Collection)
```

---

#### Deinitialize { #deinitialize }

`virtual`

```cpp
virtual void Deinitialize()
```

---

#### Tick { #tick }

`virtual`

```cpp
virtual void Tick(float DeltaTime)
```

---

#### GetStatId { #getstatid }

`virtual` `const`

```cpp
virtual TStatId GetStatId() const
```

---

#### RegisterStorageActor { #registerstorageactor }

```cpp
void RegisterStorageActor(AComposableCameraMeshSurfaceStorageActor * StorageActor)
```

---

#### UnregisterStorageActor { #unregisterstorageactor }

```cpp
void UnregisterStorageActor(AComposableCameraMeshSurfaceStorageActor * StorageActor)
```

---

#### QueryMeshLayer { #querymeshlayer }

`const`

```cpp
bool QueryMeshLayer(
    const FVector & WorldPosition,
    FComposableCameraMeshLayerQueryResult & OutResult,
    double MaxQueryDistance = 300.0,
    double SameSurfaceTolerance = 5.0) const
```

Returns the nearest compatible surface below `WorldPosition`, resolving layers at nearly the same ray distance by priority.
