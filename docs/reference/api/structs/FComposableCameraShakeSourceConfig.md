
# FComposableCameraShakeSourceConfig { #fcomposablecamerashakesourceconfig }

```cpp
#include <ComposableCameraShakeSourceComponent.h>
```

```cpp
struct FComposableCameraShakeSourceConfig
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:19

Authored Patch configuration block on [UComposableCameraShakeSourceComponent](../uobjects-other/UComposableCameraShakeSourceComponent.md#ucomposablecamerashakesourcecomponent). Wrapped in a USTRUCT so FComposableCameraParameterTableRowCustomization resolves the sibling PatchAsset handle cleanly.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) > | [`PatchAsset`](#patchasset-1)  | The Camera Patch asset (containing Perlin / Wave / DirectionalKick / PostProcess nodes) to play. |
| [`FComposableCameraPatchActivateParams`](FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams) | [`ActivationParams`](#activationparams-3)  | Optional envelope, layer, scale, and single-instance policy overrides. |
| [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) | [`ParameterOverrides`](#parameteroverrides-1)  | Typed exposed-parameter and exposed-variable overrides for PatchAsset. |

---

#### PatchAsset { #patchasset-1 }

```cpp
TObjectPtr< UComposableCameraPatchTypeAsset > PatchAsset = nullptr
```

Type: TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:25

The Camera Patch asset (containing Perlin / Wave / DirectionalKick / PostProcess nodes) to play.

---

#### ActivationParams { #activationparams-3 }

```cpp
FComposableCameraPatchActivateParams ActivationParams
```

Type: [`FComposableCameraPatchActivateParams`](FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams)

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:29

Optional envelope, layer, scale, and single-instance policy overrides.

---

#### ParameterOverrides { #parameteroverrides-1 }

```cpp
FComposableCameraExposedParameterValues ParameterOverrides
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:33

Typed exposed-parameter and exposed-variable overrides for PatchAsset.
