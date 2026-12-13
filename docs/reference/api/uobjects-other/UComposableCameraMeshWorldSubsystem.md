
# UComposableCameraMeshWorldSubsystem { #ucomposablecamerameshworldsubsystem }

```cpp
#include <ComposableCameraMeshWorldSubsystem.h>
```

```cpp
class UComposableCameraMeshWorldSubsystem
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:24

> **Inherits:** `UWorldSubsystem`

Explicit surface queries and caller-driven Profile reconciliation. Never polls players or Pawns.

### Friends

| Name | Description |
|------|-------------|
| [`FCCSReviewMeshReentryTest`](#fccsreviewmeshreentrytest)  |  |
| [`FComposableCameraMeshProfileDispatchTest`](#fcomposablecamerameshprofiledispatchtest)  |  |
| [`FComposableCameraMeshProfilePreloadTest`](#fcomposablecamerameshprofilepreloadtest)  |  |
| [`FComposableCameraMeshManualUpdateTest`](#fcomposablecamerameshmanualupdatetest)  |  |

---

#### FCCSReviewMeshReentryTest { #fccsreviewmeshreentrytest }

```cpp
friend class FCCSReviewMeshReentryTest
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:73

---

#### FComposableCameraMeshProfileDispatchTest { #fcomposablecamerameshprofiledispatchtest }

```cpp
friend class FComposableCameraMeshProfileDispatchTest
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:74

---

#### FComposableCameraMeshProfilePreloadTest { #fcomposablecamerameshprofilepreloadtest }

```cpp
friend class FComposableCameraMeshProfilePreloadTest
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:75

---

#### FComposableCameraMeshManualUpdateTest { #fcomposablecamerameshmanualupdatetest }

