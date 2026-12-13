
# FPlayerLayerState { #fplayerlayerstate }

```cpp
struct FPlayerLayerState
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:103

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TWeakObjectPtr< APlayerController >` | [`PlayerController`](#playercontroller)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`CameraManager`](#cameramanager-1)  |  |
| `TArray< FActiveLayerState, TInlineAllocator< 16 > >` | [`ActiveLayers`](#activelayers)  | Ordered lowest-priority (0) to highest-priority (Last()). Highest Camera-bearing entry owns the top temporary Context. |

---

#### PlayerController { #playercontroller }

```cpp
TWeakObjectPtr< APlayerController > PlayerController
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:105

---

#### CameraManager { #cameramanager-1 }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > CameraManager
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:106

---

#### ActiveLayers { #activelayers }

```cpp
TArray< FActiveLayerState, TInlineAllocator< 16 > > ActiveLayers
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:108

Ordered lowest-priority (0) to highest-priority (Last()). Highest Camera-bearing entry owns the top temporary Context.

## FPlayerLayerState { #fplayerlayerstate }

```cpp
struct FPlayerLayerState
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:103

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TWeakObjectPtr< APlayerController >` | [`PlayerController`](#playercontroller)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`CameraManager`](#cameramanager-1)  |  |
| `TArray< FActiveLayerState, TInlineAllocator< 16 > >` | [`ActiveLayers`](#activelayers)  | Ordered lowest-priority (0) to highest-priority (Last()). Highest Camera-bearing entry owns the top temporary Context. |

---

#### PlayerController { #playercontroller }

```cpp
TWeakObjectPtr< APlayerController > PlayerController
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:105

---

#### CameraManager { #cameramanager-1 }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > CameraManager
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:106

---

#### ActiveLayers { #activelayers }

```cpp
TArray< FActiveLayerState, TInlineAllocator< 16 > > ActiveLayers
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshWorldSubsystem.h:108

Ordered lowest-priority (0) to highest-priority (Last()). Highest Camera-bearing entry owns the top temporary Context.
