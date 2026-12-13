
# FLegacyUObjectTransitionEvaluator { #flegacyuobjecttransitionevaluator-1 }

```cpp
#include <ComposableCameraTransitionEvaluator.h>
```

```cpp
class FLegacyUObjectTransitionEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:287

> **Inherits:** [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1)

Compatibility bridge evaluator for Blueprint transitions and custom external C++ [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) subclasses that do not implement a native evaluator.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`FLegacyUObjectTransitionEvaluator`](#flegacyuobjecttransitionevaluator-2) | `function` | Declared here |
| [`TransitionEnabled`](#transitionenabled-1) | `function` | Declared here |
| [`EvaluateInto`](#evaluateinto-3) | `function` | Declared here |
| [`TransitionFinished`](#transitionfinished-1) | `function` | Declared here |
| [`SetTransitionTime`](#settransitiontime-1) | `function` | Declared here |
| [`ResetTransitionState`](#resettransitionstate-1) | `function` | Declared here |
| [`CloneEvaluator`](#cloneevaluator) | `function` | Declared here |
| [`AddReferencedObjects`](#addreferencedobjects-13) | `function` | Declared here |
| [`GetBlendWeightAt`](#getblendweightat-3) | `function` | Declared here |
| [`IsFinished`](#isfinished-3) | `function` | Declared here |
| [`GetRemainingTime`](#getremainingtime-1) | `function` | Declared here |
| [`GetTransitionTime`](#gettransitiontime-1) | `function` | Declared here |
| [`GetPercentage`](#getpercentage-1) | `function` | Declared here |
| [`GetLegacyUObjectTransition`](#getlegacyuobjecttransition) | `function` | Declared here |
| [`DrawTransitionDebug`](#drawtransitiondebug-3) | `function` | Declared here |
| [`OnTransitionRetired`](#ontransitionretired-1) | `function` | Declared here |
| [`TransitionObject`](#transitionobject) | `variable` | Declared here |
| [`OnTransitionFinishesDelegate`](FComposableCameraTransitionEvaluator.md#ontransitionfinishesdelegate-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`LastDebugSource`](FComposableCameraTransitionEvaluator.md#lastdebugsource-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`LastDebugTarget`](FComposableCameraTransitionEvaluator.md#lastdebugtarget-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`LastDebugBlended`](FComposableCameraTransitionEvaluator.md#lastdebugblended-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`~FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-3) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-4) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`operator=`](FComposableCameraTransitionEvaluator.md#operator-15) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-5) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`operator=`](FComposableCameraTransitionEvaluator.md#operator-16) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`TransitionEnabled`](FComposableCameraTransitionEvaluator.md#transitionenabled-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`EvaluateInto`](FComposableCameraTransitionEvaluator.md#evaluateinto-5) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`Evaluate`](FComposableCameraTransitionEvaluator.md#evaluate-8) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`TransitionFinished`](FComposableCameraTransitionEvaluator.md#transitionfinished-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`SetTransitionTime`](FComposableCameraTransitionEvaluator.md#settransitiontime-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`ResetTransitionState`](FComposableCameraTransitionEvaluator.md#resettransitionstate-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`Retire`](FComposableCameraTransitionEvaluator.md#retire-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`CloneEvaluator`](FComposableCameraTransitionEvaluator.md#cloneevaluator-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`AddReferencedObjects`](FComposableCameraTransitionEvaluator.md#addreferencedobjects-17) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetBlendWeightAt`](FComposableCameraTransitionEvaluator.md#getblendweightat-6) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`IsFinished`](FComposableCameraTransitionEvaluator.md#isfinished-4) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetRemainingTime`](FComposableCameraTransitionEvaluator.md#getremainingtime-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetTransitionTime`](FComposableCameraTransitionEvaluator.md#gettransitiontime-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetPercentage`](FComposableCameraTransitionEvaluator.md#getpercentage-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`IsFirstFrame`](FComposableCameraTransitionEvaluator.md#isfirstframe) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetTemplateTransition`](FComposableCameraTransitionEvaluator.md#gettemplatetransition) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetLegacyUObjectTransition`](FComposableCameraTransitionEvaluator.md#getlegacyuobjecttransition-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetTransitionClassFName`](FComposableCameraTransitionEvaluator.md#gettransitionclassfname) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetTransitionClassName`](FComposableCameraTransitionEvaluator.md#gettransitionclassname) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetContextOwner`](FComposableCameraTransitionEvaluator.md#getcontextowner-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetOwningPlayerCameraManager`](FComposableCameraTransitionEvaluator.md#getowningplayercameramanager-5) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetWorldContextObject`](FComposableCameraTransitionEvaluator.md#getworldcontextobject) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetWorld`](FComposableCameraTransitionEvaluator.md#getworld-5) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`CopyBaseStateFromTransitionObject`](FComposableCameraTransitionEvaluator.md#copybasestatefromtransitionobject) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`DrawTransitionDebug`](FComposableCameraTransitionEvaluator.md#drawtransitiondebug-7) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`DrawStandardTransitionDebug`](FComposableCameraTransitionEvaluator.md#drawstandardtransitiondebug-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`MakeEvaluator`](FComposableCameraTransitionEvaluator.md#makeevaluator) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`TemplateTransition`](FComposableCameraTransitionEvaluator.md#templatetransition) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`ContextOwner`](FComposableCameraTransitionEvaluator.md#contextowner-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`OwningPCM`](FComposableCameraTransitionEvaluator.md#owningpcm) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`TransitionClassFName`](FComposableCameraTransitionEvaluator.md#transitionclassfname) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`TransitionClassTraceName`](FComposableCameraTransitionEvaluator.md#transitionclasstracename-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`TransitionTime`](FComposableCameraTransitionEvaluator.md#transitiontime-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`RemainingTime`](FComposableCameraTransitionEvaluator.md#remainingtime-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`Percentage`](FComposableCameraTransitionEvaluator.md#percentage-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`bFinished`](FComposableCameraTransitionEvaluator.md#bfinished-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`bFirstFrame`](FComposableCameraTransitionEvaluator.md#bfirstframe-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`bRetired`](FComposableCameraTransitionEvaluator.md#bretired) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`InitParams`](FComposableCameraTransitionEvaluator.md#initparams-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`InitialSourceRotation`](FComposableCameraTransitionEvaluator.md#initialsourcerotation-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`InitialTargetRotation`](FComposableCameraTransitionEvaluator.md#initialtargetrotation-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`InitialRotationDelta`](FComposableCameraTransitionEvaluator.md#initialrotationdelta-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`PreviousSourceRotation`](FComposableCameraTransitionEvaluator.md#previoussourcerotation-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`PreviousTargetRotation`](FComposableCameraTransitionEvaluator.md#previoustargetrotation-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`AccumulatedSourceRotationOffset`](FComposableCameraTransitionEvaluator.md#accumulatedsourcerotationoffset-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`AccumulatedTargetRotationOffset`](FComposableCameraTransitionEvaluator.md#accumulatedtargetrotationoffset-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`bHasLockedRotationPathState`](FComposableCameraTransitionEvaluator.md#bhaslockedrotationpathstate-1) | `variable` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`OnBeginPlay`](FComposableCameraTransitionEvaluator.md#onbeginplay-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`OnEvaluate`](FComposableCameraTransitionEvaluator.md#onevaluate-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`OnTransitionFinished`](FComposableCameraTransitionEvaluator.md#ontransitionfinished) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`OnTransitionRetired`](FComposableCameraTransitionEvaluator.md#ontransitionretired-2) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`BlendPosesByLockedRotationPathInto`](FComposableCameraTransitionEvaluator.md#blendposesbylockedrotationpathinto) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`BlendPosesByLockedRotationPath`](FComposableCameraTransitionEvaluator.md#blendposesbylockedrotationpath-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`BlendRotationByLockedPath`](FComposableCameraTransitionEvaluator.md#blendrotationbylockedpath-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`ApplyLiveRotationOffsetsToBaseRotation`](FComposableCameraTransitionEvaluator.md#applyliverotationoffsetstobaserotation-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`GetInitialTargetRotation`](FComposableCameraTransitionEvaluator.md#getinitialtargetrotation-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`InitializeLockedRotationPathState`](FComposableCameraTransitionEvaluator.md#initializelockedrotationpathstate-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |
| [`UpdateLockedRotationPathState`](FComposableCameraTransitionEvaluator.md#updatelockedrotationpathstate-1) | `function` | Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) |

### Inherited from [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1)

| Kind | Name | Description |
|------|------|-------------|
| `variable` | [`OnTransitionFinishesDelegate`](FComposableCameraTransitionEvaluator.md#ontransitionfinishesdelegate-1)  |  |
| `variable` | [`LastDebugSource`](FComposableCameraTransitionEvaluator.md#lastdebugsource-1)  |  |
| `variable` | [`LastDebugTarget`](FComposableCameraTransitionEvaluator.md#lastdebugtarget-1)  |  |
| `variable` | [`LastDebugBlended`](FComposableCameraTransitionEvaluator.md#lastdebugblended-1)  |  |
| `function` | [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-2) `explicit` |  |
| `function` | [`~FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-3) `virtual` | Defaulted destructor. |
| `function` | [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-4) `inline` |  |
| `function` | [`operator=`](FComposableCameraTransitionEvaluator.md#operator-15) `inline` |  |
| `function` | [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-5)  | Defaulted constructor. |
| `function` | [`operator=`](FComposableCameraTransitionEvaluator.md#operator-16)  | Defaulted assignment operator. |
| `function` | [`TransitionEnabled`](FComposableCameraTransitionEvaluator.md#transitionenabled-2) `virtual` | Initialize transition with source poses and optional evaluation context. |
| `function` | [`EvaluateInto`](FComposableCameraTransitionEvaluator.md#evaluateinto-5) `virtual` | Evaluate one frame into OutPose without intermediate pose return-by-value copies. |
| `function` | [`Evaluate`](FComposableCameraTransitionEvaluator.md#evaluate-8) `inline` | Convenience value-returning wrapper matching [UComposableCameraTransitionBase::Evaluate](../transitions/UComposableCameraTransitionBase.md#evaluate-6). |
| `function` | [`TransitionFinished`](FComposableCameraTransitionEvaluator.md#transitionfinished-2) `virtual` |  |
| `function` | [`SetTransitionTime`](FComposableCameraTransitionEvaluator.md#settransitiontime-2) `virtual` |  |
| `function` | [`ResetTransitionState`](FComposableCameraTransitionEvaluator.md#resettransitionstate-2) `virtual` |  |
| `function` | [`Retire`](FComposableCameraTransitionEvaluator.md#retire-1) `inline` | Deterministic retirement outside GC when the owning EvaluationTree releases this blend. |
| `function` | [`CloneEvaluator`](FComposableCameraTransitionEvaluator.md#cloneevaluator-1) `virtual` `const` | Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions). |
| `function` | [`AddReferencedObjects`](FComposableCameraTransitionEvaluator.md#addreferencedobjects-17) `virtual` | Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC. |
| `function` | [`GetBlendWeightAt`](FComposableCameraTransitionEvaluator.md#getblendweightat-6) `virtual` `const` `inline` | Pure-math curve sample in [0, 1] for debug sparklines and trace channels. |
| `function` | [`IsFinished`](FComposableCameraTransitionEvaluator.md#isfinished-4) `virtual` `const` `inline` |  |
| `function` | [`GetRemainingTime`](FComposableCameraTransitionEvaluator.md#getremainingtime-2) `virtual` `const` `inline` |  |
| `function` | [`GetTransitionTime`](FComposableCameraTransitionEvaluator.md#gettransitiontime-2) `virtual` `const` `inline` |  |
| `function` | [`GetPercentage`](FComposableCameraTransitionEvaluator.md#getpercentage-2) `virtual` `const` `inline` |  |
| `function` | [`IsFirstFrame`](FComposableCameraTransitionEvaluator.md#isfirstframe) `const` `inline` |  |
| `function` | [`GetTemplateTransition`](FComposableCameraTransitionEvaluator.md#gettemplatetransition) `const` `inline` |  |
| `function` | [`GetLegacyUObjectTransition`](FComposableCameraTransitionEvaluator.md#getlegacyuobjecttransition-1) `virtual` `const` `inline` |  |
| `function` | [`GetTransitionClassFName`](FComposableCameraTransitionEvaluator.md#gettransitionclassfname) `const` `inline` |  |
| `function` | [`GetTransitionClassName`](FComposableCameraTransitionEvaluator.md#gettransitionclassname) `const` `inline` |  |
| `function` | [`GetContextOwner`](FComposableCameraTransitionEvaluator.md#getcontextowner-1) `const` `inline` |  |
| `function` | [`GetOwningPlayerCameraManager`](FComposableCameraTransitionEvaluator.md#getowningplayercameramanager-5) `const` `inline` |  |
| `function` | [`GetWorldContextObject`](FComposableCameraTransitionEvaluator.md#getworldcontextobject) `const` |  |
| `function` | [`GetWorld`](FComposableCameraTransitionEvaluator.md#getworld-5) `const` |  |
| `function` | [`CopyBaseStateFromTransitionObject`](FComposableCameraTransitionEvaluator.md#copybasestatefromtransitionobject)  |  |
| `function` | [`DrawTransitionDebug`](FComposableCameraTransitionEvaluator.md#drawtransitiondebug-7) `virtual` `const` `inline` |  |
| `function` | [`DrawStandardTransitionDebug`](FComposableCameraTransitionEvaluator.md#drawstandardtransitiondebug-1) `const` |  |
| `function` | [`MakeEvaluator`](FComposableCameraTransitionEvaluator.md#makeevaluator) `static` `inline` |  |
| `variable` | [`TemplateTransition`](FComposableCameraTransitionEvaluator.md#templatetransition)  |  |
| `variable` | [`ContextOwner`](FComposableCameraTransitionEvaluator.md#contextowner-1)  |  |
| `variable` | [`OwningPCM`](FComposableCameraTransitionEvaluator.md#owningpcm)  |  |
| `variable` | [`TransitionClassFName`](FComposableCameraTransitionEvaluator.md#transitionclassfname)  |  |
| `variable` | [`TransitionClassTraceName`](FComposableCameraTransitionEvaluator.md#transitionclasstracename-1)  |  |
| `variable` | [`TransitionTime`](FComposableCameraTransitionEvaluator.md#transitiontime-1)  |  |
| `variable` | [`RemainingTime`](FComposableCameraTransitionEvaluator.md#remainingtime-1)  |  |
| `variable` | [`Percentage`](FComposableCameraTransitionEvaluator.md#percentage-1)  |  |
| `variable` | [`bFinished`](FComposableCameraTransitionEvaluator.md#bfinished-1)  |  |
| `variable` | [`bFirstFrame`](FComposableCameraTransitionEvaluator.md#bfirstframe-1)  |  |
| `variable` | [`bRetired`](FComposableCameraTransitionEvaluator.md#bretired)  |  |
| `variable` | [`InitParams`](FComposableCameraTransitionEvaluator.md#initparams-1)  |  |
| `variable` | [`InitialSourceRotation`](FComposableCameraTransitionEvaluator.md#initialsourcerotation-1)  |  |
| `variable` | [`InitialTargetRotation`](FComposableCameraTransitionEvaluator.md#initialtargetrotation-1)  |  |
| `variable` | [`InitialRotationDelta`](FComposableCameraTransitionEvaluator.md#initialrotationdelta-1)  |  |
| `variable` | [`PreviousSourceRotation`](FComposableCameraTransitionEvaluator.md#previoussourcerotation-1)  |  |
| `variable` | [`PreviousTargetRotation`](FComposableCameraTransitionEvaluator.md#previoustargetrotation-1)  |  |
| `variable` | [`AccumulatedSourceRotationOffset`](FComposableCameraTransitionEvaluator.md#accumulatedsourcerotationoffset-1)  |  |
| `variable` | [`AccumulatedTargetRotationOffset`](FComposableCameraTransitionEvaluator.md#accumulatedtargetrotationoffset-1)  |  |
| `variable` | [`bHasLockedRotationPathState`](FComposableCameraTransitionEvaluator.md#bhaslockedrotationpathstate-1)  |  |
| `function` | [`OnBeginPlay`](FComposableCameraTransitionEvaluator.md#onbeginplay-1) `virtual` `inline` |  |
| `function` | [`OnEvaluate`](FComposableCameraTransitionEvaluator.md#onevaluate-1) `virtual` `inline` |  |
| `function` | [`OnTransitionFinished`](FComposableCameraTransitionEvaluator.md#ontransitionfinished) `virtual` `inline` |  |
| `function` | [`OnTransitionRetired`](FComposableCameraTransitionEvaluator.md#ontransitionretired-2) `virtual` `inline` |  |
| `function` | [`BlendPosesByLockedRotationPathInto`](FComposableCameraTransitionEvaluator.md#blendposesbylockedrotationpathinto) `const` |  |
| `function` | [`BlendPosesByLockedRotationPath`](FComposableCameraTransitionEvaluator.md#blendposesbylockedrotationpath-1) `const` |  |
| `function` | [`BlendRotationByLockedPath`](FComposableCameraTransitionEvaluator.md#blendrotationbylockedpath-1) `const` |  |
| `function` | [`ApplyLiveRotationOffsetsToBaseRotation`](FComposableCameraTransitionEvaluator.md#applyliverotationoffsetstobaserotation-1) `const` |  |
| `function` | [`GetInitialTargetRotation`](FComposableCameraTransitionEvaluator.md#getinitialtargetrotation-1) `const` `inline` |  |
| `function` | [`InitializeLockedRotationPathState`](FComposableCameraTransitionEvaluator.md#initializelockedrotationpathstate-1)  |  |
| `function` | [`UpdateLockedRotationPathState`](FComposableCameraTransitionEvaluator.md#updatelockedrotationpathstate-1)  |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FLegacyUObjectTransitionEvaluator`](#flegacyuobjecttransitionevaluator-2)  |  |
| `void` | [`TransitionEnabled`](#transitionenabled-1) `virtual` `override` | Initialize transition with source poses and optional evaluation context. |
| `void` | [`EvaluateInto`](#evaluateinto-3) `virtual` `override` | Evaluate one frame into OutPose without intermediate pose return-by-value copies. |
| `void` | [`TransitionFinished`](#transitionfinished-1) `virtual` `override` |  |
| `void` | [`SetTransitionTime`](#settransitiontime-1) `virtual` `override` |  |
| `void` | [`ResetTransitionState`](#resettransitionstate-1) `virtual` `override` |  |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`CloneEvaluator`](#cloneevaluator) `virtual` `const` `override` | Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions). |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-13) `virtual` `override` | Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC. |
| `float` | [`GetBlendWeightAt`](#getblendweightat-3) `virtual` `const` `override` | Pure-math curve sample in [0, 1] for debug sparklines and trace channels. |
| `bool` | [`IsFinished`](#isfinished-3) `virtual` `const` `override` |  |
| `float` | [`GetRemainingTime`](#getremainingtime-1) `virtual` `const` `override` |  |
| `float` | [`GetTransitionTime`](#gettransitiontime-1) `virtual` `const` `override` |  |
| `float` | [`GetPercentage`](#getpercentage-1) `virtual` `const` `override` |  |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`GetLegacyUObjectTransition`](#getlegacyuobjecttransition) `virtual` `const` `inline` `override` |  |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-3) `virtual` `const` `override` |  |

---

#### FLegacyUObjectTransitionEvaluator { #flegacyuobjecttransitionevaluator-2 }

```cpp
FLegacyUObjectTransitionEvaluator(const UComposableCameraTransitionBase * InSourceTransition, UObject * InContextOwner, AComposableCameraPlayerCameraManager * InOwningPCM, bool bCloneInstance)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:291

---

#### TransitionEnabled { #transitionenabled-1 }

`virtual` `override`

```cpp
virtual void TransitionEnabled(const FComposableCameraTransitionInitParams & InInitParams, UObject * InContextOwner = nullptr, AComposableCameraPlayerCameraManager * InOwningPCM = nullptr) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:297

Initialize transition with source poses and optional evaluation context.

##### Reimplements

- [`FComposableCameraTransitionEvaluator::TransitionEnabled`](FComposableCameraTransitionEvaluator.md#transitionenabled-2)

---

#### EvaluateInto { #evaluateinto-3 }

`virtual` `override`

```cpp
virtual void EvaluateInto(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, FComposableCameraPose & OutPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:302

Evaluate one frame into OutPose without intermediate pose return-by-value copies.

##### Reimplements

- [`FComposableCameraTransitionEvaluator::EvaluateInto`](FComposableCameraTransitionEvaluator.md#evaluateinto-5)

---

#### TransitionFinished { #transitionfinished-1 }

`virtual` `override`

```cpp
virtual void TransitionFinished() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:308

##### Reimplements

- [`FComposableCameraTransitionEvaluator::TransitionFinished`](FComposableCameraTransitionEvaluator.md#transitionfinished-2)

---

#### SetTransitionTime { #settransitiontime-1 }

`virtual` `override`

```cpp
virtual void SetTransitionTime(float NewTransitionTime) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:309

##### Reimplements

- [`FComposableCameraTransitionEvaluator::SetTransitionTime`](FComposableCameraTransitionEvaluator.md#settransitiontime-2)

---

#### ResetTransitionState { #resettransitionstate-1 }

`virtual` `override`

```cpp
virtual void ResetTransitionState() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:310

##### Reimplements

- [`FComposableCameraTransitionEvaluator::ResetTransitionState`](FComposableCameraTransitionEvaluator.md#resettransitionstate-2)

---

#### CloneEvaluator { #cloneevaluator }

`virtual` `const` `override`

```cpp
virtual TSharedPtr< FComposableCameraTransitionEvaluator > CloneEvaluator() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:312

Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions).

##### Reimplements

- [`FComposableCameraTransitionEvaluator::CloneEvaluator`](FComposableCameraTransitionEvaluator.md#cloneevaluator-1)

---

#### AddReferencedObjects { #addreferencedobjects-13 }

`virtual` `override`

```cpp
virtual void AddReferencedObjects(FReferenceCollector & Collector) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:313

Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC.

##### Reimplements

- [`FComposableCameraTransitionEvaluator::AddReferencedObjects`](FComposableCameraTransitionEvaluator.md#addreferencedobjects-17)

---

#### GetBlendWeightAt { #getblendweightat-3 }

`virtual` `const` `override`

```cpp
virtual float GetBlendWeightAt(float NormalizedTime) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:314

Pure-math curve sample in [0, 1] for debug sparklines and trace channels.

##### Reimplements

- [`FComposableCameraTransitionEvaluator::GetBlendWeightAt`](FComposableCameraTransitionEvaluator.md#getblendweightat-6)

---

#### IsFinished { #isfinished-3 }

`virtual` `const` `override`

```cpp
virtual bool IsFinished() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:316

##### Reimplements

- [`FComposableCameraTransitionEvaluator::IsFinished`](FComposableCameraTransitionEvaluator.md#isfinished-4)

---

#### GetRemainingTime { #getremainingtime-1 }

`virtual` `const` `override`

```cpp
virtual float GetRemainingTime() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:317

##### Reimplements

- [`FComposableCameraTransitionEvaluator::GetRemainingTime`](FComposableCameraTransitionEvaluator.md#getremainingtime-2)

---

#### GetTransitionTime { #gettransitiontime-1 }

`virtual` `const` `override`

```cpp
virtual float GetTransitionTime() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:318

##### Reimplements

- [`FComposableCameraTransitionEvaluator::GetTransitionTime`](FComposableCameraTransitionEvaluator.md#gettransitiontime-2)

---

#### GetPercentage { #getpercentage-1 }

`virtual` `const` `override`

```cpp
virtual float GetPercentage() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:319

##### Reimplements

- [`FComposableCameraTransitionEvaluator::GetPercentage`](FComposableCameraTransitionEvaluator.md#getpercentage-2)

---

#### GetLegacyUObjectTransition { #getlegacyuobjecttransition }

`virtual` `const` `inline` `override`

```cpp
virtual inline UComposableCameraTransitionBase * GetLegacyUObjectTransition() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:320

##### Reimplements

- [`FComposableCameraTransitionEvaluator::GetLegacyUObjectTransition`](FComposableCameraTransitionEvaluator.md#getlegacyuobjecttransition-1)

---

#### DrawTransitionDebug { #drawtransitiondebug-3 }

`virtual` `const` `override`

```cpp
virtual void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:323

##### Reimplements

- [`FComposableCameraTransitionEvaluator::DrawTransitionDebug`](FComposableCameraTransitionEvaluator.md#drawtransitiondebug-7)

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnTransitionRetired`](#ontransitionretired-1) `virtual` `override` |  |

---

#### OnTransitionRetired { #ontransitionretired-1 }

`virtual` `override`

```cpp
virtual void OnTransitionRetired() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:327

##### Reimplements

- [`FComposableCameraTransitionEvaluator::OnTransitionRetired`](FComposableCameraTransitionEvaluator.md#ontransitionretired-2)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`TransitionObject`](#transitionobject)  |  |

---

#### TransitionObject { #transitionobject }

```cpp
TObjectPtr< UComposableCameraTransitionBase > TransitionObject { nullptr }
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:330
