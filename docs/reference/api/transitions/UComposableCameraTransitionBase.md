
# UComposableCameraTransitionBase { #ucomposablecameratransitionbase }

```cpp
#include <ComposableCameraTransitionBase.h>
```

```cpp
class UComposableCameraTransitionBase
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:49

> **Inherits:** `UObject`
> **Subclassed by:** [`UComposableCameraCompositionPreservingTransition`](UComposableCameraCompositionPreservingTransition.md#ucomposablecameracompositionpreservingtransition), [`UComposableCameraCubicTransition`](UComposableCameraCubicTransition.md#ucomposablecameracubictransition), [`UComposableCameraCylindricalTransition`](UComposableCameraCylindricalTransition.md#ucomposablecameracylindricaltransition), [`UComposableCameraDynamicDeocclusionTransition`](UComposableCameraDynamicDeocclusionTransition.md#ucomposablecameradynamicdeocclusiontransition), [`UComposableCameraEaseTransition`](UComposableCameraEaseTransition.md#ucomposablecameraeasetransition), [`UComposableCameraInertializedTransition`](UComposableCameraInertializedTransition.md#ucomposablecamerainertializedtransition), [`UComposableCameraLinearTransition`](UComposableCameraLinearTransition.md#ucomposablecameralineartransition), [`UComposableCameraPathGuidedTransition`](UComposableCameraPathGuidedTransition.md#ucomposablecamerapathguidedtransition), [`UComposableCameraSmoothTransition`](UComposableCameraSmoothTransition.md#ucomposablecamerasmoothtransition), [`UComposableCameraSplineTransition`](UComposableCameraSplineTransition.md#ucomposablecamerasplinetransition), [`UComposableCameraViewTargetTransition`](UComposableCameraViewTargetTransition.md#ucomposablecameraviewtargettransition)

Base class for transition evaluation.

Transitions are pose-only operators: they receive source and target poses each tick, maintain their own internal blend state, and output a blended pose. They never reference cameras or Directors directly.

### Friends

| Name | Description |
|------|-------------|
| [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator)  |  |
| [`FLegacyUObjectTransitionEvaluator`](#flegacyuobjecttransitionevaluator)  |  |

---

#### FComposableCameraTransitionEvaluator { #fcomposablecameratransitionevaluator }

```cpp
friend class FComposableCameraTransitionEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:55

---

#### FLegacyUObjectTransitionEvaluator { #flegacyuobjecttransitionevaluator }

