
# FComposableCameraPatchActivateParams { #fcomposablecamerapatchactivateparams }

```cpp
#include <ComposableCameraPatchTypes.h>
```

```cpp
struct FComposableCameraPatchActivateParams
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:137

Caller-provided activation parameters for AddPatch.

The `bOverride*` flags select which caller values replace the asset defaults. For example, `bOverrideEnterDuration = true` with `EnterDuration = 0` enters immediately. Clear the flag to use the asset's duration.

In Details, use the checkbox beside each value. On a Blueprint Make Struct node, use **Details → Pin Options → As pin**. The eye icon changes visibility without changing the override.

[`bExpireOnCameraChange`](#bexpireoncamerachange-2) and [`Scale`](#scale-1) take their per-call values directly. Supply exposed parameters and variables separately through [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bOverrideEnterDuration`](#boverrideenterduration)  | When true, EnterDuration overrides the asset's DefaultEnterDuration. |
| `float` | [`EnterDuration`](#enterduration-2)  |  |
| `bool` | [`bOverrideExitDuration`](#boverrideexitduration)  | When true, ExitDuration overrides the asset's DefaultExitDuration. |
| `float` | [`ExitDuration`](#exitduration-2)  |  |
| `bool` | [`bOverrideExpirationType`](#boverrideexpirationtype)  | When true, ExpirationType overrides the asset's DefaultExpirationType. |
| `uint8` | [`ExpirationType`](#expirationtype-3)  |  |
| `bool` | [`bOverrideDuration`](#boverrideduration)  | When true, Duration overrides the asset's DefaultDuration. Only consulted when the Duration channel is enabled (either via the per-call ExpirationType override or via the asset default). |
| `float` | [`Duration`](#duration-11)  |  |
| `bool` | [`bExpireOnCameraChange`](#bexpireoncamerachange-2)  | If true, the Patch flips to Exiting when the owning Director's RunningCamera changes. Stacks additively with the ExpirationType channels. No asset-side default. Always uses this per-call value. |
| `bool` | [`bOverrideLayerIndex`](#boverridelayerindex)  | When true, LayerIndex below overrides the asset's DefaultLayerIndex. |
| `int32` | [`LayerIndex`](#layerindex-2)  | Composition order. Lower runs earlier (matches GameplayCameras' StackOrder). Only consulted when bOverrideLayerIndex is true; otherwise the asset's DefaultLayerIndex wins. |
| `float` | [`Scale`](#scale-1)  | Nonnegative intensity multiplier. From 0 to 1, scales the envelope weight linearly. Above 1, preserves the current envelope weight and amplifies procedural shake amplitudes. |
| `bool` | [`bOverrideSingleInstancePolicy`](#boverridesingleinstancepolicy)  | When true, SingleInstancePolicy overrides the asset's DefaultSingleInstancePolicy. |
| [`EComposableCameraPatchSingleInstancePolicy`](../enumerations/Enumerations.md#ecomposablecamerapatchsingleinstancepolicy) | [`SingleInstancePolicy`](#singleinstancepolicy)  | Concurrency handling when an instance of the same PatchAsset is already active on the target PatchManager. |
| `bool` | [`bOverridePlaySpace`](#boverrideplayspace)  | When true, UserPlaySpaceRotation overrides Noise/Kick node play-space with an explicit world orientation (e.g. Epicenter -> Camera). |
| `FRotator` | [`UserPlaySpaceRotation`](#userplayspacerotation-3)  | World-space reference orientation applied to Noise/Kick nodes inside this Patch when bOverridePlaySpace is true. |

---

#### bOverrideEnterDuration { #boverrideenterduration }

```cpp
bool bOverrideEnterDuration = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:143

When true, EnterDuration overrides the asset's DefaultEnterDuration.

---

#### EnterDuration { #enterduration-2 }

```cpp
float EnterDuration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:147

---

#### bOverrideExitDuration { #boverrideexitduration }

```cpp
bool bOverrideExitDuration = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:151

When true, ExitDuration overrides the asset's DefaultExitDuration.

---

#### ExitDuration { #exitduration-2 }

```cpp
float ExitDuration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:155

---

#### bOverrideExpirationType { #boverrideexpirationtype }

```cpp
bool bOverrideExpirationType = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:159

When true, ExpirationType overrides the asset's DefaultExpirationType.

---

#### ExpirationType { #expirationtype-3 }

```cpp
uint8 ExpirationType = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:163

---

#### bOverrideDuration { #boverrideduration }

```cpp
bool bOverrideDuration = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:169

When true, Duration overrides the asset's DefaultDuration. Only consulted when the Duration channel is enabled (either via the per-call ExpirationType override or via the asset default).

---

#### Duration { #duration-11 }

```cpp
float Duration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:173

---

#### bExpireOnCameraChange { #bexpireoncamerachange-2 }

```cpp
bool bExpireOnCameraChange = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:179

If true, the Patch flips to Exiting when the owning Director's RunningCamera changes. Stacks additively with the ExpirationType channels. No asset-side default. Always uses this per-call value.

---

#### bOverrideLayerIndex { #boverridelayerindex }

```cpp
bool bOverrideLayerIndex = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:183

When true, LayerIndex below overrides the asset's DefaultLayerIndex.

---

#### LayerIndex { #layerindex-2 }

```cpp
int32 LayerIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:189

Composition order. Lower runs earlier (matches GameplayCameras' StackOrder). Only consulted when bOverrideLayerIndex is true; otherwise the asset's DefaultLayerIndex wins.

---

#### Scale { #scale-1 }

```cpp
float Scale = 1.0f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:194

Nonnegative intensity multiplier. From 0 to 1, scales the envelope weight linearly. Above 1, preserves the current envelope weight and amplifies procedural shake amplitudes.

---

#### bOverrideSingleInstancePolicy { #boverridesingleinstancepolicy }

```cpp
bool bOverrideSingleInstancePolicy = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:198

When true, SingleInstancePolicy overrides the asset's DefaultSingleInstancePolicy.

---

#### SingleInstancePolicy { #singleinstancepolicy }

```cpp
EComposableCameraPatchSingleInstancePolicy SingleInstancePolicy = EComposableCameraPatchSingleInstancePolicy::AllowMultiple
```

Type: [`EComposableCameraPatchSingleInstancePolicy`](../enumerations/Enumerations.md#ecomposablecamerapatchsingleinstancepolicy)

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:202

Concurrency handling when an instance of the same PatchAsset is already active on the target PatchManager.

---

#### bOverridePlaySpace { #boverrideplayspace }

```cpp
bool bOverridePlaySpace = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:206

When true, UserPlaySpaceRotation overrides Noise/Kick node play-space with an explicit world orientation (e.g. Epicenter -> Camera).

---

#### UserPlaySpaceRotation { #userplayspacerotation-3 }

```cpp
FRotator UserPlaySpaceRotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:210

World-space reference orientation applied to Noise/Kick nodes inside this Patch when bOverridePlaySpace is true.
