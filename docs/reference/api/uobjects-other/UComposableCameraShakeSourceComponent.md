
# UComposableCameraShakeSourceComponent { #ucomposablecamerashakesourcecomponent }

```cpp
#include <ComposableCameraShakeSourceComponent.h>
```

```cpp
class UComposableCameraShakeSourceComponent
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:42

> **Inherits:** `USceneComponent`

Spatial camera shake emitter component that triggers distance-attenuated Camera Patches across local ComposableCameraPlayerCameraManagers from its world transform.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraShakeSourceConfig`](../structs/FComposableCameraShakeSourceConfig.md#fcomposablecamerashakesourceconfig) | [`ShakeConfig`](#shakeconfig)  | Patch asset, envelope/scale overrides, and typed parameter overrides. |
| `float` | [`InnerRadius`](#innerradius-1)  | Distance (cm) within which the shake plays at full 100% scale. |
| `float` | [`OuterRadius`](#outerradius-1)  | Distance (cm) beyond which the shake falls off to 0% and is skipped completely. |
| `float` | [`Falloff`](#falloff-1)  | Exponent shaping radial attenuation between InnerRadius and OuterRadius (1.0 = linear, 2.0 = quadratic). |
| `bool` | [`bOrientTowardsEpicenter`](#borienttowardsepicenter-1)  | When true, overrides Noise/Kick PlaySpace with the world rotation pointing from this component's epicenter toward each player's camera. |
| `bool` | [`bAutoStart`](#bautostart)  | Automatically invoke [StartCameraShake()](#startcamerashake) on BeginPlay. |

---

#### ShakeConfig { #shakeconfig }

```cpp
FComposableCameraShakeSourceConfig ShakeConfig
```

Type: [`FComposableCameraShakeSourceConfig`](../structs/FComposableCameraShakeSourceConfig.md#fcomposablecamerashakesourceconfig)

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:73

Patch asset, envelope/scale overrides, and typed parameter overrides.

---

#### InnerRadius { #innerradius-1 }

```cpp
float InnerRadius = 100.0f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:77

Distance (cm) within which the shake plays at full 100% scale.

---

#### OuterRadius { #outerradius-1 }

```cpp
float OuterRadius = 1000.0f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:81

Distance (cm) beyond which the shake falls off to 0% and is skipped completely.

---

#### Falloff { #falloff-1 }

```cpp
float Falloff = 1.0f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:85

Exponent shaping radial attenuation between InnerRadius and OuterRadius (1.0 = linear, 2.0 = quadratic).

---

#### bOrientTowardsEpicenter { #borienttowardsepicenter-1 }

```cpp
bool bOrientTowardsEpicenter = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:89

When true, overrides Noise/Kick PlaySpace with the world rotation pointing from this component's epicenter toward each player's camera.

---

#### bAutoStart { #bautostart }

```cpp
bool bAutoStart = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:93

Automatically invoke [StartCameraShake()](#startcamerashake) on BeginPlay.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraShakeSourceComponent`](#ucomposablecamerashakesourcecomponent-1)  |  |
| `void` | [`BeginPlay`](#beginplay-3) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-3) `virtual` `override` |  |
| `int32` | [`StartCameraShake`](#startcamerashake)  | Trigger the configured spatial Camera Patch across all local players within OuterRadius. |
| `int32` | [`StartCameraPatchShake`](#startcamerapatchshake)  | Trigger an explicit PatchAsset from this component's world location using this component's radial attenuation settings. |
| `void` | [`StopAllCameraShakes`](#stopallcamerashakes)  | Stop all active Patch instances previously started by this component (bImmediate = true cuts with 0s exit, false uses authored ExitDuration). |
| `float` | [`ComputeAttenuationFactor`](#computeattenuationfactor) `const` | Compute the radial distance attenuation factor [0..1] for a listener at Location. |

---

#### UComposableCameraShakeSourceComponent { #ucomposablecamerashakesourcecomponent-1 }

```cpp
UComposableCameraShakeSourceComponent()
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:47

---

#### BeginPlay { #beginplay-3 }

`virtual` `override`

```cpp
virtual void BeginPlay() override
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:49

---

#### EndPlay { #endplay-3 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:50

---

#### StartCameraShake { #startcamerashake }

```cpp
int32 StartCameraShake(float ScaleMultiplier = 1.0f)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:54

Trigger the configured spatial Camera Patch across all local players within OuterRadius.

---

#### StartCameraPatchShake { #startcamerapatchshake }

```cpp
int32 StartCameraPatchShake(UComposableCameraPatchTypeAsset * InPatchAsset, float ScaleMultiplier = 1.0f)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:58

Trigger an explicit PatchAsset from this component's world location using this component's radial attenuation settings.

---

#### StopAllCameraShakes { #stopallcamerashakes }

```cpp
void StopAllCameraShakes(bool bImmediate = false)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:64

Stop all active Patch instances previously started by this component (bImmediate = true cuts with 0s exit, false uses authored ExitDuration).

---

#### ComputeAttenuationFactor { #computeattenuationfactor }

`const`

```cpp
float ComputeAttenuationFactor(const FVector & Location) const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:68

Compute the radial distance attenuation factor [0..1] for a listener at Location.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< TObjectPtr< [`UComposableCameraPatchHandle`](UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) > > | [`ActiveHandles`](#activehandles)  |  |

---

#### ActiveHandles { #activehandles }

```cpp
TArray< TObjectPtr< UComposableCameraPatchHandle > > ActiveHandles
```

Type: TArray< TObjectPtr< [`UComposableCameraPatchHandle`](UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) > >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:105

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`TriggerInternal`](#triggerinternal)  |  |
| `void` | [`PruneExpiredHandles`](#pruneexpiredhandles)  |  |

---

#### TriggerInternal { #triggerinternal }

```cpp
int32 TriggerInternal(UComposableCameraPatchTypeAsset * AssetToPlay, const FComposableCameraPatchActivateParams & BaseParams, const FComposableCameraExposedParameterValues * Overrides, float ScaleMultiplier)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:96

---

#### PruneExpiredHandles { #pruneexpiredhandles }

```cpp
void PruneExpiredHandles()
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraShakeSourceComponent.h:102
