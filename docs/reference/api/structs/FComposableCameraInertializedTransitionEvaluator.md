
# FComposableCameraInertializedTransitionEvaluator { #fcomposablecamerainertializedtransitionevaluator }

```cpp
#include <ComposableCameraInertializedTransition.h>
```

```cpp
class FComposableCameraInertializedTransitionEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:322

> **Inherits:** [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1)

Zero-UObject runtime evaluator for [UComposableCameraInertializedTransition](../transitions/UComposableCameraInertializedTransition.md#ucomposablecamerainertializedtransition). Also embedded directly by value inside FPathGuidedTransitionEvaluator for Enter/Exit rail blends.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`FComposableCameraInertializedTransitionEvaluator`](#fcomposablecamerainertializedtransitionevaluator-1) | `function` | Declared here |
| [`CloneEvaluator`](#cloneevaluator-2) | `function` | Declared here |
| [`AddReferencedObjects`](#addreferencedobjects-20) | `function` | Declared here |
| [`DrawTransitionDebug`](#drawtransitiondebug-12) | `function` | Declared here |
| [`OnBeginPlay`](#onbeginplay-2) | `function` | Declared here |
| [`OnEvaluate`](#onevaluate-2) | `function` | Declared here |
| [`bAutoTransitionTime`](#bautotransitiontime-1) | `variable` | Declared here |
| [`MaxAcceleration`](#maxacceleration-1) | `variable` | Declared here |
| [`AdditiveCurve`](#additivecurve-1) | `variable` | Declared here |
| [`AdditiveCurveWeight`](#additivecurveweight-1) | `variable` | Declared here |
| [`AdditiveCurveShape`](#additivecurveshape-1) | `variable` | Declared here |
| [`RotationalInertializer`](#rotationalinertializer-1) | `variable` | Declared here |
| [`PositionalInertializer`](#positionalinertializer-1) | `variable` | Declared here |
| [`DebugPathOffsets`](#debugpathoffsets-1) | `variable` | Declared here |
| [`ComputeActualBlendTime`](#computeactualblendtime) | `function` | Declared here |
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
|  | [`FComposableCameraInertializedTransitionEvaluator`](#fcomposablecamerainertializedtransitionevaluator-1)  |  |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`CloneEvaluator`](#cloneevaluator-2) `virtual` `const` `override` | Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions). |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-20) `virtual` `override` | Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC. |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-12) `virtual` `const` `override` |  |

---

#### FComposableCameraInertializedTransitionEvaluator { #fcomposablecamerainertializedtransitionevaluator-1 }

```cpp
FComposableCameraInertializedTransitionEvaluator(const UComposableCameraInertializedTransition * InTemplate = nullptr, UObject * InContextOwner = nullptr, AComposableCameraPlayerCameraManager * InOwningPCM = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:326

---

#### CloneEvaluator { #cloneevaluator-2 }

`virtual` `const` `override`

```cpp
virtual TSharedPtr< FComposableCameraTransitionEvaluator > CloneEvaluator() const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:331

Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions).

##### Reimplements

- [`FComposableCameraTransitionEvaluator::CloneEvaluator`](FComposableCameraTransitionEvaluator.md#cloneevaluator-1)

---

#### AddReferencedObjects { #addreferencedobjects-20 }

`virtual` `override`

```cpp
virtual void AddReferencedObjects(FReferenceCollector & Collector) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:332

Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC.

##### Reimplements

- [`FComposableCameraTransitionEvaluator::AddReferencedObjects`](FComposableCameraTransitionEvaluator.md#addreferencedobjects-17)

---

#### DrawTransitionDebug { #drawtransitiondebug-12 }

`virtual` `const` `override`

```cpp
virtual void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:335

##### Reimplements

- [`FComposableCameraTransitionEvaluator::DrawTransitionDebug`](FComposableCameraTransitionEvaluator.md#drawtransitiondebug-7)

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnBeginPlay`](#onbeginplay-2) `virtual` `override` |  |
| `void` | [`OnEvaluate`](#onevaluate-2) `virtual` `override` |  |

---

#### OnBeginPlay { #onbeginplay-2 }

`virtual` `override`

```cpp
virtual void OnBeginPlay(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:339

##### Reimplements

- [`FComposableCameraTransitionEvaluator::OnBeginPlay`](FComposableCameraTransitionEvaluator.md#onbeginplay-1)

---

#### OnEvaluate { #onevaluate-2 }

`virtual` `override`

```cpp
virtual void OnEvaluate(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, FComposableCameraPose & OutPose) override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:344

##### Reimplements

- [`FComposableCameraTransitionEvaluator::OnEvaluate`](FComposableCameraTransitionEvaluator.md#onevaluate-1)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bAutoTransitionTime`](#bautotransitiontime-1)  |  |
| `float` | [`MaxAcceleration`](#maxacceleration-1)  |  |
| `TObjectPtr< UCurveFloat >` | [`AdditiveCurve`](#additivecurve-1)  |  |
| `float` | [`AdditiveCurveWeight`](#additivecurveweight-1)  |  |
| `float` | [`AdditiveCurveShape`](#additivecurveshape-1)  |  |
| [`ComposableCameraInitializer`](../helpers/ComposableCameraInitializer.md#composablecamerainitializer)< FRotator, [`ComposableCameraRotationalInertializer`](../helpers/ComposableCameraRotationalInertializer.md#composablecamerarotationalinertializer) > | [`RotationalInertializer`](#rotationalinertializer-1)  |  |
| [`ComposableCameraInitializer`](../helpers/ComposableCameraInitializer.md#composablecamerainitializer)< FVector, [`ComposableCameraIndependentPositionalInertializer`](../helpers/ComposableCameraIndependentPositionalInertializer.md#composablecameraindependentpositionalinertializer) > | [`PositionalInertializer`](#positionalinertializer-1)  |  |
| `TArray< FVector, TInlineAllocator< 33 > >` | [`DebugPathOffsets`](#debugpathoffsets-1)  |  |

---

#### bAutoTransitionTime { #bautotransitiontime-1 }

```cpp
bool bAutoTransitionTime = false
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:358

---

#### MaxAcceleration { #maxacceleration-1 }

```cpp
float MaxAcceleration = 100.f
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:359

---

#### AdditiveCurve { #additivecurve-1 }

```cpp
TObjectPtr< UCurveFloat > AdditiveCurve = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:360

---

#### AdditiveCurveWeight { #additivecurveweight-1 }

```cpp
float AdditiveCurveWeight = 0.5f
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:361

---

#### AdditiveCurveShape { #additivecurveshape-1 }

```cpp
float AdditiveCurveShape = 10.f
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:362

---

#### RotationalInertializer { #rotationalinertializer-1 }

```cpp
ComposableCameraInitializer< FRotator, ComposableCameraRotationalInertializer > RotationalInertializer
```

Type: [`ComposableCameraInitializer`](../helpers/ComposableCameraInitializer.md#composablecamerainitializer)< FRotator, [`ComposableCameraRotationalInertializer`](../helpers/ComposableCameraRotationalInertializer.md#composablecamerarotationalinertializer) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:364

---

#### PositionalInertializer { #positionalinertializer-1 }

```cpp
ComposableCameraInitializer< FVector, ComposableCameraIndependentPositionalInertializer > PositionalInertializer
```

Type: [`ComposableCameraInitializer`](../helpers/ComposableCameraInitializer.md#composablecamerainitializer)< FVector, [`ComposableCameraIndependentPositionalInertializer`](../helpers/ComposableCameraIndependentPositionalInertializer.md#composablecameraindependentpositionalinertializer) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:365

---

#### DebugPathOffsets { #debugpathoffsets-1 }

```cpp
TArray< FVector, TInlineAllocator< 33 > > DebugPathOffsets
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:368

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`ComputeActualBlendTime`](#computeactualblendtime) `const` |  |

---

#### ComputeActualBlendTime { #computeactualblendtime }

`const`

```cpp
float ComputeActualBlendTime(float InDeltaTime, const FComposableCameraPose & LastSourceCameraPose, const FComposableCameraPose & ThisSourceCameraPose, const FComposableCameraPose & CurrentTargetPose) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraInertializedTransition.h:351
