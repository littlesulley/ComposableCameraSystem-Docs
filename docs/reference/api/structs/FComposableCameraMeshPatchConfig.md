
# FComposableCameraMeshPatchConfig { #fcomposablecamerameshpatchconfig }

```cpp
#include <ComposableCameraMeshProfile.h>
```

```cpp
struct FComposableCameraMeshPatchConfig
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:77

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSoftObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) > | [`PatchAsset`](#patchasset)  |  |
| [`FComposableCameraPatchActivateParams`](FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams) | [`ActivationParams`](#activationparams)  |  |
| `bool` | [`bContextScoped`](#bcontextscoped)  | When false (default), attaches to PCM's GlobalPatchManager so overlapping temporary CameraType layers do not suspend or destroy this Patch. When true, attaches to the active context's Director PatchManager at entry time. |
| [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) | [`Parameters`](#parameters)  |  |

---

#### PatchAsset { #patchasset }

```cpp
TSoftObjectPtr< UComposableCameraPatchTypeAsset > PatchAsset
```

Type: TSoftObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:82

---

#### ActivationParams { #activationparams }

```cpp
FComposableCameraPatchActivateParams ActivationParams
```

Type: [`FComposableCameraPatchActivateParams`](FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:85

---

#### bContextScoped { #bcontextscoped }

```cpp
bool bContextScoped = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:89

When false (default), attaches to PCM's GlobalPatchManager so overlapping temporary CameraType layers do not suspend or destroy this Patch. When true, attaches to the active context's Director PatchManager at entry time.

---

#### Parameters { #parameters }

```cpp
FComposableCameraExposedParameterValues Parameters
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:92

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`BuildParameterBlock`](#buildparameterblock) `const` |  |

---

#### BuildParameterBlock { #buildparameterblock }

`const`

```cpp
void BuildParameterBlock(const UComposableCameraPatchTypeAsset & Asset, FComposableCameraParameterBlock & OutParameters) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:94
