
# FComposableCameraMeshActionConfig { #fcomposablecamerameshactionconfig }

```cpp
#include <ComposableCameraMeshProfile.h>
```

```cpp
struct FComposableCameraMeshActionConfig
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:53

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSoftObjectPtr< [`UComposableCameraActionTypeAsset`](../data-assets/UComposableCameraActionTypeAsset.md#ucomposablecameraactiontypeasset) > | [`ActionAsset`](#actionasset)  |  |
| `bool` | [`bOnlyForCurrentCamera`](#bonlyforcurrentcamera-1)  |  |
| [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) | [`Parameters`](#parameters-1)  |  |
| TMap< FName, [`FComposableCameraMeshParameterBinding`](FComposableCameraMeshParameterBinding.md#fcomposablecamerameshparameterbinding) > | [`Bindings`](#bindings)  | Typed runtime bindings. Edited through the generated parameter rows. |

---

#### ActionAsset { #actionasset }

```cpp
TSoftObjectPtr< UComposableCameraActionTypeAsset > ActionAsset
```

Type: TSoftObjectPtr< [`UComposableCameraActionTypeAsset`](../data-assets/UComposableCameraActionTypeAsset.md#ucomposablecameraactiontypeasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:58

---

#### bOnlyForCurrentCamera { #bonlyforcurrentcamera-1 }

```cpp
bool bOnlyForCurrentCamera = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:61

---

#### Parameters { #parameters-1 }

```cpp
FComposableCameraExposedParameterValues Parameters
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:64

---

#### Bindings { #bindings }

```cpp
TMap< FName, FComposableCameraMeshParameterBinding > Bindings
```

Type: TMap< FName, [`FComposableCameraMeshParameterBinding`](FComposableCameraMeshParameterBinding.md#fcomposablecamerameshparameterbinding) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:68

Typed runtime bindings. Edited through the generated parameter rows.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`BuildParameterBlock`](#buildparameterblock-1) `const` |  |

---

#### BuildParameterBlock { #buildparameterblock-1 }

`const`

```cpp
void BuildParameterBlock(const UComposableCameraActionTypeAsset & Asset, APlayerController * PlayerController, AComposableCameraPlayerCameraManager * CameraManager, AComposableCameraMeshSurfaceStorageActor * StorageActor, FComposableCameraParameterBlock & OutParameters) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:70
