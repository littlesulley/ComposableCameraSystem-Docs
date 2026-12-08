
# FProfilePreloadState { #fprofilepreloadstate }

```cpp
struct FProfilePreloadState
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:77

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile)  |  |
| `TArray< FSoftObjectPath, TInlineAllocator< 3 > >` | [`AssetPaths`](#assetpaths)  |  |
| `TArray< TObjectPtr< UObject >, TInlineAllocator< 3 > >` | [`LoadedAssets`](#loadedassets)  | Manual GC mirror also covers already-loaded transient test/PIE assets. |
| `TSharedPtr< FStreamableHandle >` | [`Handle`](#handle)  |  |
| `bool` | [`bResolved`](#bresolved)  |  |

---

#### Profile { #profile }

```cpp
TWeakObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:79

---

#### AssetPaths { #assetpaths }

```cpp
TArray< FSoftObjectPath, TInlineAllocator< 3 > > AssetPaths
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:80

---

#### LoadedAssets { #loadedassets }

```cpp
TArray< TObjectPtr< UObject >, TInlineAllocator< 3 > > LoadedAssets
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:82

Manual GC mirror also covers already-loaded transient test/PIE assets.

---

#### Handle { #handle }

```cpp
TSharedPtr< FStreamableHandle > Handle
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:83

---

#### bResolved { #bresolved }

```cpp
bool bResolved = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:84

## FProfilePreloadState { #fprofilepreloadstate }

```cpp
struct FProfilePreloadState
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:77

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) > | [`Profile`](#profile)  |  |
| `TArray< FSoftObjectPath, TInlineAllocator< 3 > >` | [`AssetPaths`](#assetpaths)  |  |
| `TArray< TObjectPtr< UObject >, TInlineAllocator< 3 > >` | [`LoadedAssets`](#loadedassets)  | Manual GC mirror also covers already-loaded transient test/PIE assets. |
| `TSharedPtr< FStreamableHandle >` | [`Handle`](#handle)  |  |
| `bool` | [`bResolved`](#bresolved)  |  |

---

#### Profile { #profile }

```cpp
TWeakObjectPtr< UComposableCameraMeshProfile > Profile
```

Type: TWeakObjectPtr< [`UComposableCameraMeshProfile`](../uobjects-other/UComposableCameraMeshProfile.md#ucomposablecamerameshprofile) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:79

---

#### AssetPaths { #assetpaths }

```cpp
TArray< FSoftObjectPath, TInlineAllocator< 3 > > AssetPaths
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:80

---

#### LoadedAssets { #loadedassets }

```cpp
TArray< TObjectPtr< UObject >, TInlineAllocator< 3 > > LoadedAssets
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:82

Manual GC mirror also covers already-loaded transient test/PIE assets.

---

#### Handle { #handle }

```cpp
TSharedPtr< FStreamableHandle > Handle
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:83

---

#### bResolved { #bresolved }

```cpp
bool bResolved = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:84
