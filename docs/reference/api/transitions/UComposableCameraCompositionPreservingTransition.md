
# UComposableCameraCompositionPreservingTransition { #ucomposablecameracompositionpreservingtransition }

```cpp
#include <ComposableCameraCompositionPreservingTransition.h>
```

```cpp
class UComposableCameraCompositionPreservingTransition
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:17

> **Inherits:** [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase)

Rebuilds the source side of a transition so a moving subject keeps its transition-start composition while rotation follows a driving transition.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`DrivingTransition`](#drivingtransition-2) | `variable` | Declared here |
| [`SubjectActorSource`](#subjectactorsource) | `variable` | Declared here |
| [`SubjectActor`](#subjectactor) | `variable` | Declared here |
| [`HasNativeTransitionEvaluator`](#hasnativetransitionevaluator-11) | `function` | Declared here |
| [`BuildTransitionEvaluator`](#buildtransitionevaluator-11) | `function` | Declared here |
| [`OnBeginPlay_Implementation`](#onbeginplay_implementation-4) | `function` | Declared here |
| [`OnEvaluate_Implementation`](#onevaluate_implementation-11) | `function` | Declared here |
| [`GetBlendWeightAt`](#getblendweightat-11) | `function` | Declared here |
| [`CopyRuntimeStateTo`](#copyruntimestateto-5) | `function` | Declared here |
| [`DrawTransitionDebug`](#drawtransitiondebug-13) | `function` | Declared here |
| [`CapturedSubjectOffsetInSourceSpace`](#capturedsubjectoffsetinsourcespace) | `variable` | Declared here |
| [`bHasCapturedSubjectComposition`](#bhascapturedsubjectcomposition) | `variable` | Declared here |
| [`ResolveSubjectActor`](#resolvesubjectactor) | `function` | Declared here |
| [`CaptureInitialSubjectComposition`](#captureinitialsubjectcomposition) | `function` | Declared here |
| [`BuildCompositionPreservingPose`](#buildcompositionpreservingpose) | `function` | Declared here |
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
| TObjectPtr< [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`DrivingTransition`](#drivingtransition-2)  | Transition that drives R' and the non-rotation blend percentage. |
| [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource) | [`SubjectActorSource`](#subjectactorsource)  | Subject whose initial source-camera composition should be preserved. |
| `TObjectPtr< AActor >` | [`SubjectActor`](#subjectactor)  | Explicit subject when SubjectActorSource is ExplicitActor. |

---

#### DrivingTransition { #drivingtransition-2 }

```cpp
TObjectPtr< UComposableCameraTransitionBase > DrivingTransition { nullptr }
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:49

Transition that drives R' and the non-rotation blend percentage.

---

#### SubjectActorSource { #subjectactorsource }

```cpp
EComposableCameraActorInputSource SubjectActorSource { EComposableCameraActorInputSource::ControllerControlledPawn }
```

Type: [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:53

Subject whose initial source-camera composition should be preserved.

---

#### SubjectActor { #subjectactor }

```cpp
TObjectPtr< AActor > SubjectActor { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:57

Explicit subject when SubjectActorSource is ExplicitActor.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`HasNativeTransitionEvaluator`](#hasnativetransitionevaluator-11) `virtual` `const` `inline` `override` | True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1). |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`BuildTransitionEvaluator`](#buildtransitionevaluator-11) `virtual` `const` `override` | Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions). |
| `void` | [`OnBeginPlay_Implementation`](#onbeginplay_implementation-4) `virtual` `override` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`OnEvaluate_Implementation`](#onevaluate_implementation-11) `virtual` `override` |  |
| `float` | [`GetBlendWeightAt`](#getblendweightat-11) `virtual` `const` `override` | Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve. |
| `void` | [`CopyRuntimeStateTo`](#copyruntimestateto-5) `virtual` `const` `override` |  |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-13) `virtual` `const` `override` | Per-transition world-space debug hook. |

---

#### HasNativeTransitionEvaluator { #hasnativetransitionevaluator-11 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool HasNativeTransitionEvaluator() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:23

True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1).

##### Reimplements

- [`UComposableCameraTransitionBase::HasNativeTransitionEvaluator`](UComposableCameraTransitionBase.md#hasnativetransitionevaluator-1)

---

#### BuildTransitionEvaluator { #buildtransitionevaluator-11 }

`virtual` `const` `override`

```cpp
virtual TSharedPtr< FComposableCameraTransitionEvaluator > BuildTransitionEvaluator(UObject * ContextOwner = nullptr, AComposableCameraPlayerCameraManager * OwningPCM = nullptr, bool bCloneLegacyUObject = true) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:24

Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions).