```cpp
friend class FComposableCameraMeshManualUpdateTest
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:76

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Initialize`](#initialize-7) `virtual` `override` |  |
| `void` | [`Deinitialize`](#deinitialize) `virtual` `override` |  |
| `void` | [`RegisterStorageActor`](#registerstorageactor)  |  |
| `void` | [`UnregisterStorageActor`](#unregisterstorageactor)  |  |
| `bool` | [`QueryMeshLayer`](#querymeshlayer) `const` | Read-only query. Returns the top Layer matching the caller's valid blocking GroundHit. Never discovers ground or reads a Pawn. |
| `bool` | [`QueryMeshLayers`](#querymeshlayers) `const` | Read-only query at GroundHit.ImpactPoint XY. Returns enabled Layers within SurfaceTolerance of ground, top row first. |
| `bool` | [`QueryMeshLayersInline`](#querymeshlayersinline) `const` | C++ query with inline result storage for repeated business-side calls. |
| `bool` | [`UpdateMeshLayers`](#updatemeshlayers)  | Query the supplied ground and reconcile one local player. Invalid/missed ground also exits previous Layers. Retry on later calls while assets load. Calls made during effect callbacks retain their request order and apply after the current mutation; the return value still reports geometric membership. |
| `void` | [`ClearMeshLayers`](#clearmeshlayers)  | Stop using Mesh Layers for this player. Removes only effects owned by this subsystem. Reentrant effect-callback calls are applied after the current mutation. |

---

#### Initialize { #initialize-7 }

`virtual` `override`

```cpp
virtual void Initialize(FSubsystemCollectionBase & Collection) override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:30

---

#### Deinitialize { #deinitialize }

`virtual` `override`

```cpp
virtual void Deinitialize() override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:31

---

#### RegisterStorageActor { #registerstorageactor }

```cpp
void RegisterStorageActor(AComposableCameraMeshSurfaceStorageActor * StorageActor)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:33

---

#### UnregisterStorageActor { #unregisterstorageactor }

```cpp
void UnregisterStorageActor(AComposableCameraMeshSurfaceStorageActor * StorageActor)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:34

---

#### QueryMeshLayer { #querymeshlayer }

`const`

```cpp
bool QueryMeshLayer(const FHitResult & GroundHit, const FComposableCameraMeshGroundQueryParams & QueryParams, FComposableCameraMeshLayerQueryResult & OutResult) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:38

Read-only query. Returns the top Layer matching the caller's valid blocking GroundHit. Never discovers ground or reads a Pawn.

---

#### QueryMeshLayers { #querymeshlayers }

`const`

```cpp
bool QueryMeshLayers(const FHitResult & GroundHit, const FComposableCameraMeshGroundQueryParams & QueryParams, TArray< FComposableCameraMeshLayerQueryResult > & OutResults) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:45

Read-only query at GroundHit.ImpactPoint XY. Returns enabled Layers within SurfaceTolerance of ground, top row first.

---

#### QueryMeshLayersInline { #querymeshlayersinline }

`const`

```cpp
bool QueryMeshLayersInline(const FHitResult & GroundHit, const FComposableCameraMeshGroundQueryParams & QueryParams, FComposableCameraMeshLayerQueryResults & OutResults) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:51

C++ query with inline result storage for repeated business-side calls.

---

#### UpdateMeshLayers { #updatemeshlayers }

```cpp
bool UpdateMeshLayers(APlayerController * PlayerController, const FHitResult & GroundHit, const FComposableCameraMeshGroundQueryParams & QueryParams)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:59

Query the supplied ground and reconcile one local player. Invalid/missed ground also exits previous Layers. Retry on later calls while assets load. Calls made during effect callbacks retain their request order and apply after the current mutation; the return value still reports geometric membership.

---

#### ClearMeshLayers { #clearmeshlayers }

```cpp
void ClearMeshLayers(APlayerController * PlayerController)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:67

Stop using Mesh Layers for this player. Removes only effects owned by this subsystem. Reentrant effect-callback calls are applied after the current mutation.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-16) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-16 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:29

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`DoesSupportWorldType`](#doessupportworldtype) `virtual` `const` `override` |  |

---

#### DoesSupportWorldType { #doessupportworldtype }

`virtual` `const` `override`

```cpp
virtual bool DoesSupportWorldType(const EWorldType::Type WorldType) const override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:70

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< TWeakObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) > > | [`StorageActors`](#storageactors)  |  |
| `TArray< FPlayerLayerState >` | [`PlayerStates`](#playerstates)  |  |
| `TArray< FProfilePreloadState >` | [`ProfilePreloads`](#profilepreloads)  |  |
| `TArray< FMutationRequest >` | [`PendingMutations`](#pendingmutations)  |  |
| `bool` | [`bProcessingMutation`](#bprocessingmutation)  |  |
| `bool` | [`bDeinitialized`](#bdeinitialized)  |  |

---

#### StorageActors { #storageactors }

```cpp
TArray< TWeakObjectPtr< AComposableCameraMeshSurfaceStorageActor > > StorageActors
```

Type: TArray< TWeakObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) > >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:145

---

#### PlayerStates { #playerstates }

```cpp
TArray< FPlayerLayerState > PlayerStates
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:146

---

#### ProfilePreloads { #profilepreloads }

```cpp
TArray< FProfilePreloadState > ProfilePreloads
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:147

---

#### PendingMutations { #pendingmutations }

```cpp
TArray< FMutationRequest > PendingMutations
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:170

---

#### bProcessingMutation { #bprocessingmutation }

```cpp
bool bProcessingMutation = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:171

---

#### bDeinitialized { #bdeinitialized }

```cpp
bool bDeinitialized = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:172

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnPlayerOwnerEndPlay`](#onplayerownerendplay)  |  |
| `void` | [`UnbindPlayerOwners`](#unbindplayerowners)  |  |
| `void` | [`UpdatePlayerLayers`](#updateplayerlayers)  |  |
| `void` | [`EnterLayer`](#enterlayer)  |  |
| `void` | [`ExitLayer`](#exitlayer)  |  |
| `void` | [`RemoveStateEffects`](#removestateeffects)  |  |
| [`UComposableCameraPatchManager`](UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) * | [`ResolveContextScopedPatchManager`](#resolvecontextscopedpatchmanager) `const` |  |
| `bool` | [`QueryMeshLayersWithHysteresis`](#querymeshlayerswithhysteresis) `const` |  |
| `FProfilePreloadState &` | [`EnsureProfilePreload`](#ensureprofilepreload)  |  |
| `bool` | [`AreProfileAssetsReady`](#areprofileassetsready)  |  |
| `void` | [`RefreshProfilePreloads`](#refreshprofilepreloads)  |  |
| `bool` | [`SubmitMutation`](#submitmutation)  |  |
| `bool` | [`ExecuteMutation`](#executemutation)  |  |
| `bool` | [`UpdateMeshLayersInternal`](#updatemeshlayersinternal)  |  |
| `void` | [`ClearMeshLayersInternal`](#clearmeshlayersinternal)  |  |
| `void` | [`RegisterStorageActorInternal`](#registerstorageactorinternal)  |  |
| `void` | [`UnregisterStorageActorInternal`](#unregisterstorageactorinternal)  |  |
| `void` | [`OnPlayerOwnerEndPlayInternal`](#onplayerownerendplayinternal)  |  |
| `void` | [`DeinitializeInternal`](#deinitializeinternal)  |  |

---

#### OnPlayerOwnerEndPlay { #onplayerownerendplay }

```cpp
void OnPlayerOwnerEndPlay(AActor * Actor, EEndPlayReason::Type EndPlayReason)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:112

---

#### UnbindPlayerOwners { #unbindplayerowners }

```cpp
void UnbindPlayerOwners(FPlayerLayerState & State)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:113

---

#### UpdatePlayerLayers { #updateplayerlayers }

```cpp
void UpdatePlayerLayers(FPlayerLayerState & State, APlayerController * PlayerController, AComposableCameraPlayerCameraManager * CameraManager, TConstArrayView< FComposableCameraMeshLayerQueryResult > CurrentLayers)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:115

---

#### EnterLayer { #enterlayer }

```cpp
void EnterLayer(FPlayerLayerState & State, AComposableCameraPlayerCameraManager * CameraManager, const FComposableCameraMeshLayerQueryResult & Layer, int32 InsertActiveIndex = INDEX_NONE, FName InsertBelowCameraContextName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:121

---

#### ExitLayer { #exitlayer }

```cpp
void ExitLayer(FActiveLayerState & LayerState, AComposableCameraPlayerCameraManager * CameraManager)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:128

---

#### RemoveStateEffects { #removestateeffects }

```cpp
void RemoveStateEffects(FPlayerLayerState & State)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:132

---

#### ResolveContextScopedPatchManager { #resolvecontextscopedpatchmanager }

`const`

```cpp
UComposableCameraPatchManager * ResolveContextScopedPatchManager(const FPlayerLayerState & State, const AComposableCameraPlayerCameraManager * CameraManager) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:133

---

#### QueryMeshLayersWithHysteresis { #querymeshlayerswithhysteresis }

`const`

```cpp
bool QueryMeshLayersWithHysteresis(const FHitResult & GroundHit, const FComposableCameraMeshGroundQueryParams & QueryParams, const FPlayerLayerState * ExistingState, FComposableCameraMeshLayerQueryResults & OutResults) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:136

---

#### EnsureProfilePreload { #ensureprofilepreload }

```cpp
FProfilePreloadState & EnsureProfilePreload(UComposableCameraMeshProfile * Profile)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:141

---

#### AreProfileAssetsReady { #areprofileassetsready }

```cpp
bool AreProfileAssetsReady(UComposableCameraMeshProfile * Profile)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:142

---

#### RefreshProfilePreloads { #refreshprofilepreloads }

```cpp
void RefreshProfilePreloads()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:143

---

#### SubmitMutation { #submitmutation }

```cpp
bool SubmitMutation(const FMutationRequest & Request)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:161

---

#### ExecuteMutation { #executemutation }

```cpp
bool ExecuteMutation(const FMutationRequest & Request)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:162

---

#### UpdateMeshLayersInternal { #updatemeshlayersinternal }

```cpp
bool UpdateMeshLayersInternal(APlayerController * PlayerController, const FHitResult & GroundHit, const FComposableCameraMeshGroundQueryParams & QueryParams)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:163

---

#### ClearMeshLayersInternal { #clearmeshlayersinternal }

```cpp
void ClearMeshLayersInternal(TWeakObjectPtr< APlayerController > Owner)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:165

---

#### RegisterStorageActorInternal { #registerstorageactorinternal }

```cpp
void RegisterStorageActorInternal(AComposableCameraMeshSurfaceStorageActor * StorageActor)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:166

---

#### UnregisterStorageActorInternal { #unregisterstorageactorinternal }

```cpp
void UnregisterStorageActorInternal(TWeakObjectPtr< AActor > RemovedStorage)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:167

---

#### OnPlayerOwnerEndPlayInternal { #onplayerownerendplayinternal }

```cpp
void OnPlayerOwnerEndPlayInternal(TWeakObjectPtr< AActor > Owner)
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:168

---

#### DeinitializeInternal { #deinitializeinternal }

```cpp
void DeinitializeInternal()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:169
