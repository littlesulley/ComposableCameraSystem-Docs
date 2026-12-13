
# FActiveLayerState { #factivelayerstate }

```cpp
struct FActiveLayerState
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:86

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) > | [`StorageActor`](#storageactor)  |  |
| `FGuid` | [`LayerId`](#layerid-3)  |  |
| `FName` | [`LayerName`](#layername)  |  |
| TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile-1)  |  |
| TArray< TWeakObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) >, TInlineAllocator< 4 > > | [`ModifierInstances`](#modifierinstances)  |  |
| `FName` | [`OwnedCameraContextName`](#ownedcameracontextname)  | One temporary Context per active Camera-bearing Layer. |
| TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > | [`ActionInstance`](#actioninstance)  |  |
| TWeakObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) > | [`PatchManager`](#patchmanager-1)  |  |
| TObjectPtr< [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) > | [`PatchHandle`](#patchhandle)  | Manually GC-tracked by AddReferencedObjects; the Patch instance owns only a weak handle. |
| `bool` | [`bPatchFinishedNaturally`](#bpatchfinishednaturally)  | Latched true only when a finite Patch finishes naturally (not via Director teardown DestroyAll). |

---

#### StorageActor { #storageactor }

```cpp
TWeakObjectPtr< AComposableCameraMeshSurfaceStorageActor > StorageActor
```

Type: TWeakObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:88

---

#### LayerId { #layerid-3 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:89

---

#### LayerName { #layername }

```cpp
FName LayerName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:90

---

#### Profile { #profile-1 }

```cpp
TWeakObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:91

---

#### ModifierInstances { #modifierinstances }

```cpp
TArray< TWeakObjectPtr< UComposableCameraNodeModifierDataAsset >, TInlineAllocator< 4 > > ModifierInstances
```

Type: TArray< TWeakObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) >, TInlineAllocator< 4 > >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:92

---

#### OwnedCameraContextName { #ownedcameracontextname }

```cpp
FName OwnedCameraContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:94

One temporary Context per active Camera-bearing Layer.

---

#### ActionInstance { #actioninstance }

```cpp
TWeakObjectPtr< UComposableCameraActionBase > ActionInstance
```

Type: TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:95

---

#### PatchManager { #patchmanager-1 }

```cpp
TWeakObjectPtr< UComposableCameraPatchManager > PatchManager
```

Type: TWeakObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:96

---

#### PatchHandle { #patchhandle }

```cpp
TObjectPtr< UComposableCameraPatchHandle > PatchHandle = nullptr
```

Type: TObjectPtr< [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:98

Manually GC-tracked by AddReferencedObjects; the Patch instance owns only a weak handle.

---

#### bPatchFinishedNaturally { #bpatchfinishednaturally }

```cpp
bool bPatchFinishedNaturally = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:100

Latched true only when a finite Patch finishes naturally (not via Director teardown DestroyAll).

## FActiveLayerState { #factivelayerstate }

```cpp
struct FActiveLayerState
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:86

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) > | [`StorageActor`](#storageactor)  |  |
| `FGuid` | [`LayerId`](#layerid-3)  |  |
| `FName` | [`LayerName`](#layername)  |  |
| TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile-1)  |  |
| TArray< TWeakObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) >, TInlineAllocator< 4 > > | [`ModifierInstances`](#modifierinstances)  |  |
| `FName` | [`OwnedCameraContextName`](#ownedcameracontextname)  | One temporary Context per active Camera-bearing Layer. |
| TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > | [`ActionInstance`](#actioninstance)  |  |
| TWeakObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) > | [`PatchManager`](#patchmanager-1)  |  |
| TObjectPtr< [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) > | [`PatchHandle`](#patchhandle)  | Manually GC-tracked by AddReferencedObjects; the Patch instance owns only a weak handle. |
| `bool` | [`bPatchFinishedNaturally`](#bpatchfinishednaturally)  | Latched true only when a finite Patch finishes naturally (not via Director teardown DestroyAll). |

---

#### StorageActor { #storageactor }

```cpp
TWeakObjectPtr< AComposableCameraMeshSurfaceStorageActor > StorageActor
```

Type: TWeakObjectPtr< [`AComposableCameraMeshSurfaceStorageActor`](../actors/AComposableCameraMeshSurfaceStorageActor.md#acomposablecamerameshsurfacestorageactor) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:88

---

#### LayerId { #layerid-3 }

```cpp
FGuid LayerId
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:89

---

#### LayerName { #layername }

```cpp
FName LayerName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:90

---

#### Profile { #profile-1 }

```cpp
TWeakObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:91

---

#### ModifierInstances { #modifierinstances }

```cpp
TArray< TWeakObjectPtr< UComposableCameraNodeModifierDataAsset >, TInlineAllocator< 4 > > ModifierInstances
```

Type: TArray< TWeakObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) >, TInlineAllocator< 4 > >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:92

---

#### OwnedCameraContextName { #ownedcameracontextname }

```cpp
FName OwnedCameraContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:94

One temporary Context per active Camera-bearing Layer.

---

#### ActionInstance { #actioninstance }

```cpp
TWeakObjectPtr< UComposableCameraActionBase > ActionInstance
```

Type: TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:95

---

#### PatchManager { #patchmanager-1 }

```cpp
TWeakObjectPtr< UComposableCameraPatchManager > PatchManager
```

Type: TWeakObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:96

---

#### PatchHandle { #patchhandle }

```cpp
TObjectPtr< UComposableCameraPatchHandle > PatchHandle = nullptr
```

Type: TObjectPtr< [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:98

Manually GC-tracked by AddReferencedObjects; the Patch instance owns only a weak handle.

---

#### bPatchFinishedNaturally { #bpatchfinishednaturally }

```cpp
bool bPatchFinishedNaturally = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:100

Latched true only when a finite Patch finishes naturally (not via Director teardown DestroyAll).
