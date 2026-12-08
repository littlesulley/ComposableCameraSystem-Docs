
# UComposableCameraPathGuidedTransition { #ucomposablecamerapathguidedtransition }

```cpp
#include <ComposableCameraPathGuidedTransition.h>
```

```cpp
class UComposableCameraPathGuidedTransition
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:33

> **Inherits:** [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase)

A transition which utilizes a path-(spline) to guide its position during transition. This transition leverages two InertializedTransitions to achieve smoothness. An intermediate camera will be spawned as a wrapper for the spline. So this transition will be more expensive than other transitions.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`DrivingTransition`](#drivingtransition) | `variable` | Declared here |
| [`Type`](#type-4) | `variable` | Declared here |
| [`RailActor`](#railactor) | `variable` | Declared here |
| [`GuideRange`](#guiderange) | `variable` | Declared here |
| [`SplineMoveCurve`](#splinemovecurve) | `variable` | Declared here |
| [`OnBeginPlay_Implementation`](#onbeginplay_implementation-1) | `function` | Declared here |
| [`OnEvaluate_Implementation`](#onevaluate_implementation-6) | `function` | Declared here |
| [`GetBlendWeightAt`](#getblendweightat-5) | `function` | Declared here |
| [`OnTransitionRetired`](#ontransitionretired-1) | `function` | Declared here |
| [`BeginDestroy`](#begindestroy-1) | `function` | Declared here |
| [`DrawTransitionDebug`](#drawtransitiondebug-6) | `function` | Declared here |
| [`AddReferencedObjects`](#addreferencedobjects-13) | `function` | Declared here |
| [`IntermediateEvaluator`](#intermediateevaluator) | `variable` | Declared here |
| [`Rail`](#rail-1) | `variable` | Declared here |
| [`EnterTransition`](#entertransition-4) | `variable` | Declared here |
| [`ExitTransition`](#exittransition-1) | `variable` | Declared here |
| [`bExitTransitionArmed`](#bexittransitionarmed) | `variable` | Declared here |
| [`InternalSplineCurves`](#internalsplinecurves) | `variable` | Declared here |
| [`InternalSplineTransform`](#internalsplinetransform) | `variable` | Declared here |
| [`bHasInternalSpline`](#bhasinternalspline) | `variable` | Declared here |
| [`ResolveAndValidateRail`](#resolveandvalidaterail) | `function` | Declared here |
| [`ResetEvaluatorState`](#resetevaluatorstate) | `function` | Declared here |
| [`BuildInternalSpline`](#buildinternalspline) | `function` | Declared here |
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

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`DrivingTransition`](#drivingtransition)  |  |
| [`EComposableCameraPathGuidedTransitionType`](../enumerations/Enumerations.md#ecomposablecamerapathguidedtransitiontype) | [`Type`](#type-4)  |  |
| `TSoftObjectPtr< ACameraRig_Rail >` | [`RailActor`](#railactor)  |  |
| `FVector2D` | [`GuideRange`](#guiderange)  |  |
| `TObjectPtr< UCurveFloat >` | [`SplineMoveCurve`](#splinemovecurve)  |  |

---

#### DrivingTransition { #drivingtransition }

```cpp
TObjectPtr< UComposableCameraTransitionBase > DrivingTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:62

---

#### Type { #type-4 }

```cpp
EComposableCameraPathGuidedTransitionType Type { EComposableCameraPathGuidedTransitionType::Inertialized }
```