```cpp
friend class FLegacyUObjectTransitionEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:56

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnTransitionFinishes` | [`OnTransitionFinishesDelegate`](#ontransitionfinishesdelegate)  |  |
| [`FTransitionDebugSnapshot`](../structs/FTransitionDebugSnapshot.md#ftransitiondebugsnapshot) | [`LastDebugSource`](#lastdebugsource)  |  |
| [`FTransitionDebugSnapshot`](../structs/FTransitionDebugSnapshot.md#ftransitiondebugsnapshot) | [`LastDebugTarget`](#lastdebugtarget)  |  |
| [`FTransitionDebugSnapshot`](../structs/FTransitionDebugSnapshot.md#ftransitiondebugsnapshot) | [`LastDebugBlended`](#lastdebugblended)  |  |

---

#### OnTransitionFinishesDelegate { #ontransitionfinishesdelegate }

```cpp
FOnTransitionFinishes OnTransitionFinishesDelegate
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:186

---

#### LastDebugSource { #lastdebugsource }

```cpp
FTransitionDebugSnapshot LastDebugSource
```

Type: [`FTransitionDebugSnapshot`](../structs/FTransitionDebugSnapshot.md#ftransitiondebugsnapshot)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:218

---

#### LastDebugTarget { #lastdebugtarget }

```cpp
FTransitionDebugSnapshot LastDebugTarget
```

Type: [`FTransitionDebugSnapshot`](../structs/FTransitionDebugSnapshot.md#ftransitiondebugsnapshot)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:219

---

#### LastDebugBlended { #lastdebugblended }

```cpp
FTransitionDebugSnapshot LastDebugBlended
```

Type: [`FTransitionDebugSnapshot`](../structs/FTransitionDebugSnapshot.md#ftransitiondebugsnapshot)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:220

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PostInitProperties`](#postinitproperties-1) `virtual` `override` |  |
| `void` | [`BeginDestroy`](#begindestroy-3) `virtual` `override` |  |
| `bool` | [`HasNativeTransitionEvaluator`](#hasnativetransitionevaluator-1) `virtual` `const` `inline` | True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1). |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`BuildTransitionEvaluator`](#buildtransitionevaluator-1) `virtual` `const` | Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions). |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-6)  | Evaluate the transition for this frame, blending between source and target poses. |
| `void` | [`TransitionEnabled`](#transitionenabled)  | Initialize the transition with source pose data. Called once before the first Evaluate. |
| `void` | [`TransitionFinished`](#transitionfinished)  | Mark the transition as finished. |
| `void` | [`SetTransitionTime`](#settransitiontime)  |  |
| `void` | [`ResetTransitionState`](#resettransitionstate)  |  |
| [`UComposableCameraTransitionBase`](#ucomposablecameratransitionbase) * | [`CloneTransitionInstance`](#clonetransitioninstance) `const` | Duplicate this transition instance and copy all non-UPROPERTY runtime state for COW tree splits. |
| `void` | [`CopyRuntimeStateTo`](#copyruntimestateto) `virtual` `const` |  |
| `bool` | [`IsFinished`](#isfinished-2) `const` `inline` |  |
| `float` | [`GetRemainingTime`](#getremainingtime) `const` `inline` |  |
| `float` | [`GetTransitionTime`](#gettransitiontime) `const` `inline` |  |
| `float` | [`GetPercentage`](#getpercentage) `const` `inline` |  |
| `float` | [`GetBlendWeightAt`](#getblendweightat-1) `virtual` `const` `inline` | Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve. |
| `void` | [`OnTransitionRetired`](#ontransitionretired) `virtual` | Deterministic teardown hook invoked when the evaluation tree releases the last inner-node reference to this transition outside garbage collection. |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-1) `virtual` `const` `inline` | Per-transition world-space debug hook. |

---

#### PostInitProperties { #postinitproperties-1 }

`virtual` `override`

```cpp
virtual void PostInitProperties() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:58

---

#### BeginDestroy { #begindestroy-3 }

`virtual` `override`

```cpp
virtual void BeginDestroy() override
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:59

##### Reimplemented by

- [`UComposableCameraPathGuidedTransition::BeginDestroy`](UComposableCameraPathGuidedTransition.md#begindestroy-6)

---

#### HasNativeTransitionEvaluator { #hasnativetransitionevaluator-1 }

`virtual` `const` `inline`

```cpp
virtual inline bool HasNativeTransitionEvaluator() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:63

True when this exact transition class executes via a zero-UObject native [FComposableCameraTransitionEvaluator](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1).

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::HasNativeTransitionEvaluator`](UComposableCameraCompositionPreservingTransition.md#hasnativetransitionevaluator-11)
- [`UComposableCameraCubicTransition::HasNativeTransitionEvaluator`](UComposableCameraCubicTransition.md#hasnativetransitionevaluator-2)
- [`UComposableCameraCylindricalTransition::HasNativeTransitionEvaluator`](UComposableCameraCylindricalTransition.md#hasnativetransitionevaluator-8)
- [`UComposableCameraDynamicDeocclusionTransition::HasNativeTransitionEvaluator`](UComposableCameraDynamicDeocclusionTransition.md#hasnativetransitionevaluator-10)
- [`UComposableCameraEaseTransition::HasNativeTransitionEvaluator`](UComposableCameraEaseTransition.md#hasnativetransitionevaluator)
- [`UComposableCameraInertializedTransition::HasNativeTransitionEvaluator`](UComposableCameraInertializedTransition.md#hasnativetransitionevaluator-9)
- [`UComposableCameraLinearTransition::HasNativeTransitionEvaluator`](UComposableCameraLinearTransition.md#hasnativetransitionevaluator-3)
- [`UComposableCameraPathGuidedTransition::HasNativeTransitionEvaluator`](UComposableCameraPathGuidedTransition.md#hasnativetransitionevaluator-6)
- [`UComposableCameraSmoothTransition::HasNativeTransitionEvaluator`](UComposableCameraSmoothTransition.md#hasnativetransitionevaluator-4)
- [`UComposableCameraSplineTransition::HasNativeTransitionEvaluator`](UComposableCameraSplineTransition.md#hasnativetransitionevaluator-5)
- [`UComposableCameraViewTargetTransition::HasNativeTransitionEvaluator`](UComposableCameraViewTargetTransition.md#hasnativetransitionevaluator-7)

---

#### BuildTransitionEvaluator { #buildtransitionevaluator-1 }

`virtual` `const`

```cpp
virtual TSharedPtr< FComposableCameraTransitionEvaluator > BuildTransitionEvaluator(UObject * ContextOwner = nullptr, AComposableCameraPlayerCameraManager * OwningPCM = nullptr, bool bCloneLegacyUObject = true) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:66

Build a runtime transition evaluator from this authored definition (zero UObject allocation for all built-in C++ transitions).

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::BuildTransitionEvaluator`](UComposableCameraCompositionPreservingTransition.md#buildtransitionevaluator-11)
- [`UComposableCameraCubicTransition::BuildTransitionEvaluator`](UComposableCameraCubicTransition.md#buildtransitionevaluator-2)
- [`UComposableCameraCylindricalTransition::BuildTransitionEvaluator`](UComposableCameraCylindricalTransition.md#buildtransitionevaluator-8)
- [`UComposableCameraDynamicDeocclusionTransition::BuildTransitionEvaluator`](UComposableCameraDynamicDeocclusionTransition.md#buildtransitionevaluator-10)
- [`UComposableCameraEaseTransition::BuildTransitionEvaluator`](UComposableCameraEaseTransition.md#buildtransitionevaluator)
- [`UComposableCameraInertializedTransition::BuildTransitionEvaluator`](UComposableCameraInertializedTransition.md#buildtransitionevaluator-9)
- [`UComposableCameraLinearTransition::BuildTransitionEvaluator`](UComposableCameraLinearTransition.md#buildtransitionevaluator-3)
- [`UComposableCameraPathGuidedTransition::BuildTransitionEvaluator`](UComposableCameraPathGuidedTransition.md#buildtransitionevaluator-6)
- [`UComposableCameraSmoothTransition::BuildTransitionEvaluator`](UComposableCameraSmoothTransition.md#buildtransitionevaluator-4)
- [`UComposableCameraSplineTransition::BuildTransitionEvaluator`](UComposableCameraSplineTransition.md#buildtransitionevaluator-5)
- [`UComposableCameraViewTargetTransition::BuildTransitionEvaluator`](UComposableCameraViewTargetTransition.md#buildtransitionevaluator-7)

---

#### Evaluate { #evaluate-6 }

```cpp
FComposableCameraPose Evaluate(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:72

Evaluate the transition for this frame, blending between source and target poses.

---

#### TransitionEnabled { #transitionenabled }

```cpp
void TransitionEnabled(const FComposableCameraTransitionInitParams & InInitParams)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:75

Initialize the transition with source pose data. Called once before the first Evaluate.

---

#### TransitionFinished { #transitionfinished }

```cpp
void TransitionFinished()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:78

Mark the transition as finished.

---

#### SetTransitionTime { #settransitiontime }

```cpp
void SetTransitionTime(float NewTransitionTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:80

---

#### ResetTransitionState { #resettransitionstate }

```cpp
void ResetTransitionState()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:81

---

#### CloneTransitionInstance { #clonetransitioninstance }

`const`

```cpp
UComposableCameraTransitionBase * CloneTransitionInstance(UObject * NewOuter = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:84

Duplicate this transition instance and copy all non-UPROPERTY runtime state for COW tree splits.

---

#### CopyRuntimeStateTo { #copyruntimestateto }

`virtual` `const`

```cpp
virtual void CopyRuntimeStateTo(UComposableCameraTransitionBase * Target) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:85

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::CopyRuntimeStateTo`](UComposableCameraCompositionPreservingTransition.md#copyruntimestateto-5)
- [`UComposableCameraDynamicDeocclusionTransition::CopyRuntimeStateTo`](UComposableCameraDynamicDeocclusionTransition.md#copyruntimestateto-4)
- [`UComposableCameraInertializedTransition::CopyRuntimeStateTo`](UComposableCameraInertializedTransition.md#copyruntimestateto-3)
- [`UComposableCameraPathGuidedTransition::CopyRuntimeStateTo`](UComposableCameraPathGuidedTransition.md#copyruntimestateto-1)
- [`UComposableCameraViewTargetTransition::CopyRuntimeStateTo`](UComposableCameraViewTargetTransition.md#copyruntimestateto-2)

---

#### IsFinished { #isfinished-2 }

`const` `inline`

```cpp
inline bool IsFinished() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:88

---

#### GetRemainingTime { #getremainingtime }

`const` `inline`

```cpp
inline float GetRemainingTime() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:91

---

#### GetTransitionTime { #gettransitiontime }

`const` `inline`

```cpp
inline float GetTransitionTime() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:94

---

#### GetPercentage { #getpercentage }

`const` `inline`

```cpp
inline float GetPercentage() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:97

---

#### GetBlendWeightAt { #getblendweightat-1 }

`virtual` `const` `inline`

```cpp
virtual inline float GetBlendWeightAt(float NormalizedTime) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:124

Evaluate the transition's timing curve at a given normalized progress in [0, 1]. Returns the blend weight this transition would apply at that progress. I.e. the shape of its Percentage-over-duration curve.

Used exclusively by the debug panel to render a sparkline preview of the blend curve on top of the transition's progress bar. The call site is a one-per-frame-per-active-transition sample loop, so the implementation must stay cheap (no allocations, no state reads that mutate). NOT used on the runtime evaluation hot path. Real blend weight is still derived from [`Percentage`](#percentage) in [`OnEvaluate`](#onevaluate) so that per-transition state (polynomials, curves, etc.) keeps driving it.

Default implementation returns the input unchanged, giving a linear diagonal. The right fallback for transitions whose concept of "blend weight" isn't a simple scalar of normalized time (Inertialized position path, for example, is a polynomial trajectory, not a scalar lerp; showing a diagonal there still reads as "progress = time" which is accurate for its rotational / overall progression).

Concrete overrides should be pure math. No reads of [`RemainingTime`](#remainingtime), [`TransitionTime`](#transitiontime), or any internal state. Use only the `NormalizedTime` argument plus the transition's authored UPROPERTYs (Exp, bSmootherStep, EvaluationCurveType, etc.).

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::GetBlendWeightAt`](UComposableCameraCompositionPreservingTransition.md#getblendweightat-11)
- [`UComposableCameraCubicTransition::GetBlendWeightAt`](UComposableCameraCubicTransition.md#getblendweightat-2)
- [`UComposableCameraCylindricalTransition::GetBlendWeightAt`](UComposableCameraCylindricalTransition.md#getblendweightat-9)
- [`UComposableCameraDynamicDeocclusionTransition::GetBlendWeightAt`](UComposableCameraDynamicDeocclusionTransition.md#getblendweightat-10)
- [`UComposableCameraEaseTransition::GetBlendWeightAt`](UComposableCameraEaseTransition.md#getblendweightat)
- [`UComposableCameraPathGuidedTransition::GetBlendWeightAt`](UComposableCameraPathGuidedTransition.md#getblendweightat-7)
- [`UComposableCameraSmoothTransition::GetBlendWeightAt`](UComposableCameraSmoothTransition.md#getblendweightat-4)
- [`UComposableCameraSplineTransition::GetBlendWeightAt`](UComposableCameraSplineTransition.md#getblendweightat-5)
- [`UComposableCameraViewTargetTransition::GetBlendWeightAt`](UComposableCameraViewTargetTransition.md#getblendweightat-8)

---

#### OnTransitionRetired { #ontransitionretired }

`virtual`

```cpp
virtual void OnTransitionRetired()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:184

Deterministic teardown hook invoked when the evaluation tree releases the last inner-node reference to this transition outside garbage collection.

##### Reimplemented by

- [`UComposableCameraPathGuidedTransition::OnTransitionRetired`](UComposableCameraPathGuidedTransition.md#ontransitionretired-3)

---

#### DrawTransitionDebug { #drawtransitiondebug-1 }

`virtual` `const` `inline`

```cpp
virtual inline void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:245

Per-transition world-space debug hook.

Invoked from [`UComposableCameraEvaluationTree::DrawTransitionsDebug`](../core/UComposableCameraEvaluationTree.md#drawtransitionsdebug) while `CCS.Debug.Viewport` is on, once per frame for every transition that currently sits in an Inner node of the active director's tree (and, recursively, of any referenced director's tree. Inter-context blends see both sides).

Default implementation is empty. Concrete transitions override, check their own `CCS.Debug.Viewport.Transitions.<Name>` CVar, and usually call [`DrawStandardTransitionDebug`](#drawstandardtransitiondebug) plus any type-specific extras (spline curve sample, feeler rays, etc.).

Compiled out in shipping builds.

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::DrawTransitionDebug`](UComposableCameraCompositionPreservingTransition.md#drawtransitiondebug-13)
- [`UComposableCameraCubicTransition::DrawTransitionDebug`](UComposableCameraCubicTransition.md#drawtransitiondebug-2)
- [`UComposableCameraCylindricalTransition::DrawTransitionDebug`](UComposableCameraCylindricalTransition.md#drawtransitiondebug-9)
- [`UComposableCameraDynamicDeocclusionTransition::DrawTransitionDebug`](UComposableCameraDynamicDeocclusionTransition.md#drawtransitiondebug-11)
- [`UComposableCameraEaseTransition::DrawTransitionDebug`](UComposableCameraEaseTransition.md#drawtransitiondebug)
- [`UComposableCameraInertializedTransition::DrawTransitionDebug`](UComposableCameraInertializedTransition.md#drawtransitiondebug-10)
- [`UComposableCameraLinearTransition::DrawTransitionDebug`](UComposableCameraLinearTransition.md#drawtransitiondebug-4)
- [`UComposableCameraPathGuidedTransition::DrawTransitionDebug`](UComposableCameraPathGuidedTransition.md#drawtransitiondebug-8)
- [`UComposableCameraSmoothTransition::DrawTransitionDebug`](UComposableCameraSmoothTransition.md#drawtransitiondebug-5)
- [`UComposableCameraSplineTransition::DrawTransitionDebug`](UComposableCameraSplineTransition.md#drawtransitiondebug-6)

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `Draw` | [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) & | Draw sink for live viewport or trace capture. |
| `bViewerIsOutsideCamera` | `bool` | True when the player is NOT viewing through the camera (F8 eject / SIE). Overrides use this to skip gizmos that would occlude the near plane. Mostly the source/target frustum pyramids. |

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-9) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-9 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:60

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`TransitionTime`](#transitiontime)  |  |
| `float` | [`RemainingTime`](#remainingtime)  |  |
| `bool` | [`bFinished`](#bfinished)  |  |
| `bool` | [`bFirstFrame`](#bfirstframe)  |  |
| [`FComposableCameraTransitionInitParams`](../structs/FComposableCameraTransitionInitParams.md#fcomposablecameratransitioninitparams) | [`InitParams`](#initparams)  |  |
| `float` | [`Percentage`](#percentage)  |  |
| `FRotator` | [`InitialSourceRotation`](#initialsourcerotation)  |  |
| `FRotator` | [`InitialTargetRotation`](#initialtargetrotation)  |  |
| `FRotator` | [`InitialRotationDelta`](#initialrotationdelta)  |  |
| `FRotator` | [`PreviousSourceRotation`](#previoussourcerotation)  |  |
| `FRotator` | [`PreviousTargetRotation`](#previoustargetrotation)  |  |
| `FRotator` | [`AccumulatedSourceRotationOffset`](#accumulatedsourcerotationoffset)  |  |
| `FRotator` | [`AccumulatedTargetRotationOffset`](#accumulatedtargetrotationoffset)  |  |
| `bool` | [`bHasLockedRotationPathState`](#bhaslockedrotationpathstate)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`CachedPlayerCameraManager`](#cachedplayercameramanager)  |  |
| `FString` | [`TransitionClassTraceName`](#transitionclasstracename)  | Cached `GetClass()->GetName()` populated lazily at first Evaluate and reused by per-evaluate `TRACE_CPUPROFILER_EVENT_SCOPE_STR` so the dynamic Insights label doesn't allocate an FString per evaluation. The class is per-instance immutable after construction, so the lazy populate runs once over the transition's lifetime. Non-UPROPERTY because it's transient diagnostic state, not data. |

---

#### TransitionTime { #transitiontime }

```cpp
float TransitionTime { 0.5f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:279

---

#### RemainingTime { #remainingtime }

```cpp
float RemainingTime { 0.5f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:283

---

#### bFinished { #bfinished }

```cpp
bool bFinished { false }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:287

---

#### bFirstFrame { #bfirstframe }

```cpp
bool bFirstFrame { true }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:291

---

#### InitParams { #initparams }

```cpp
FComposableCameraTransitionInitParams InitParams
```

Type: [`FComposableCameraTransitionInitParams`](../structs/FComposableCameraTransitionInitParams.md#fcomposablecameratransitioninitparams)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:295

---

#### Percentage { #percentage }

```cpp
float Percentage { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:299

---

#### InitialSourceRotation { #initialsourcerotation }

```cpp
FRotator InitialSourceRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:303

---

#### InitialTargetRotation { #initialtargetrotation }

```cpp
FRotator InitialTargetRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:304

---

#### InitialRotationDelta { #initialrotationdelta }

```cpp
FRotator InitialRotationDelta { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:305

---

#### PreviousSourceRotation { #previoussourcerotation }

```cpp
FRotator PreviousSourceRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:306

---

#### PreviousTargetRotation { #previoustargetrotation }

```cpp
FRotator PreviousTargetRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:307

---

#### AccumulatedSourceRotationOffset { #accumulatedsourcerotationoffset }

```cpp
FRotator AccumulatedSourceRotationOffset { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:308

---

#### AccumulatedTargetRotationOffset { #accumulatedtargetrotationoffset }

```cpp
FRotator AccumulatedTargetRotationOffset { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:309

---

#### bHasLockedRotationPathState { #bhaslockedrotationpathstate }

```cpp
bool bHasLockedRotationPathState { false }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:310

---

#### CachedPlayerCameraManager { #cachedplayercameramanager }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > CachedPlayerCameraManager
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:311

---

#### TransitionClassTraceName { #transitionclasstracename }

```cpp
FString TransitionClassTraceName
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:319

Cached `GetClass()->GetName()` populated lazily at first Evaluate and reused by per-evaluate `TRACE_CPUPROFILER_EVENT_SCOPE_STR` so the dynamic Insights label doesn't allocate an FString per evaluation. The class is per-instance immutable after construction, so the lazy populate runs once over the transition's lifetime. Non-UPROPERTY because it's transient diagnostic state, not data.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`BlendPosesByLockedRotationPath`](#blendposesbylockedrotationpath) `const` | Blend two poses while keeping the rotation path chosen when this transition started. |
| `FRotator` | [`BlendRotationByLockedPath`](#blendrotationbylockedpath) `const` | Evaluate only the locked rotation path plus live endpoint offsets. |
| `FRotator` | [`ApplyLiveRotationOffsetsToBaseRotation`](#applyliverotationoffsetstobaserotation) `const` | Apply live endpoint rotation offsets to a transition-specific base rotation. |
| `const FRotator &` | [`GetInitialTargetRotation`](#getinitialtargetrotation) `const` `inline` |  |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager-4) `const` `inline` |  |
| `void` | [`OnBeginPlay`](#onbeginplay)  | Begin Play event. Called on the first frame of the transition, before the first OnEvaluate. <br/> |
| `void` | [`OnBeginPlay_Implementation`](#onbeginplay_implementation) `virtual` `inline` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`OnEvaluate`](#onevaluate)  | Event to customize the evaluation function for each tick. When calling this function, RemainingTime has already been decremented, and assured to not go below 0. <br/> |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`OnEvaluate_Implementation`](#onevaluate_implementation-1) `virtual` `inline` |  |
| `void` | [`OnFinished`](#onfinished-1)  | Event when the transition finishes. The base class simply sets bFinished to true. |
| `void` | [`DrawStandardTransitionDebug`](#drawstandardtransitiondebug) `const` | Shared helper that paints the canonical source / target / progress endpoint markers. Each concrete transition's override still needs to draw its OWN path polyline (straight line, arc, polynomial, spline, rail, etc.) on top of these markers. The helper is deliberately silent about path shape because that's per-transition-type. |

---

#### BlendPosesByLockedRotationPath { #blendposesbylockedrotationpath }

`const`

```cpp
FComposableCameraPose BlendPosesByLockedRotationPath(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, float TargetWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:139

Blend two poses while keeping the rotation path chosen when this transition started.

Source and target poses are still evaluated live every frame. Any rotation movement that happens after the transition starts is accumulated as an endpoint offset and faded out/in by the same blend weight. This prevents mid-transition live input on only one side from making the blend re-pick a different shortest path.

---

#### BlendRotationByLockedPath { #blendrotationbylockedpath }

`const`

```cpp
FRotator BlendRotationByLockedPath(float TargetWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:145

Evaluate only the locked rotation path plus live endpoint offsets.

---

#### ApplyLiveRotationOffsetsToBaseRotation { #applyliverotationoffsetstobaserotation }

`const`

```cpp
FRotator ApplyLiveRotationOffsetsToBaseRotation(const FRotator & BaseRotation, float TargetWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:148

Apply live endpoint rotation offsets to a transition-specific base rotation.

---

#### GetInitialTargetRotation { #getinitialtargetrotation }

`const` `inline`

```cpp
inline const FRotator & GetInitialTargetRotation() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:152

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager-4 }

`const` `inline`

```cpp
inline AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:153

---

#### OnBeginPlay { #onbeginplay }

```cpp
void OnBeginPlay(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:162

Begin Play event. Called on the first frame of the transition, before the first OnEvaluate. <br/>
Use this to construct or initialize internal parameters specialized for this type of transition. <br/>

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `DeltaTime` | `float` | World delta time. <br/> |
| `CurrentSourcePose` | const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | Current source camera pose. <br/> |
| `CurrentTargetPose` | const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | Current target camera pose. <br/> |

---

#### OnBeginPlay_Implementation { #onbeginplay_implementation }

`virtual` `inline`

```cpp
virtual inline void OnBeginPlay_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:163

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::OnBeginPlay_Implementation`](UComposableCameraCompositionPreservingTransition.md#onbeginplay_implementation-4)
- [`UComposableCameraDynamicDeocclusionTransition::OnBeginPlay_Implementation`](UComposableCameraDynamicDeocclusionTransition.md#onbeginplay_implementation-3)
- [`UComposableCameraInertializedTransition::OnBeginPlay_Implementation`](UComposableCameraInertializedTransition.md#onbeginplay_implementation-2)
- [`UComposableCameraPathGuidedTransition::OnBeginPlay_Implementation`](UComposableCameraPathGuidedTransition.md#onbeginplay_implementation-1)

---

#### OnEvaluate { #onevaluate }

```cpp
FComposableCameraPose OnEvaluate(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:172

Event to customize the evaluation function for each tick. When calling this function, RemainingTime has already been decremented, and assured to not go below 0. <br/>

**Returns**

Returns the new blended camera pose.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `DeltaTime` | `float` | World delta time. <br/> |
| `CurrentSourcePose` | const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | Current source camera pose. <br/> |
| `CurrentTargetPose` | const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | Current target camera pose. <br/> |

---

#### OnEvaluate_Implementation { #onevaluate_implementation-1 }

`virtual` `inline`

```cpp
virtual inline FComposableCameraPose OnEvaluate_Implementation(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:173

##### Reimplemented by

- [`UComposableCameraCompositionPreservingTransition::OnEvaluate_Implementation`](UComposableCameraCompositionPreservingTransition.md#onevaluate_implementation-11)
- [`UComposableCameraCubicTransition::OnEvaluate_Implementation`](UComposableCameraCubicTransition.md#onevaluate_implementation-2)
- [`UComposableCameraCylindricalTransition::OnEvaluate_Implementation`](UComposableCameraCylindricalTransition.md#onevaluate_implementation-8)
- [`UComposableCameraDynamicDeocclusionTransition::OnEvaluate_Implementation`](UComposableCameraDynamicDeocclusionTransition.md#onevaluate_implementation-10)
- [`UComposableCameraEaseTransition::OnEvaluate_Implementation`](UComposableCameraEaseTransition.md#onevaluate_implementation)
- [`UComposableCameraInertializedTransition::OnEvaluate_Implementation`](UComposableCameraInertializedTransition.md#onevaluate_implementation-9)
- [`UComposableCameraLinearTransition::OnEvaluate_Implementation`](UComposableCameraLinearTransition.md#onevaluate_implementation-3)
- [`UComposableCameraPathGuidedTransition::OnEvaluate_Implementation`](UComposableCameraPathGuidedTransition.md#onevaluate_implementation-6)
- [`UComposableCameraSmoothTransition::OnEvaluate_Implementation`](UComposableCameraSmoothTransition.md#onevaluate_implementation-4)
- [`UComposableCameraSplineTransition::OnEvaluate_Implementation`](UComposableCameraSplineTransition.md#onevaluate_implementation-5)
- [`UComposableCameraViewTargetTransition::OnEvaluate_Implementation`](UComposableCameraViewTargetTransition.md#onevaluate_implementation-7)

---

#### OnFinished { #onfinished-1 }

```cpp
void OnFinished()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:179

Event when the transition finishes. The base class simply sets bFinished to true.

---

#### DrawStandardTransitionDebug { #drawstandardtransitiondebug }

`const`

```cpp
void DrawStandardTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera, const FColor & AccentColor) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:273

Shared helper that paints the canonical source / target / progress endpoint markers. Each concrete transition's override still needs to draw its OWN path polyline (straight line, arc, polynomial, spline, rail, etc.) on top of these markers. The helper is deliberately silent about path shape because that's per-transition-type.

Always drawn (possessed play + F8 eject):

* Green sphere at LastDebugSource.Position (r = 15)
* Blue sphere at LastDebugTarget.Position (r = 15)
* AccentColor sphere at LastDebugBlended.Position (r = 20) - the actual camera position this frame. For non-linear transitions (Spline, Cylindrical, Inertialized, PathGuided) this will visibly sit off the straight source-to-target axis.

F8 / SIE only (drawn when bViewerIsOutsideCamera is true):

* Half-scale green frustum at the source pose.
* Half-scale blue frustum at the target pose.

Frustums are intentionally skipped in possessed play: the blended frustum is already drawn by the camera-level frustum path, and source/target frustums would pile up against the near plane.

AccentColor should be distinct from every node-gizmo color in the codebase (see `Docs/TechDoc.md Section 3.20.4` for the reserved-color table).

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bHasBlueprintBeginPlayOverride`](#bhasblueprintbeginplayoverride)  |  |
| `bool` | [`bHasBlueprintEvaluateOverride`](#bhasblueprintevaluateoverride)  |  |
| `bool` | [`bHasBlueprintFinishedOverride`](#bhasblueprintfinishedoverride)  |  |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`StandaloneEvaluator`](#standaloneevaluator)  | Lazy zero-UObject evaluator used only when standalone code/tests invoke Transition->[Evaluate()](#evaluate-6) directly on a built-in transition UObject. |

---

#### bHasBlueprintBeginPlayOverride { #bhasblueprintbeginplayoverride }

```cpp
bool bHasBlueprintBeginPlayOverride = false
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:322

---

#### bHasBlueprintEvaluateOverride { #bhasblueprintevaluateoverride }

```cpp
bool bHasBlueprintEvaluateOverride = false
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:323

---

#### bHasBlueprintFinishedOverride { #bhasblueprintfinishedoverride }

```cpp
bool bHasBlueprintFinishedOverride = false
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:324

---

#### StandaloneEvaluator { #standaloneevaluator }

```cpp
TSharedPtr< FComposableCameraTransitionEvaluator > StandaloneEvaluator
```

Type: TSharedPtr< [`FComposableCameraTransitionEvaluator`](../structs/FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:328

Lazy zero-UObject evaluator used only when standalone code/tests invoke Transition->[Evaluate()](#evaluate-6) directly on a built-in transition UObject.

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`CacheBlueprintDispatchFlags`](#cacheblueprintdispatchflags-1)  |  |
| `void` | [`InitializeLockedRotationPathState`](#initializelockedrotationpathstate)  |  |
| `void` | [`UpdateLockedRotationPathState`](#updatelockedrotationpathstate)  |  |

---

#### CacheBlueprintDispatchFlags { #cacheblueprintdispatchflags-1 }

```cpp
void CacheBlueprintDispatchFlags()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:325

---

#### InitializeLockedRotationPathState { #initializelockedrotationpathstate }

```cpp
void InitializeLockedRotationPathState(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:330

---

#### UpdateLockedRotationPathState { #updatelockedrotationpathstate }

```cpp
void UpdateLockedRotationPathState(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:334
