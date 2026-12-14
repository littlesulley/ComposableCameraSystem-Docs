
# UComposableCameraPatchInstance { #ucomposablecamerapatchinstance }

```cpp
#include <ComposableCameraPatchInstance.h>
```

```cpp
class UComposableCameraPatchInstance
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:34

> **Inherits:** `UObject`

Runtime per-Patch state, owned by [UComposableCameraPatchManager](UComposableCameraPatchManager.md#ucomposablecamerapatchmanager).

Holds the source asset reference, non-Actor evaluator, layer / push sequence ordering, schedule fields, and envelope state.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) > | [`SourcePatchAsset`](#sourcepatchasset)  | Source patch asset. |
| `FString` | [`PatchAssetTraceName`](#patchassettracename)  | Cached `Asset->GetName()` populated at AddPatch time. Reused by the per-Apply `TRACE_CPUPROFILER_EVENT_SCOPE_STR` so the dynamic Insights label doesn't allocate an FString per patch per frame. The asset identity is immutable for the lifetime of the instance, so we compute it once when the instance is constructed. |
| TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > | [`Evaluator`](#evaluator-1)  | Non-Actor Patch evaluator built from the patch asset (zero SpawnActor). GC references inside Evaluator are walked via [UComposableCameraPatchInstance::AddReferencedObjects](#addreferencedobjects-6). |
| `int32` | [`LayerIndex`](#layerindex)  | Effective composition order. Resolved from the asset default and the per-AddPatch override (Params.bOverrideLayerIndex true ->use Params.LayerIndex). |
| `int32` | [`PushSequence`](#pushsequence)  | Monotonic insertion sequence. Tiebreaker for equal LayerIndex. Older first. |
| `uint8` | [`ExpirationType`](#expirationtype-1)  | Bitmask of [EComposableCameraPatchExpirationType](../enumerations/Enumerations.md#ecomposablecamerapatchexpirationtype) channels that may fire. |
| `float` | [`Duration`](#duration-5)  |  |
| `bool` | [`bExpireOnCameraChange`](#bexpireoncamerachange)  |  |
| `float` | [`EnterDuration`](#enterduration)  |  |
| `float` | [`ExitDuration`](#exitduration)  |  |
| [`EComposableCameraPatchEase`](../enumerations/Enumerations.md#ecomposablecamerapatchease) | [`EaseType`](#easetype)  |  |
| [`EComposableCameraPatchPhase`](../enumerations/Enumerations.md#ecomposablecamerapatchphase) | [`Phase`](#phase)  |  |
| `float` | [`ElapsedInPhase`](#elapsedinphase)  | Time spent in the current Phase. Reset to 0 on every phase transition. |
| `float` | [`ElapsedTimeActive`](#elapsedtimeactive)  | Cumulative time spent in the Active phase (used by the Duration channel). |
| `float` | [`CurrentAlpha`](#currentalpha)  |  |
| `float` | [`Scale`](#scale)  | Base intensity before world attenuation. Values above one can boost procedural amplitude. |
| TOptional< [`FComposableCameraWorldPatchState`](../structs/FComposableCameraWorldPatchState.md#fcomposablecameraworldpatchstate) > | [`WorldPatch`](#worldpatch)  | Set only for an accepted world patch. No additional allocations in Apply. |
| `bool` | [`bFramePolled`](#bframepolled)  | True when managed by RequestPatchThisFrame: automatically transitions to Exiting on the first Apply pass without a fresh poll. |
| `bool` | [`bPolledSinceLastApply`](#bpolledsincelastapply)  | Set to true on each RequestPatchThisFrame call and consumed during non-duplicate Apply passes. |
| `float` | [`ExitStartAlpha`](#exitstartalpha)  | The CurrentAlpha at the moment Phase flipped to Exiting. The exit ramp scales the eased curve by this value so a Patch retired mid-Entering fades out from wherever it had reached, instead of popping to 1 first. Stays at 1 by default for the common case (Active ->Exiting transition). |
| TWeakObjectPtr< [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) > | [`RunningCameraAtAdd`](#runningcameraatadd)  | RunningCamera observed on the owning Director at AddPatch time. When bExpireOnCameraChange is true, the schedule check compares this against the Director's current RunningCamera each frame and flips the Patch to Exiting if they differ (per-patch tracking. A Patch born during camera A never treats its own birth as a "change"). |
| TObjectPtr< [`UComposableCameraPatchConditionBase`](UComposableCameraPatchConditionBase.md#ucomposablecamerapatchconditionbase) > | [`ConditionInstance`](#conditioninstance)  | Per-instance duplicated condition subobject when SourcePatchAsset->RemainCondition is authored. |

---

#### SourcePatchAsset { #sourcepatchasset }

```cpp
TObjectPtr< UComposableCameraPatchTypeAsset > SourcePatchAsset
```

Type: TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:58

Source patch asset.

STRONG ref by design (not weak). The schedule's Condition channel - one of the two ways a Patch normally exits. Calls `Asset->CanRemain(...)` every Apply tick to decide whether to flip to Exiting. A weak ref that nullifies (asset only loaded transiently. Soft path, DataTable row, BP local that fell out of scope) silently disables the Condition check in CheckPatchScheduleExpiration and, for a Patch whose ONLY exit channel is Condition, leaves the instance live in `ActivePatches` forever (and the spawned Evaluator actor with it). Strong ref keeps the asset reachable for the instance's lifetime, which the instance was always going to need anyway -`Apply` reads `Asset->Layer / Duration / Envelope...` on every tick, so a "weak
ref + survive cleanly when null" model would have to either early-expire or no-op every Apply call, both of which are user- visible regressions worse than the strong-ref cost.

---

#### PatchAssetTraceName { #patchassettracename }

```cpp
FString PatchAssetTraceName
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:65

