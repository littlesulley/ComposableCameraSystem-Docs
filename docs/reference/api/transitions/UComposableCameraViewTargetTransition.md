
# UComposableCameraViewTargetTransition { #ucomposablecameraviewtargettransition }

```cpp
#include <ComposableCameraViewTargetTransition.h>
```

```cpp
class UComposableCameraViewTargetTransition
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraViewTargetTransition.h:24

> **Inherits:** [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase)

A transition that emulates the engine's built-in view-target blend curves.

Created programmatically by the PCM's SetViewTarget override when external code (engine CameraCut handler, gameplay Possess, SetViewTargetWithBlend, etc.) calls SetViewTarget with non-zero FViewTargetTransitionParams. The transition delegates blend-curve evaluation to FViewTargetTransitionParams::GetBlendAlpha(), so every EViewTargetBlendFunction the engine supports is automatically available.

This class is NOT meant to be placed in a transition data asset by designers. It exists solely as the bridge between the engine's SetViewTarget blend params and CCS's pose-only transition system.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`InitFromViewTargetParams`](#initfromviewtargetparams) | `function` | Declared here |
| [`OnEvaluate_Implementation`](#onevaluate_implementation-7) | `function` | Declared here |
| [`ViewTargetParams`](#viewtargetparams) | `variable` | Declared here |
| [`OnTransitionFinishesDelegate`](UComposableCameraTransitionBase.md#ontransitionfinishesdelegate) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`LastDebugSource`](UComposableCameraTransitionBase.md#lastdebugsource) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`LastDebugTarget`](UComposableCameraTransitionBase.md#lastdebugtarget) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`LastDebugBlended`](UComposableCameraTransitionBase.md#lastdebugblended) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`PostInitProperties`](UComposableCameraTransitionBase.md#postinitproperties-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`Evaluate`](UComposableCameraTransitionBase.md#evaluate-6) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`TransitionEnabled`](UComposableCameraTransitionBase.md#transitionenabled) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`TransitionFinished`](UComposableCameraTransitionBase.md#transitionfinished) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`SetTransitionTime`](UComposableCameraTransitionBase.md#settransitiontime) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`ResetTransitionState`](UComposableCameraTransitionBase.md#resettransitionstate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`IsFinished`](UComposableCameraTransitionBase.md#isfinished-2) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetRemainingTime`](UComposableCameraTransitionBase.md#getremainingtime) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetTransitionTime`](UComposableCameraTransitionBase.md#gettransitiontime) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetPercentage`](UComposableCameraTransitionBase.md#getpercentage) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnTransitionRetired`](UComposableCameraTransitionBase.md#ontransitionretired) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`DrawTransitionDebug`](UComposableCameraTransitionBase.md#drawtransitiondebug-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`TransitionTime`](UComposableCameraTransitionBase.md#transitiontime) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`RemainingTime`](UComposableCameraTransitionBase.md#remainingtime) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bFinished`](UComposableCameraTransitionBase.md#bfinished) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bFirstFrame`](UComposableCameraTransitionBase.md#bfirstframe) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`InitParams`](UComposableCameraTransitionBase.md#initparams) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`Percentage`](UComposableCameraTransitionBase.md#percentage) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`InitialSourceRotation`](UComposableCameraTransitionBase.md#initialsourcerotation) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`InitialTargetRotation`](UComposableCameraTransitionBase.md#initialtargetrotation) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`InitialRotationDelta`](UComposableCameraTransitionBase.md#initialrotationdelta) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`PreviousSourceRotation`](UComposableCameraTransitionBase.md#previoussourcerotation) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`PreviousTargetRotation`](UComposableCameraTransitionBase.md#previoustargetrotation) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`AccumulatedSourceRotationOffset`](UComposableCameraTransitionBase.md#accumulatedsourcerotationoffset) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`AccumulatedTargetRotationOffset`](UComposableCameraTransitionBase.md#accumulatedtargetrotationoffset) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasLockedRotationPathState`](UComposableCameraTransitionBase.md#bhaslockedrotationpathstate) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`CachedPlayerCameraManager`](UComposableCameraTransitionBase.md#cachedplayercameramanager) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`TransitionClassTraceName`](UComposableCameraTransitionBase.md#transitionclasstracename) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`BlendPosesByLockedRotationPath`](UComposableCameraTransitionBase.md#blendposesbylockedrotationpath) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`BlendRotationByLockedPath`](UComposableCameraTransitionBase.md#blendrotationbylockedpath) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`ApplyLiveRotationOffsetsToBaseRotation`](UComposableCameraTransitionBase.md#applyliverotationoffsetstobaserotation) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetInitialTargetRotation`](UComposableCameraTransitionBase.md#getinitialtargetrotation) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetOwningPlayerCameraManager`](UComposableCameraTransitionBase.md#getowningplayercameramanager-3) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnBeginPlay`](UComposableCameraTransitionBase.md#onbeginplay) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnBeginPlay_Implementation`](UComposableCameraTransitionBase.md#onbeginplay_implementation) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnFinished`](UComposableCameraTransitionBase.md#onfinished-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`DrawStandardTransitionDebug`](UComposableCameraTransitionBase.md#drawstandardtransitiondebug) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasBlueprintBeginPlayOverride`](UComposableCameraTransitionBase.md#bhasblueprintbeginplayoverride) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasBlueprintEvaluateOverride`](UComposableCameraTransitionBase.md#bhasblueprintevaluateoverride) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasBlueprintFinishedOverride`](UComposableCameraTransitionBase.md#bhasblueprintfinishedoverride) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`CacheBlueprintDispatchFlags`](UComposableCameraTransitionBase.md#cacheblueprintdispatchflags-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`InitializeLockedRotationPathState`](UComposableCameraTransitionBase.md#initializelockedrotationpathstate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`UpdateLockedRotationPathState`](UComposableCameraTransitionBase.md#updatelockedrotationpathstate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |

### Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase)

| Kind | Name | Description |
|------|------|-------------|
| `variable` | [`OnTransitionFinishesDelegate`](UComposableCameraTransitionBase.md#ontransitionfinishesdelegate)  |  |
| `variable` | [`LastDebugSource`](UComposableCameraTransitionBase.md#lastdebugsource)  |  |
| `variable` | [`LastDebugTarget`](UComposableCameraTransitionBase.md#lastdebugtarget)  |  |
| `variable` | [`LastDebugBlended`](UComposableCameraTransitionBase.md#lastdebugblended)  |  |
| `function` | [`PostInitProperties`](UComposableCameraTransitionBase.md#postinitproperties-1) `virtual` `override` |  |
| `function` | [`Evaluate`](UComposableCameraTransitionBase.md#evaluate-6)  | Evaluate the transition for this frame, blending between source and target poses. |
| `function` | [`TransitionEnabled`](UComposableCameraTransitionBase.md#transitionenabled)  | Initialize the transition with source pose data. Called once before the first Evaluate. |
| `function` | [`TransitionFinished`](UComposableCameraTransitionBase.md#transitionfinished)  | Mark the transition as finished. |
| `function` | [`SetTransitionTime`](UComposableCameraTransitionBase.md#settransitiontime)  |  |
| `function` | [`ResetTransitionState`](UComposableCameraTransitionBase.md#resettransitionstate)  |  |
| `function` | [`IsFinished`](UComposableCameraTransitionBase.md#isfinished-2) `const` `inline` |  |
| `function` | [`GetRemainingTime`](UComposableCameraTransitionBase.md#getremainingtime) `const` `inline` |  |
| `function` | [`GetTransitionTime`](UComposableCameraTransitionBase.md#gettransitiontime) `const` `inline` |  |
| `function` | [`GetPercentage`](UComposableCameraTransitionBase.md#getpercentage) `const` `inline` |  |
| `function` | [`GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1) `virtual` `const` `inline` | Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve. |
| `function` | [`OnTransitionRetired`](UComposableCameraTransitionBase.md#ontransitionretired) `virtual` `inline` | Deterministic teardown hook invoked when the evaluation tree releases the last inner-node reference to this transition outside garbage collection. |
| `function` | [`DrawTransitionDebug`](UComposableCameraTransitionBase.md#drawtransitiondebug-1) `virtual` `const` `inline` | Per-transition world-space debug hook. |
| `variable` | [`TransitionTime`](UComposableCameraTransitionBase.md#transitiontime)  |  |
| `variable` | [`RemainingTime`](UComposableCameraTransitionBase.md#remainingtime)  |  |
| `variable` | [`bFinished`](UComposableCameraTransitionBase.md#bfinished)  |  |
| `variable` | [`bFirstFrame`](UComposableCameraTransitionBase.md#bfirstframe)  |  |
| `variable` | [`InitParams`](UComposableCameraTransitionBase.md#initparams)  |  |
| `variable` | [`Percentage`](UComposableCameraTransitionBase.md#percentage)  |  |
| `variable` | [`InitialSourceRotation`](UComposableCameraTransitionBase.md#initialsourcerotation)  |  |
| `variable` | [`InitialTargetRotation`](UComposableCameraTransitionBase.md#initialtargetrotation)  |  |
| `variable` | [`InitialRotationDelta`](UComposableCameraTransitionBase.md#initialrotationdelta)  |  |
| `variable` | [`PreviousSourceRotation`](UComposableCameraTransitionBase.md#previoussourcerotation)  |  |
| `variable` | [`PreviousTargetRotation`](UComposableCameraTransitionBase.md#previoustargetrotation)  |  |
| `variable` | [`AccumulatedSourceRotationOffset`](UComposableCameraTransitionBase.md#accumulatedsourcerotationoffset)  |  |
| `variable` | [`AccumulatedTargetRotationOffset`](UComposableCameraTransitionBase.md#accumulatedtargetrotationoffset)  |  |
| `variable` | [`bHasLockedRotationPathState`](UComposableCameraTransitionBase.md#bhaslockedrotationpathstate)  |  |
| `variable` | [`CachedPlayerCameraManager`](UComposableCameraTransitionBase.md#cachedplayercameramanager)  |  |
| `variable` | [`TransitionClassTraceName`](UComposableCameraTransitionBase.md#transitionclasstracename)  | Cached `GetClass()->GetName()` populated lazily at first Evaluate and reused by per-evaluate `TRACE_CPUPROFILER_EVENT_SCOPE_STR` so the dynamic Insights label doesn't allocate an FString per evaluation. The class is per-instance immutable after construction, so the lazy populate runs once over the transition's lifetime. Non-UPROPERTY because it's transient diagnostic state, not data. |
| `function` | [`BlendPosesByLockedRotationPath`](UComposableCameraTransitionBase.md#blendposesbylockedrotationpath) `const` | Blend two poses while keeping the rotation path chosen when this transition started. |
| `function` | [`BlendRotationByLockedPath`](UComposableCameraTransitionBase.md#blendrotationbylockedpath) `const` | Evaluate only the locked rotation path plus live endpoint offsets. |
| `function` | [`ApplyLiveRotationOffsetsToBaseRotation`](UComposableCameraTransitionBase.md#applyliverotationoffsetstobaserotation) `const` | Apply live endpoint rotation offsets to a transition-specific base rotation. |
| `function` | [`GetInitialTargetRotation`](UComposableCameraTransitionBase.md#getinitialtargetrotation) `const` `inline` |  |
| `function` | [`GetOwningPlayerCameraManager`](UComposableCameraTransitionBase.md#getowningplayercameramanager-3) `const` `inline` |  |
| `function` | [`OnBeginPlay`](UComposableCameraTransitionBase.md#onbeginplay)  | Begin Play event. Called on the first frame of the transition, before the first OnEvaluate. <br/> |
| `function` | [`OnBeginPlay_Implementation`](UComposableCameraTransitionBase.md#onbeginplay_implementation) `virtual` `inline` |  |
| `function` | [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate)  | Event to customize the evaluation function for each tick. When calling this function, RemainingTime has already been decremented, and assured to not go below 0. <br/> |
| `function` | [`OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1) `virtual` `inline` |  |
| `function` | [`OnFinished`](UComposableCameraTransitionBase.md#onfinished-1)  | Event when the transition finishes. The base class simply sets bFinished to true. |
| `function` | [`DrawStandardTransitionDebug`](UComposableCameraTransitionBase.md#drawstandardtransitiondebug) `const` | Shared helper that paints the canonical source / target / progress endpoint markers. Each concrete transition's override still needs to draw its OWN path polyline (straight line, arc, polynomial, spline, rail, etc.) on top of these markers. The helper is deliberately silent about path shape because that's per-transition-type. |
| `variable` | [`bHasBlueprintBeginPlayOverride`](UComposableCameraTransitionBase.md#bhasblueprintbeginplayoverride)  |  |
| `variable` | [`bHasBlueprintEvaluateOverride`](UComposableCameraTransitionBase.md#bhasblueprintevaluateoverride)  |  |
| `variable` | [`bHasBlueprintFinishedOverride`](UComposableCameraTransitionBase.md#bhasblueprintfinishedoverride)  |  |
| `function` | [`CacheBlueprintDispatchFlags`](UComposableCameraTransitionBase.md#cacheblueprintdispatchflags-1)  |  |
| `function` | [`InitializeLockedRotationPathState`](UComposableCameraTransitionBase.md#initializelockedrotationpathstate)  |  |
| `function` | [`UpdateLockedRotationPathState`](UComposableCameraTransitionBase.md#updatelockedrotationpathstate)  |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`InitFromViewTargetParams`](#initfromviewtargetparams)  | Initialize from engine transition params. Sets TransitionTime from BlendTime. |

---

#### InitFromViewTargetParams { #initfromviewtargetparams }

```cpp
void InitFromViewTargetParams(const FViewTargetTransitionParams & InParams)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraViewTargetTransition.h:31

Initialize from engine transition params. Sets TransitionTime from BlendTime.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`OnEvaluate_Implementation`](#onevaluate_implementation-7) `virtual` `override` |  |

---

#### OnEvaluate_Implementation { #onevaluate_implementation-7 }

`virtual` `override`

```cpp
virtual FComposableCameraPose OnEvaluate_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraViewTargetTransition.h:34

##### Reimplements

- [`UComposableCameraTransitionBase::OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FViewTargetTransitionParams` | [`ViewTargetParams`](#viewtargetparams)  | The engine transition params. Stores blend function, exponent, and lock flags. |

---

#### ViewTargetParams { #viewtargetparams }

```cpp
FViewTargetTransitionParams ViewTargetParams
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraViewTargetTransition.h:41

The engine transition params. Stores blend function, exponent, and lock flags.
