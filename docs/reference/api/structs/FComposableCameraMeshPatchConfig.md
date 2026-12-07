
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

#### Parameters { #parameters }

```cpp
FComposableCameraExposedParameterValues Parameters
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:88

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

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:90