##### Reimplements

- [`UComposableCameraTransitionBase::BuildTransitionEvaluator`](UComposableCameraTransitionBase.md#buildtransitionevaluator-1)

---

#### OnBeginPlay_Implementation { #onbeginplay_implementation-4 }

`virtual` `override`

```cpp
virtual void OnBeginPlay_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:29

##### Reimplements

- [`UComposableCameraTransitionBase::OnBeginPlay_Implementation`](UComposableCameraTransitionBase.md#onbeginplay_implementation)

---

#### OnEvaluate_Implementation { #onevaluate_implementation-11 }

`virtual` `override`

```cpp
virtual FComposableCameraPose OnEvaluate_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:34

##### Reimplements

- [`UComposableCameraTransitionBase::OnEvaluate_Implementation`](UComposableCameraTransitionBase.md#onevaluate_implementation-1)

---

#### GetBlendWeightAt { #getblendweightat-11 }

`virtual` `const` `override`

```cpp
virtual float GetBlendWeightAt(float NormalizedTime) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:39

Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve.

Used exclusively by the debug panel to render a sparkline preview of the blend curve on top of the transition's progress bar. The call site is a one-per-frame-per-active-transition sample loop, so the implementation must stay cheap (no allocations, no state reads that mutate). NOT used on the runtime evaluation hot path. Real blend weight is still derived from [`Percentage`](UComposableCameraTransitionBase.md#percentage) in [`OnEvaluate`](UComposableCameraTransitionBase.md#onevaluate) so that per-transition state (polynomials, curves, etc.) keeps driving it.

Default implementation returns the input unchanged, giving a linear diagonal. The right fallback for transitions whose concept of "blend weight" isn't a simple scalar of normalized time (Inertialized position path, for example, is a polynomial trajectory, not a scalar lerp; showing a diagonal there still reads as "progress = time" which is accurate for its rotational / overall progression).

Concrete overrides should be pure math. No reads of [`RemainingTime`](UComposableCameraTransitionBase.md#remainingtime), [`TransitionTime`](UComposableCameraTransitionBase.md#transitiontime), or any internal state. Use only the `NormalizedTime` argument plus the transition's authored UPROPERTYs (Exp, bSmootherStep, EvaluationCurveType, etc.).

##### Reimplements

- [`UComposableCameraTransitionBase::GetBlendWeightAt`](UComposableCameraTransitionBase.md#getblendweightat-1)

---

#### CopyRuntimeStateTo { #copyruntimestateto-5 }

`virtual` `const` `override`

```cpp
virtual void CopyRuntimeStateTo(UComposableCameraTransitionBase * Target) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:40

##### Reimplements

- [`UComposableCameraTransitionBase::CopyRuntimeStateTo`](UComposableCameraTransitionBase.md#copyruntimestateto)

---

#### DrawTransitionDebug { #drawtransitiondebug-13 }

`virtual` `const` `override`

```cpp
virtual void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:43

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

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`CapturedSubjectOffsetInSourceSpace`](#capturedsubjectoffsetinsourcespace)  |  |
| `bool` | [`bHasCapturedSubjectComposition`](#bhascapturedsubjectcomposition)  |  |

---

#### CapturedSubjectOffsetInSourceSpace { #capturedsubjectoffsetinsourcespace }

```cpp
FVector CapturedSubjectOffsetInSourceSpace { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:70

---

#### bHasCapturedSubjectComposition { #bhascapturedsubjectcomposition }

```cpp
bool bHasCapturedSubjectComposition { false }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:71

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `AActor *` | [`ResolveSubjectActor`](#resolvesubjectactor) `const` |  |
| `bool` | [`CaptureInitialSubjectComposition`](#captureinitialsubjectcomposition)  |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`BuildCompositionPreservingPose`](#buildcompositionpreservingpose) `const` |  |

---

#### ResolveSubjectActor { #resolvesubjectactor }

`const`

```cpp
AActor * ResolveSubjectActor() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:60

---

#### CaptureInitialSubjectComposition { #captureinitialsubjectcomposition }

```cpp
bool CaptureInitialSubjectComposition(const FComposableCameraPose & CurrentSourcePose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:61

---

#### BuildCompositionPreservingPose { #buildcompositionpreservingpose }

`const`

```cpp
FComposableCameraPose BuildCompositionPreservingPose(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, const FVector & CurrentSubjectLocation, const FRotator & DrivingRotation, float BlendWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraCompositionPreservingTransition.h:62