Type: [`EComposableCameraPathGuidedTransitionType`](../enumerations/Enumerations.md#ecomposablecamerapathguidedtransitiontype)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:66

---

#### RailActor { #railactor }

```cpp
TSoftObjectPtr< ACameraRig_Rail > RailActor
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:70

---

#### GuideRange { #guiderange }

```cpp
FVector2D GuideRange { 0.25, 0.75 }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:74

---

#### SplineMoveCurve { #splinemovecurve }

```cpp
TObjectPtr< UCurveFloat > SplineMoveCurve
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:78

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnBeginPlay_Implementation`](#onbeginplay_implementation-1) `virtual` `override` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`OnEvaluate_Implementation`](#onevaluate_implementation-6) `virtual` `override` |  |
| `float` | [`GetBlendWeightAt`](#getblendweightat-5) `virtual` `const` `override` | Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve. |
| `void` | [`OnTransitionRetired`](#ontransitionretired-1) `virtual` `override` | Deterministic teardown hook invoked when the evaluation tree releases the last inner-node reference to this transition outside garbage collection. |
| `void` | [`BeginDestroy`](#begindestroy-1) `virtual` `override` |  |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-6) `virtual` `const` `override` | Per-transition world-space debug hook. |

---

#### OnBeginPlay_Implementation { #onbeginplay_implementation-1 }

`virtual` `override`

```cpp
virtual void OnBeginPlay_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:40

##### Reimplements

- [`UComposableCameraTransitionBase::OnBeginPlay_Implementation`](UComposableCameraTransitionBase.md#onbeginplay_implementation)

---

#### OnEvaluate_Implementation { #onevaluate_implementation-6 }

`virtual` `override`

```cpp
virtual FComposableCameraPose OnEvaluate_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:41

##### Reimplements

- [`UComposableCameraTransitionBase::OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1)

---

#### GetBlendWeightAt { #getblendweightat-5 }

`virtual` `const` `override`

```cpp
virtual float GetBlendWeightAt(float NormalizedTime) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:46

Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve.

Used exclusively by the debug panel to render a sparkline preview of the blend curve on top of the transition's progress bar. The call site is a one-per-frame-per-active-transition sample loop, so the implementation must stay cheap (no allocations, no state reads that mutate). NOT used on the runtime evaluation hot path. Real blend weight is still derived from [`Percentage`](UComposableCameraTransitionBase.md#percentage) in [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate) so that per-transition state (polynomials, curves, etc.) keeps driving it.

Default implementation returns the input unchanged, giving a linear diagonal. The right fallback for transitions whose concept of "blend weight" isn't a simple scalar of normalized time (Inertialized position path, for example, is a polynomial trajectory, not a scalar lerp; showing a diagonal there still reads as "progress = time" which is accurate for its rotational / overall progression).

Concrete overrides should be pure math. No reads of [`RemainingTime`](UComposableCameraTransitionBase.md#remainingtime), [`TransitionTime`](UComposableCameraTransitionBase.md#transitiontime), or any internal state. Use only the `NormalizedTime` argument plus the transition's authored UPROPERTYs (Exp, bSmootherStep, EvaluationCurveType, etc.).

##### Reimplements

- [`UComposableCameraTransitionBase::GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1)

---

#### OnTransitionRetired { #ontransitionretired-1 }

`virtual` `override`

```cpp
virtual void OnTransitionRetired() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:47

Deterministic teardown hook invoked when the evaluation tree releases the last inner-node reference to this transition outside garbage collection.

##### Reimplements

- [`UComposableCameraTransitionBase::OnTransitionRetired`](UComposableCameraTransitionBase.md#ontransitionretired)

---

#### BeginDestroy { #begindestroy-1 }

`virtual` `override`

```cpp
virtual void BeginDestroy() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:48

---

#### DrawTransitionDebug { #drawtransitiondebug-6 }

`virtual` `const` `override`

```cpp
virtual void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:56

Per-transition world-space debug hook.

Invoked from [`UComposableCameraEvaluationTree::DrawTransitionsDebug`](../core/UComposableCameraEvaluationTree.md#drawtransitionsdebug) while `CCS.Debug.Viewport` is on, once per frame for every transition that currently sits in an Inner node of the active director's tree (and, recursively, of any referenced director's tree. Inter-context blends see both sides).

Default implementation is empty. Concrete transitions override, check their own `CCS.Debug.Viewport.Transitions.<Name>` CVar, and usually call [`DrawStandardTransitionDebug`](UComposableCameraTransitionBase.md#drawstandardtransitiondebug) plus any type-specific extras (spline curve sample, feeler rays, etc.).

Compiled out in shipping builds.

##### Reimplements

- [`UComposableCameraTransitionBase::DrawTransitionDebug`](UComposableCameraTransitionBase.md#drawtransitiondebug-1)

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `Draw` | [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) & | Draw sink for live viewport or trace capture. |
| `bViewerIsOutsideCamera` | `bool` | True when the player is NOT viewing through the camera (F8 eject / SIE). Overrides use this to skip gizmos that would occlude the near plane. Mostly the source/target frustum pyramids. |

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-13) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-13 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:38

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > | [`IntermediateEvaluator`](#intermediateevaluator)  | Pure non-Actor spline evaluator used in Inertialized mode (zero SpawnActor). |
| `TObjectPtr< ACameraRig_Rail >` | [`Rail`](#rail-1)  |  |
| TObjectPtr< [`UComposableCameraInertializedTransition`](UComposableCameraInertializedTransition.md#ucomposablecamerainertializedtransition) > | [`EnterTransition`](#entertransition-4)  |  |
| TObjectPtr< [`UComposableCameraInertializedTransition`](UComposableCameraInertializedTransition.md#ucomposablecamerainertializedtransition) > | [`ExitTransition`](#exittransition-1)  |  |
| `bool` | [`bExitTransitionArmed`](#bexittransitionarmed)  |  |
| `FSplineCurves` | [`InternalSplineCurves`](#internalsplinecurves)  | Pure non-Actor spline curves + world transform used in Auto mode (zero SpawnActor / USplineComponent). |
| `FTransform` | [`InternalSplineTransform`](#internalsplinetransform)  |  |
| `bool` | [`bHasInternalSpline`](#bhasinternalspline)  |  |

---

#### IntermediateEvaluator { #intermediateevaluator }

```cpp
TSharedPtr< FComposableCameraEvaluator > IntermediateEvaluator
```

Type: TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:82

Pure non-Actor spline evaluator used in Inertialized mode (zero SpawnActor).

---

#### Rail { #rail-1 }

```cpp
TObjectPtr< ACameraRig_Rail > Rail { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:85

---

#### EnterTransition { #entertransition-4 }

```cpp
TObjectPtr< UComposableCameraInertializedTransition > EnterTransition { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInertializedTransition`](UComposableCameraInertializedTransition.md#ucomposablecamerainertializedtransition) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:88

---

#### ExitTransition { #exittransition-1 }

```cpp
TObjectPtr< UComposableCameraInertializedTransition > ExitTransition { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInertializedTransition`](UComposableCameraInertializedTransition.md#ucomposablecamerainertializedtransition) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:91

---

#### bExitTransitionArmed { #bexittransitionarmed }

```cpp
bool bExitTransitionArmed = false
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:93

---

#### InternalSplineCurves { #internalsplinecurves }

```cpp
FSplineCurves InternalSplineCurves
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:96

Pure non-Actor spline curves + world transform used in Auto mode (zero SpawnActor / USplineComponent).

---

#### InternalSplineTransform { #internalsplinetransform }

```cpp
FTransform InternalSplineTransform = FTransform::Identity
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:97

---

#### bHasInternalSpline { #bhasinternalspline }

```cpp
bool bHasInternalSpline = false
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:98

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`ResolveAndValidateRail`](#resolveandvalidaterail)  |  |
| `void` | [`ResetEvaluatorState`](#resetevaluatorstate)  |  |
| `bool` | [`BuildInternalSpline`](#buildinternalspline)  |  |

---

#### ResolveAndValidateRail { #resolveandvalidaterail }

```cpp
bool ResolveAndValidateRail()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:101

---

#### ResetEvaluatorState { #resetevaluatorstate }

```cpp
void ResetEvaluatorState()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:102

---

#### BuildInternalSpline { #buildinternalspline }

```cpp
bool BuildInternalSpline(const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:103
