
# UComposableCameraSplineTransition { #ucomposablecamerasplinetransition }

```cpp
#include <ComposableCameraSplineTransition.h>
```

```cpp
class UComposableCameraSplineTransition
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:38

> **Inherits:** [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase)

Spline transition.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`SplineType`](#splinetype-1) | `variable` | Declared here |
| [`EvaluationCurveType`](#evaluationcurvetype) | `variable` | Declared here |
| [`StartTangent`](#starttangent) | `variable` | Declared here |
| [`EndTangent`](#endtangent) | `variable` | Declared here |
| [`StartControlPoint`](#startcontrolpoint) | `variable` | Declared here |
| [`EndControlPoint`](#endcontrolpoint) | `variable` | Declared here |
| [`ControlPoints`](#controlpoints) | `variable` | Declared here |
| [`ArcAngle`](#arcangle) | `variable` | Declared here |
| [`ArcRoll`](#arcroll) | `variable` | Declared here |
| [`HasNativeTransitionEvaluator`](#hasnativetransitionevaluator-5) | `function` | Declared here |
| [`BuildTransitionEvaluator`](#buildtransitionevaluator-5) | `function` | Declared here |
| [`OnEvaluate_Implementation`](#onevaluate_implementation-5) | `function` | Declared here |
| [`GetBlendWeightAt`](#getblendweightat-5) | `function` | Declared here |
| [`DrawTransitionDebug`](#drawtransitiondebug-6) | `function` | Declared here |
| [`EvaluatePositionOnCurve`](#evaluatepositiononcurve) | `function` | Declared here |
| [`FComposableCameraTransitionEvaluator`](UComposableCameraTransitionBase.md#fcomposablecameratransitionevaluator) | `friend` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`FLegacyUObjectTransitionEvaluator`](UComposableCameraTransitionBase.md#flegacyuobjecttransitionevaluator) | `friend` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnTransitionFinishesDelegate`](UComposableCameraTransitionBase.md#ontransitionfinishesdelegate) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`LastDebugSource`](UComposableCameraTransitionBase.md#lastdebugsource) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`LastDebugTarget`](UComposableCameraTransitionBase.md#lastdebugtarget) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`LastDebugBlended`](UComposableCameraTransitionBase.md#lastdebugblended) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`PostInitProperties`](UComposableCameraTransitionBase.md#postinitproperties-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`BeginDestroy`](UComposableCameraTransitionBase.md#begindestroy-3) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`HasNativeTransitionEvaluator`](UComposableCameraTransitionBase.md#hasnativetransitionevaluator-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`BuildTransitionEvaluator`](UComposableCameraTransitionBase.md#buildtransitionevaluator-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`Evaluate`](UComposableCameraTransitionBase.md#evaluate-6) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`TransitionEnabled`](UComposableCameraTransitionBase.md#transitionenabled) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`TransitionFinished`](UComposableCameraTransitionBase.md#transitionfinished) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`SetTransitionTime`](UComposableCameraTransitionBase.md#settransitiontime) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`ResetTransitionState`](UComposableCameraTransitionBase.md#resettransitionstate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`CloneTransitionInstance`](UComposableCameraTransitionBase.md#clonetransitioninstance) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`CopyRuntimeStateTo`](UComposableCameraTransitionBase.md#copyruntimestateto) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`IsFinished`](UComposableCameraTransitionBase.md#isfinished-2) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetRemainingTime`](UComposableCameraTransitionBase.md#getremainingtime) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetTransitionTime`](UComposableCameraTransitionBase.md#gettransitiontime) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetPercentage`](UComposableCameraTransitionBase.md#getpercentage) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnTransitionRetired`](UComposableCameraTransitionBase.md#ontransitionretired) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`DrawTransitionDebug`](UComposableCameraTransitionBase.md#drawtransitiondebug-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`AddReferencedObjects`](UComposableCameraTransitionBase.md#addreferencedobjects-9) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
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
| [`GetOwningPlayerCameraManager`](UComposableCameraTransitionBase.md#getowningplayercameramanager-4) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnBeginPlay`](UComposableCameraTransitionBase.md#onbeginplay) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnBeginPlay_Implementation`](UComposableCameraTransitionBase.md#onbeginplay_implementation) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`OnFinished`](UComposableCameraTransitionBase.md#onfinished-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`DrawStandardTransitionDebug`](UComposableCameraTransitionBase.md#drawstandardtransitiondebug) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasBlueprintBeginPlayOverride`](UComposableCameraTransitionBase.md#bhasblueprintbeginplayoverride) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasBlueprintEvaluateOverride`](UComposableCameraTransitionBase.md#bhasblueprintevaluateoverride) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`bHasBlueprintFinishedOverride`](UComposableCameraTransitionBase.md#bhasblueprintfinishedoverride) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`StandaloneEvaluator`](UComposableCameraTransitionBase.md#standaloneevaluator) | `variable` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`CacheBlueprintDispatchFlags`](UComposableCameraTransitionBase.md#cacheblueprintdispatchflags-1) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`InitializeLockedRotationPathState`](UComposableCameraTransitionBase.md#initializelockedrotationpathstate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |
| [`UpdateLockedRotationPathState`](UComposableCameraTransitionBase.md#updatelockedrotationpathstate) | `function` | Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) |

### Inherited from [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase)

| Kind | Name | Description |
|------|------|-------------|
| `friend` | [`FComposableCameraTransitionEvaluator`](UComposableCameraTransitionBase.md#fcomposablecameratransitionevaluator)  |  |
| `friend` | [`FLegacyUObjectTransitionEvaluator`](UComposableCameraTransitionBase.md#flegacyuobjecttransitionevaluator)  |  |
| `variable` | [`OnTransitionFinishesDelegate`](UComposableCameraTransitionBase.md#ontransitionfinishesdelegate)  |  |
| `variable` | [`LastDebugSource`](UComposableCameraTransitionBase.md#lastdebugsource)  |  |
| `variable` | [`LastDebugTarget`](UComposableCameraTransitionBase.md#lastdebugtarget)  |  |
| `variable` | [`LastDebugBlended`](UComposableCameraTransitionBase.md#lastdebugblended)  |  |
| `function` | [`PostInitProperties`](UComposableCameraTransitionBase.md#postinitproperties-1) `virtual` `override` |  |
| `function` | [`BeginDestroy`](UComposableCameraTransitionBase.md#begindestroy-3) `virtual` `override` |  |
| `function` | [`HasNativeTransitionEvaluator`](UComposableCameraTransitionBase.md#hasnativetransitionevaluator-1) `virtual` `const` `inline` | True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1). |
| `function` | [`BuildTransitionEvaluator`](UComposableCameraTransitionBase.md#buildtransitionevaluator-1) `virtual` `const` | Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions). |
| `function` | [`Evaluate`](UComposableCameraTransitionBase.md#evaluate-6)  | Evaluate the transition for this frame, blending between source and target poses. |
| `function` | [`TransitionEnabled`](UComposableCameraTransitionBase.md#transitionenabled)  | Initialize the transition with source pose data. Called once before the first Evaluate. |
| `function` | [`TransitionFinished`](UComposableCameraTransitionBase.md#transitionfinished)  | Mark the transition as finished. |
| `function` | [`SetTransitionTime`](UComposableCameraTransitionBase.md#settransitiontime)  |  |
| `function` | [`ResetTransitionState`](UComposableCameraTransitionBase.md#resettransitionstate)  |  |
| `function` | [`CloneTransitionInstance`](UComposableCameraTransitionBase.md#clonetransitioninstance) `const` | Duplicate this transition instance and copy all non-UPROPERTY runtime state for COW tree splits. |
| `function` | [`CopyRuntimeStateTo`](UComposableCameraTransitionBase.md#copyruntimestateto) `virtual` `const` |  |
| `function` | [`IsFinished`](UComposableCameraTransitionBase.md#isfinished-2) `const` `inline` |  |
| `function` | [`GetRemainingTime`](UComposableCameraTransitionBase.md#getremainingtime) `const` `inline` |  |
| `function` | [`GetTransitionTime`](UComposableCameraTransitionBase.md#gettransitiontime) `const` `inline` |  |
| `function` | [`GetPercentage`](UComposableCameraTransitionBase.md#getpercentage) `const` `inline` |  |
| `function` | [`GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1) `virtual` `const` `inline` | Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve. |
| `function` | [`OnTransitionRetired`](UComposableCameraTransitionBase.md#ontransitionretired) `virtual` | Deterministic teardown hook invoked when the evaluation tree releases the last inner-node reference to this transition outside garbage collection. |
| `function` | [`DrawTransitionDebug`](UComposableCameraTransitionBase.md#drawtransitiondebug-1) `virtual` `const` `inline` | Per-transition world-space debug hook. |
| `function` | [`AddReferencedObjects`](UComposableCameraTransitionBase.md#addreferencedobjects-9) `static` |  |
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
| `function` | [`GetOwningPlayerCameraManager`](UComposableCameraTransitionBase.md#getowningplayercameramanager-4) `const` `inline` |  |
| `function` | [`OnBeginPlay`](UComposableCameraTransitionBase.md#onbeginplay)  | Begin Play event. Called on the first frame of the transition, before the first OnEvaluate. <br/> |
| `function` | [`OnBeginPlay_Implementation`](UComposableCameraTransitionBase.md#onbeginplay_implementation) `virtual` `inline` |  |
| `function` | [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate)  | Event to customize the evaluation function for each tick. When calling this function, RemainingTime has already been decremented, and assured to not go below 0. <br/> |
| `function` | [`OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1) `virtual` `inline` |  |
| `function` | [`OnFinished`](UComposableCameraTransitionBase.md#onfinished-1)  | Event when the transition finishes. The base class simply sets bFinished to true. |
| `function` | [`DrawStandardTransitionDebug`](UComposableCameraTransitionBase.md#drawstandardtransitiondebug) `const` | Shared helper that paints the canonical source / target / progress endpoint markers. Each concrete transition's override still needs to draw its OWN path polyline (straight line, arc, polynomial, spline, rail, etc.) on top of these markers. The helper is deliberately silent about path shape because that's per-transition-type. |
| `variable` | [`bHasBlueprintBeginPlayOverride`](UComposableCameraTransitionBase.md#bhasblueprintbeginplayoverride)  |  |
| `variable` | [`bHasBlueprintEvaluateOverride`](UComposableCameraTransitionBase.md#bhasblueprintevaluateoverride)  |  |
| `variable` | [`bHasBlueprintFinishedOverride`](UComposableCameraTransitionBase.md#bhasblueprintfinishedoverride)  |  |
| `variable` | [`StandaloneEvaluator`](UComposableCameraTransitionBase.md#standaloneevaluator)  | Lazy zero-UObject evaluator used only when standalone code/tests invoke Transition->[Evaluate()](UComposableCameraTransitionBase.md#evaluate-6) directly on a built-in transition UObject. |
| `function` | [`CacheBlueprintDispatchFlags`](UComposableCameraTransitionBase.md#cacheblueprintdispatchflags-1)  |  |
| `function` | [`InitializeLockedRotationPathState`](UComposableCameraTransitionBase.md#initializelockedrotationpathstate)  |  |
| `function` | [`UpdateLockedRotationPathState`](UComposableCameraTransitionBase.md#updatelockedrotationpathstate)  |  |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraSplineTransitionType`](../enumerations/Enumerations.md#ecomposablecamerasplinetransitiontype) | [`SplineType`](#splinetype-1)  |  |
| [`EComposableCameraSplineTransitionEvaluationCurveType`](../enumerations/Enumerations.md#ecomposablecamerasplinetransitionevaluationcurvetype) | [`EvaluationCurveType`](#evaluationcurvetype)  |  |
| `FVector` | [`StartTangent`](#starttangent)  |  |
| `FVector` | [`EndTangent`](#endtangent)  |  |
| `FVector` | [`StartControlPoint`](#startcontrolpoint)  |  |
| `FVector` | [`EndControlPoint`](#endcontrolpoint)  |  |
| `TArray< FVector >` | [`ControlPoints`](#controlpoints)  |  |
| `float` | [`ArcAngle`](#arcangle)  |  |
| `float` | [`ArcRoll`](#arcroll)  |  |

---

#### SplineType { #splinetype-1 }

```cpp
EComposableCameraSplineTransitionType SplineType { EComposableCameraSplineTransitionType::Hermite }
```

Type: [`EComposableCameraSplineTransitionType`](../enumerations/Enumerations.md#ecomposablecamerasplinetransitiontype)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:54

---

#### EvaluationCurveType { #evaluationcurvetype }

```cpp
EComposableCameraSplineTransitionEvaluationCurveType EvaluationCurveType { EComposableCameraSplineTransitionEvaluationCurveType::Smoother }
```

Type: [`EComposableCameraSplineTransitionEvaluationCurveType`](../enumerations/Enumerations.md#ecomposablecamerasplinetransitionevaluationcurvetype)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:58

---

#### StartTangent { #starttangent }

```cpp
FVector StartTangent { 0.f, 100.f, 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:62

---

#### EndTangent { #endtangent }

```cpp
FVector EndTangent { 0.f, 100.f, 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:66

---

#### StartControlPoint { #startcontrolpoint }

```cpp
FVector StartControlPoint { 0.f, 100.f, 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:70

---

#### EndControlPoint { #endcontrolpoint }

```cpp
FVector EndControlPoint { 0.f, 100.f, 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:74

---

#### ControlPoints { #controlpoints }

```cpp
TArray< FVector > ControlPoints
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:78

---

#### ArcAngle { #arcangle }

```cpp
float ArcAngle { 180.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:82

---

#### ArcRoll { #arcroll }

```cpp
float ArcRoll { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:86

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`HasNativeTransitionEvaluator`](#hasnativetransitionevaluator-5) `virtual` `const` `inline` `override` | True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1). |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`BuildTransitionEvaluator`](#buildtransitionevaluator-5) `virtual` `const` `override` | Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions). |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`OnEvaluate_Implementation`](#onevaluate_implementation-5) `virtual` `override` |  |
| `float` | [`GetBlendWeightAt`](#getblendweightat-5) `virtual` `const` `override` | Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve. |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-6) `virtual` `const` `override` | Per-transition world-space debug hook. |

---

#### HasNativeTransitionEvaluator { #hasnativetransitionevaluator-5 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool HasNativeTransitionEvaluator() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:43

True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1).

##### Reimplements

- [`UComposableCameraTransitionBase::HasNativeTransitionEvaluator`](UComposableCameraTransitionBase.md#hasnativetransitionevaluator-1)

---

#### BuildTransitionEvaluator { #buildtransitionevaluator-5 }

`virtual` `const` `override`

```cpp
virtual TSharedPtr< FComposableCameraTransitionEvaluator > BuildTransitionEvaluator(UObject * ContextOwner = nullptr, AComposableCameraPlayerCameraManager * OwningPCM = nullptr, bool bCloneLegacyUObject = true) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:44

Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions).

##### Reimplements

- [`UComposableCameraTransitionBase::BuildTransitionEvaluator`](UComposableCameraTransitionBase.md#buildtransitionevaluator-1)

---

#### OnEvaluate_Implementation { #onevaluate_implementation-5 }

`virtual` `override`

```cpp
virtual FComposableCameraPose OnEvaluate_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:49

##### Reimplements

- [`UComposableCameraTransitionBase::OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1)

---

#### GetBlendWeightAt { #getblendweightat-5 }

`virtual` `const` `override`

```cpp
virtual float GetBlendWeightAt(float NormalizedTime) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:93

Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve.

Used exclusively by the debug panel to render a sparkline preview of the blend curve on top of the transition's progress bar. The call site is a one-per-frame-per-active-transition sample loop, so the implementation must stay cheap (no allocations, no state reads that mutate). NOT used on the runtime evaluation hot path. Real blend weight is still derived from [`Percentage`](UComposableCameraTransitionBase.md#percentage) in [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate) so that per-transition state (polynomials, curves, etc.) keeps driving it.

Default implementation returns the input unchanged, giving a linear diagonal. The right fallback for transitions whose concept of "blend weight" isn't a simple scalar of normalized time (Inertialized position path, for example, is a polynomial trajectory, not a scalar lerp; showing a diagonal there still reads as "progress = time" which is accurate for its rotational / overall progression).

Concrete overrides should be pure math. No reads of [`RemainingTime`](UComposableCameraTransitionBase.md#remainingtime), [`TransitionTime`](UComposableCameraTransitionBase.md#transitiontime), or any internal state. Use only the `NormalizedTime` argument plus the transition's authored UPROPERTYs (Exp, bSmootherStep, EvaluationCurveType, etc.).

##### Reimplements

- [`UComposableCameraTransitionBase::GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1)

---

#### DrawTransitionDebug { #drawtransitiondebug-6 }

`virtual` `const` `override`

```cpp
virtual void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:97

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

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`EvaluatePositionOnCurve`](#evaluatepositiononcurve) `const` |  |

---

#### EvaluatePositionOnCurve { #evaluatepositiononcurve }

`const`

```cpp
FVector EvaluatePositionOnCurve(float t, const FVector & StartPos, const FVector & EndPos) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:101