Cached `Asset->GetName()` populated at AddPatch time. Reused by the per-Apply `TRACE_CPUPROFILER_EVENT_SCOPE_STR` so the dynamic Insights label doesn't allocate an FString per patch per frame. The asset identity is immutable for the lifetime of the instance, so we compute it once when the instance is constructed.

---

#### Evaluator { #evaluator-1 }

```cpp
TSharedPtr< FComposableCameraEvaluator > Evaluator
```

Type: TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:69

Non-Actor Patch evaluator built from the patch asset (zero SpawnActor). GC references inside Evaluator are walked via [UComposableCameraPatchInstance::AddReferencedObjects](#addreferencedobjects-6).

---

#### LayerIndex { #layerindex }

```cpp
int32 LayerIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:74

Effective composition order. Resolved from the asset default and the per-AddPatch override (Params.bOverrideLayerIndex true ->use Params.LayerIndex).

---

#### PushSequence { #pushsequence }

```cpp
int32 PushSequence = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:78

Monotonic insertion sequence. Tiebreaker for equal LayerIndex. Older first.

---

#### ExpirationType { #expirationtype-1 }

```cpp
uint8 ExpirationType = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:84

Bitmask of [EComposableCameraPatchExpirationType](../enumerations/Enumerations.md#ecomposablecamerapatchexpirationtype) channels that may fire.

---

#### Duration { #duration-5 }

```cpp
float Duration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:87

---

#### bExpireOnCameraChange { #bexpireoncamerachange }

```cpp
bool bExpireOnCameraChange = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:90

---

#### EnterDuration { #enterduration }

```cpp
float EnterDuration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:95

---

#### ExitDuration { #exitduration }

```cpp
float ExitDuration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:98

---

#### EaseType { #easetype }

```cpp
EComposableCameraPatchEase EaseType = EComposableCameraPatchEase::EaseInOut
```

Type: [`EComposableCameraPatchEase`](../enumerations/Enumerations.md#ecomposablecamerapatchease)

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:101

---

#### Phase { #phase }

```cpp
EComposableCameraPatchPhase Phase = EComposableCameraPatchPhase::Entering
```

Type: [`EComposableCameraPatchPhase`](../enumerations/Enumerations.md#ecomposablecamerapatchphase)

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:104

---

#### ElapsedInPhase { #elapsedinphase }

```cpp
float ElapsedInPhase = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:108

Time spent in the current Phase. Reset to 0 on every phase transition.

---

#### ElapsedTimeActive { #elapsedtimeactive }

```cpp
float ElapsedTimeActive = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:112

Cumulative time spent in the Active phase (used by the Duration channel).

---

#### CurrentAlpha { #currentalpha }

```cpp
float CurrentAlpha = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:115

---

#### Scale { #scale }

```cpp
float Scale = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:119

Base intensity before world attenuation. Values above one can boost procedural amplitude.

---

#### WorldPatch { #worldpatch }

```cpp
TOptional< FComposableCameraWorldPatchState > WorldPatch
```

Type: TOptional< [`FComposableCameraWorldPatchState`](../structs/FComposableCameraWorldPatchState.md#fcomposablecameraworldpatchstate) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:122

Set only for an accepted world patch. No additional allocations in Apply.

---

#### bFramePolled { #bframepolled }

```cpp
bool bFramePolled = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:126

True when managed by RequestPatchThisFrame: automatically transitions to Exiting on the first Apply pass without a fresh poll.

---

#### bPolledSinceLastApply { #bpolledsincelastapply }

```cpp
bool bPolledSinceLastApply = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:129

Set to true on each RequestPatchThisFrame call and consumed during non-duplicate Apply passes.

---

#### ExitStartAlpha { #exitstartalpha }

```cpp
float ExitStartAlpha = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:136

The CurrentAlpha at the moment Phase flipped to Exiting. The exit ramp scales the eased curve by this value so a Patch retired mid-Entering fades out from wherever it had reached, instead of popping to 1 first. Stays at 1 by default for the common case (Active ->Exiting transition).

---

#### RunningCameraAtAdd { #runningcameraatadd }

```cpp
TWeakObjectPtr< UComposableCameraInstance > RunningCameraAtAdd
```

Type: TWeakObjectPtr< [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:146

RunningCamera observed on the owning Director at AddPatch time. When bExpireOnCameraChange is true, the schedule check compares this against the Director's current RunningCamera each frame and flips the Patch to Exiting if they differ (per-patch tracking. A Patch born during camera A never treats its own birth as a "change").

---

#### ConditionInstance { #conditioninstance }

```cpp
TObjectPtr< UComposableCameraPatchConditionBase > ConditionInstance
```

Type: TObjectPtr< [`UComposableCameraPatchConditionBase`](UComposableCameraPatchConditionBase.md#ucomposablecamerapatchconditionbase) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:150

Per-instance duplicated condition subobject when SourcePatchAsset->RemainCondition is authored.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-6) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-6 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:39
