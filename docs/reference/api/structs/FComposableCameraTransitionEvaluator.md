
# FComposableCameraTransitionEvaluator { #fcomposablecameratransitionevaluator-1 }

```cpp
#include <ComposableCameraTransitionEvaluator.h>
```

```cpp
class FComposableCameraTransitionEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:27

> **Subclassed by:** [`FComposableCameraInertializedTransitionEvaluator`](FComposableCameraInertializedTransitionEvaluator.md#fcomposablecamerainertializedtransitionevaluator), [`FLegacyUObjectTransitionEvaluator`](FLegacyUObjectTransitionEvaluator.md#flegacyuobjecttransitionevaluator-1)

Non-UObject runtime evaluator for camera pose transitions.

Separates immutable authored transition assets (`const UComposableCameraTransitionBase`) from per-blend mutable state ([`RemainingTime`](#remainingtime-1), [`Percentage`](#percentage-1), locked rotation path, polynomials, spline curves, feeler offsets), eliminating all `DuplicateObject` and `NewObject` UObject allocations on camera switches, context pushes/pops, `SetViewTarget`, and Copy-On-Write `EvaluationTree` snapshots.

Blueprint or custom external C++ [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) subclasses that do not override `BuildTransitionEvaluator` automatically route through [`FLegacyUObjectTransitionEvaluator`](FLegacyUObjectTransitionEvaluator.md#flegacyuobjecttransitionevaluator-1).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnTransitionFinishes` | [`OnTransitionFinishesDelegate`](#ontransitionfinishesdelegate-1)  |  |
| [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot) | [`LastDebugSource`](#lastdebugsource-1)  |  |
| [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot) | [`LastDebugTarget`](#lastdebugtarget-1)  |  |
| [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot) | [`LastDebugBlended`](#lastdebugblended-1)  |  |

---

#### OnTransitionFinishesDelegate { #ontransitionfinishesdelegate-1 }

```cpp
FOnTransitionFinishes OnTransitionFinishesDelegate
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:197

---

#### LastDebugSource { #lastdebugsource-1 }

```cpp
UComposableCameraTransitionBase::FTransitionDebugSnapshot LastDebugSource
```

Type: [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:200

---

#### LastDebugTarget { #lastdebugtarget-1 }

```cpp
UComposableCameraTransitionBase::FTransitionDebugSnapshot LastDebugTarget
```

Type: [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:201

---

#### LastDebugBlended { #lastdebugblended-1 }

```cpp
UComposableCameraTransitionBase::FTransitionDebugSnapshot LastDebugBlended
```

Type: [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:202

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-2) `explicit` |  |
|  | [`~FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-3) `virtual` | Defaulted destructor. |
|  | [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-4) `inline` |  |
| [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-1) & | [`operator=`](#operator-15) `inline` |  |
|  | [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-5)  | Defaulted constructor. |
| [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-1) & | [`operator=`](#operator-16)  | Defaulted assignment operator. |
| `void` | [`TransitionEnabled`](#transitionenabled-2) `virtual` | Initialize transition with source poses and optional evaluation context. |
| `void` | [`EvaluateInto`](#evaluateinto-5) `virtual` | Evaluate one frame into OutPose without intermediate pose return-by-value copies. |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-8) `inline` | Convenience value-returning wrapper matching [UComposableCameraTransitionBase::Evaluate](../transitions/UComposableCameraTransitionBase.md#evaluate-6). |
| `void` | [`TransitionFinished`](#transitionfinished-2) `virtual` |  |
| `void` | [`SetTransitionTime`](#settransitiontime-2) `virtual` |  |
| `void` | [`ResetTransitionState`](#resettransitionstate-2) `virtual` |  |
| `void` | [`Retire`](#retire-1) `inline` | Deterministic retirement outside GC when the owning EvaluationTree releases this blend. |
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](#fcomposablecameratransitionevaluator-1) > | [`CloneEvaluator`](#cloneevaluator-1) `virtual` `const` | Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions). |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-17) `virtual` | Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC. |
| `float` | [`GetBlendWeightAt`](#getblendweightat-6) `virtual` `const` `inline` | Pure-math curve sample in [0, 1] for debug sparklines and trace channels. |
| `bool` | [`IsFinished`](#isfinished-4) `virtual` `const` `inline` |  |
| `float` | [`GetRemainingTime`](#getremainingtime-2) `virtual` `const` `inline` |  |
| `float` | [`GetTransitionTime`](#gettransitiontime-2) `virtual` `const` `inline` |  |
| `float` | [`GetPercentage`](#getpercentage-2) `virtual` `const` `inline` |  |
| `bool` | [`IsFirstFrame`](#isfirstframe) `const` `inline` |  |
| const [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`GetTemplateTransition`](#gettemplatetransition) `const` `inline` |  |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`GetLegacyUObjectTransition`](#getlegacyuobjecttransition-1) `virtual` `const` `inline` |  |
| `FName` | [`GetTransitionClassFName`](#gettransitionclassfname) `const` `inline` |  |
| `const FString &` | [`GetTransitionClassName`](#gettransitionclassname) `const` `inline` |  |
| `UObject *` | [`GetContextOwner`](#getcontextowner-1) `const` `inline` |  |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager-5) `const` `inline` |  |
| `const UObject *` | [`GetWorldContextObject`](#getworldcontextobject) `const` |  |
| `UWorld *` | [`GetWorld`](#getworld-5) `const` |  |
| `void` | [`CopyBaseStateFromTransitionObject`](#copybasestatefromtransitionobject)  |  |
| `void` | [`DrawTransitionDebug`](#drawtransitiondebug-7) `virtual` `const` `inline` |  |
| `void` | [`DrawStandardTransitionDebug`](#drawstandardtransitiondebug-1) `const` |  |

---

#### FComposableCameraTransitionEvaluator { #fcomposablecameratransitionevaluator-2 }

`explicit`

```cpp
explicit FComposableCameraTransitionEvaluator(const UComposableCameraTransitionBase * InTemplateTransition = nullptr, UObject * InContextOwner = nullptr, AComposableCameraPlayerCameraManager * InOwningPCM = nullptr, const UClass * ExplicitTransitionClass = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:51

---

#### ~FComposableCameraTransitionEvaluator { #fcomposablecameratransitionevaluator-3 }

`virtual`

```cpp
virtual ~FComposableCameraTransitionEvaluator() = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:57

Defaulted destructor.

---

#### FComposableCameraTransitionEvaluator { #fcomposablecameratransitionevaluator-4 }

`inline`

```cpp
inline FComposableCameraTransitionEvaluator(const FComposableCameraTransitionEvaluator & Other)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:59

---

#### operator= { #operator-15 }

`inline`

```cpp
inline FComposableCameraTransitionEvaluator & operator=(const FComposableCameraTransitionEvaluator & Other)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:91

---

#### FComposableCameraTransitionEvaluator { #fcomposablecameratransitionevaluator-5 }

```cpp
FComposableCameraTransitionEvaluator(FComposableCameraTransitionEvaluator &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:125

Defaulted constructor.

---

#### operator= { #operator-16 }

```cpp
FComposableCameraTransitionEvaluator & operator=(FComposableCameraTransitionEvaluator &&) = default
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:126

Defaulted assignment operator.

---

#### TransitionEnabled { #transitionenabled-2 }

`virtual`

```cpp
virtual void TransitionEnabled(const FComposableCameraTransitionInitParams & InInitParams, UObject * InContextOwner = nullptr, AComposableCameraPlayerCameraManager * InOwningPCM = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:129

Initialize transition with source poses and optional evaluation context.

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::TransitionEnabled`](FLegacyUObjectTransitionEvaluator.md#transitionenabled-1)

---

#### EvaluateInto { #evaluateinto-5 }

`virtual`

```cpp
virtual void EvaluateInto(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:135

Evaluate one frame into OutPose without intermediate pose return-by-value copies.

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::EvaluateInto`](FLegacyUObjectTransitionEvaluator.md#evaluateinto-3)

---

#### Evaluate { #evaluate-8 }

`inline`

```cpp
inline FComposableCameraPose Evaluate(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:142

Convenience value-returning wrapper matching [UComposableCameraTransitionBase::Evaluate](../transitions/UComposableCameraTransitionBase.md#evaluate-6).

---

#### TransitionFinished { #transitionfinished-2 }

`virtual`

```cpp
virtual void TransitionFinished()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:152

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::TransitionFinished`](FLegacyUObjectTransitionEvaluator.md#transitionfinished-1)

---

#### SetTransitionTime { #settransitiontime-2 }

`virtual`

```cpp
virtual void SetTransitionTime(float NewTransitionTime)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:153

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::SetTransitionTime`](FLegacyUObjectTransitionEvaluator.md#settransitiontime-1)

---

#### ResetTransitionState { #resettransitionstate-2 }

`virtual`

```cpp
virtual void ResetTransitionState()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:154

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::ResetTransitionState`](FLegacyUObjectTransitionEvaluator.md#resettransitionstate-1)

---

#### Retire { #retire-1 }

`inline`

```cpp
inline void Retire()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:157

Deterministic retirement outside GC when the owning EvaluationTree releases this blend.

---

#### CloneEvaluator { #cloneevaluator-1 }

`virtual` `const`

```cpp
virtual TSharedPtr< FComposableCameraTransitionEvaluator > CloneEvaluator() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:167

Pure C++ deep clone for Copy-On-Write EvaluationTree subtree splits (zero UObject allocation for built-in transitions).

##### Reimplemented by

- [`FComposableCameraInertializedTransitionEvaluator::CloneEvaluator`](FComposableCameraInertializedTransitionEvaluator.md#cloneevaluator-2)
- [`FLegacyUObjectTransitionEvaluator::CloneEvaluator`](FLegacyUObjectTransitionEvaluator.md#cloneevaluator)

---

#### AddReferencedObjects { #addreferencedobjects-17 }

`virtual`

```cpp
virtual void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:170

Report any UObject references (authored template, curves, explicit actors, rails, or legacy UObject fallback) to GC.

##### Reimplemented by

- [`FComposableCameraInertializedTransitionEvaluator::AddReferencedObjects`](FComposableCameraInertializedTransitionEvaluator.md#addreferencedobjects-20)
- [`FLegacyUObjectTransitionEvaluator::AddReferencedObjects`](FLegacyUObjectTransitionEvaluator.md#addreferencedobjects-13)

---

#### GetBlendWeightAt { #getblendweightat-6 }

`virtual` `const` `inline`

```cpp
virtual inline float GetBlendWeightAt(float NormalizedTime) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:173

Pure-math curve sample in [0, 1] for debug sparklines and trace channels.

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::GetBlendWeightAt`](FLegacyUObjectTransitionEvaluator.md#getblendweightat-3)

---

#### IsFinished { #isfinished-4 }

`virtual` `const` `inline`

```cpp
virtual inline bool IsFinished() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:178

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::IsFinished`](FLegacyUObjectTransitionEvaluator.md#isfinished-3)

---

#### GetRemainingTime { #getremainingtime-2 }

`virtual` `const` `inline`

```cpp
virtual inline float GetRemainingTime() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:179

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::GetRemainingTime`](FLegacyUObjectTransitionEvaluator.md#getremainingtime-1)

---

#### GetTransitionTime { #gettransitiontime-2 }

`virtual` `const` `inline`

```cpp
virtual inline float GetTransitionTime() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:180

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::GetTransitionTime`](FLegacyUObjectTransitionEvaluator.md#gettransitiontime-1)

---

#### GetPercentage { #getpercentage-2 }

`virtual` `const` `inline`

```cpp
virtual inline float GetPercentage() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:181

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::GetPercentage`](FLegacyUObjectTransitionEvaluator.md#getpercentage-1)

---

#### IsFirstFrame { #isfirstframe }

`const` `inline`

```cpp
inline bool IsFirstFrame() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:182

---

#### GetTemplateTransition { #gettemplatetransition }

`const` `inline`

```cpp
inline const UComposableCameraTransitionBase * GetTemplateTransition() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:184

---

#### GetLegacyUObjectTransition { #getlegacyuobjecttransition-1 }

`virtual` `const` `inline`

```cpp
virtual inline UComposableCameraTransitionBase * GetLegacyUObjectTransition() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:185

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::GetLegacyUObjectTransition`](FLegacyUObjectTransitionEvaluator.md#getlegacyuobjecttransition)

---

#### GetTransitionClassFName { #gettransitionclassfname }

`const` `inline`

```cpp
inline FName GetTransitionClassFName() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:187

---

#### GetTransitionClassName { #gettransitionclassname }

`const` `inline`

```cpp
inline const FString & GetTransitionClassName() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:188

---

#### GetContextOwner { #getcontextowner-1 }

`const` `inline`

```cpp
inline UObject * GetContextOwner() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:190

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager-5 }

`const` `inline`

```cpp
inline AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:191

---

#### GetWorldContextObject { #getworldcontextobject }

`const`

```cpp
const UObject * GetWorldContextObject() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:192

---

#### GetWorld { #getworld-5 }

`const`

```cpp
UWorld * GetWorld() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:193

---

#### CopyBaseStateFromTransitionObject { #copybasestatefromtransitionobject }

```cpp
void CopyBaseStateFromTransitionObject(const UComposableCameraTransitionBase & SourceObject)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:195

---

#### DrawTransitionDebug { #drawtransitiondebug-7 }

`virtual` `const` `inline`

```cpp
virtual inline void DrawTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:204

##### Reimplemented by

- [`FComposableCameraInertializedTransitionEvaluator::DrawTransitionDebug`](FComposableCameraInertializedTransitionEvaluator.md#drawtransitiondebug-12)
- [`FLegacyUObjectTransitionEvaluator::DrawTransitionDebug`](FLegacyUObjectTransitionEvaluator.md#drawtransitiondebug-3)

---

#### DrawStandardTransitionDebug { #drawstandardtransitiondebug-1 }

`const`

```cpp
void DrawStandardTransitionDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera, const FColor & AccentColor) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:205

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `TSharedPtr< EvaluatorType >` | [`MakeEvaluator`](#makeevaluator) `static` `inline` |  |

---

#### MakeEvaluator { #makeevaluator }

`static` `inline`

```cpp
template<typename EvaluatorType, typename... ArgTypes> static inline TSharedPtr< EvaluatorType > MakeEvaluator(ArgTypes &&... Args)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:46

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< const [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`TemplateTransition`](#templatetransition)  |  |
| `TWeakObjectPtr< UObject >` | [`ContextOwner`](#contextowner-1)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`OwningPCM`](#owningpcm)  |  |
| `FName` | [`TransitionClassFName`](#transitionclassfname)  |  |
| `FString` | [`TransitionClassTraceName`](#transitionclasstracename-1)  |  |
| `float` | [`TransitionTime`](#transitiontime-1)  |  |
| `float` | [`RemainingTime`](#remainingtime-1)  |  |
| `float` | [`Percentage`](#percentage-1)  |  |
| `bool` | [`bFinished`](#bfinished-1)  |  |
| `bool` | [`bFirstFrame`](#bfirstframe-1)  |  |
| `bool` | [`bRetired`](#bretired)  |  |
| [`FComposableCameraTransitionInitParams`](FComposableCameraTransitionInitParams.md#fcomposablecameratransitioninitparams) | [`InitParams`](#initparams-1)  |  |
| `FRotator` | [`InitialSourceRotation`](#initialsourcerotation-1)  |  |
| `FRotator` | [`InitialTargetRotation`](#initialtargetrotation-1)  |  |
| `FRotator` | [`InitialRotationDelta`](#initialrotationdelta-1)  |  |
| `FRotator` | [`PreviousSourceRotation`](#previoussourcerotation-1)  |  |
| `FRotator` | [`PreviousTargetRotation`](#previoustargetrotation-1)  |  |
| `FRotator` | [`AccumulatedSourceRotationOffset`](#accumulatedsourcerotationoffset-1)  |  |
| `FRotator` | [`AccumulatedTargetRotationOffset`](#accumulatedtargetrotationoffset-1)  |  |
| `bool` | [`bHasLockedRotationPathState`](#bhaslockedrotationpathstate-1)  |  |

---

#### TemplateTransition { #templatetransition }

```cpp
TObjectPtr< const UComposableCameraTransitionBase > TemplateTransition { nullptr }
```

Type: TObjectPtr< const [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:257

---

#### ContextOwner { #contextowner-1 }

```cpp
TWeakObjectPtr< UObject > ContextOwner
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:258

---

#### OwningPCM { #owningpcm }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > OwningPCM
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:259

---

#### TransitionClassFName { #transitionclassfname }

```cpp
FName TransitionClassFName { NAME_None }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:261

---

#### TransitionClassTraceName { #transitionclasstracename-1 }

```cpp
FString TransitionClassTraceName
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:262

---

#### TransitionTime { #transitiontime-1 }

```cpp
float TransitionTime { 0.5f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:264

---

#### RemainingTime { #remainingtime-1 }

```cpp
float RemainingTime { 0.5f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:265

---

#### Percentage { #percentage-1 }

```cpp
float Percentage { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:266

---

#### bFinished { #bfinished-1 }

```cpp
bool bFinished { false }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:267

---

#### bFirstFrame { #bfirstframe-1 }

```cpp
bool bFirstFrame { true }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:268

---

#### bRetired { #bretired }

```cpp
bool bRetired { false }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:269

---

#### InitParams { #initparams-1 }

```cpp
FComposableCameraTransitionInitParams InitParams
```

Type: [`FComposableCameraTransitionInitParams`](FComposableCameraTransitionInitParams.md#fcomposablecameratransitioninitparams)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:271

---

#### InitialSourceRotation { #initialsourcerotation-1 }

```cpp
FRotator InitialSourceRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:273

---

#### InitialTargetRotation { #initialtargetrotation-1 }

```cpp
FRotator InitialTargetRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:274

---

#### InitialRotationDelta { #initialrotationdelta-1 }

```cpp
FRotator InitialRotationDelta { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:275

---

#### PreviousSourceRotation { #previoussourcerotation-1 }

```cpp
FRotator PreviousSourceRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:276

---

#### PreviousTargetRotation { #previoustargetrotation-1 }

```cpp
FRotator PreviousTargetRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:277

---

#### AccumulatedSourceRotationOffset { #accumulatedsourcerotationoffset-1 }

```cpp
FRotator AccumulatedSourceRotationOffset { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:278

---

#### AccumulatedTargetRotationOffset { #accumulatedtargetrotationoffset-1 }

```cpp
FRotator AccumulatedTargetRotationOffset { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:279

---

#### bHasLockedRotationPathState { #bhaslockedrotationpathstate-1 }

```cpp
bool bHasLockedRotationPathState { false }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:280

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnBeginPlay`](#onbeginplay-1) `virtual` `inline` |  |
| `void` | [`OnEvaluate`](#onevaluate-1) `virtual` `inline` |  |
| `void` | [`OnTransitionFinished`](#ontransitionfinished) `virtual` `inline` |  |
| `void` | [`OnTransitionRetired`](#ontransitionretired-2) `virtual` `inline` |  |
| `void` | [`BlendPosesByLockedRotationPathInto`](#blendposesbylockedrotationpathinto) `const` |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`BlendPosesByLockedRotationPath`](#blendposesbylockedrotationpath-1) `const` |  |
| `FRotator` | [`BlendRotationByLockedPath`](#blendrotationbylockedpath-1) `const` |  |
| `FRotator` | [`ApplyLiveRotationOffsetsToBaseRotation`](#applyliverotationoffsetstobaserotation-1) `const` |  |
| `const FRotator &` | [`GetInitialTargetRotation`](#getinitialtargetrotation-1) `const` `inline` |  |
| `void` | [`InitializeLockedRotationPathState`](#initializelockedrotationpathstate-1)  |  |
| `void` | [`UpdateLockedRotationPathState`](#updatelockedrotationpathstate-1)  |  |

---

#### OnBeginPlay { #onbeginplay-1 }

`virtual` `inline`

```cpp
virtual inline void OnBeginPlay(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:212

##### Reimplemented by

- [`FComposableCameraInertializedTransitionEvaluator::OnBeginPlay`](FComposableCameraInertializedTransitionEvaluator.md#onbeginplay-2)

---

#### OnEvaluate { #onevaluate-1 }

`virtual` `inline`

```cpp
virtual inline void OnEvaluate(float DeltaTime, const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:217

##### Reimplemented by

- [`FComposableCameraInertializedTransitionEvaluator::OnEvaluate`](FComposableCameraInertializedTransitionEvaluator.md#onevaluate-2)

---

#### OnTransitionFinished { #ontransitionfinished }

`virtual` `inline`

```cpp
virtual inline void OnTransitionFinished()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:226

---

#### OnTransitionRetired { #ontransitionretired-2 }

`virtual` `inline`

```cpp
virtual inline void OnTransitionRetired()
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:227

##### Reimplemented by

- [`FLegacyUObjectTransitionEvaluator::OnTransitionRetired`](FLegacyUObjectTransitionEvaluator.md#ontransitionretired-1)

---

#### BlendPosesByLockedRotationPathInto { #blendposesbylockedrotationpathinto }

`const`

```cpp
void BlendPosesByLockedRotationPathInto(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, float TargetWeight, FComposableCameraPose & OutPose) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:229

---

#### BlendPosesByLockedRotationPath { #blendposesbylockedrotationpath-1 }

`const`

```cpp
FComposableCameraPose BlendPosesByLockedRotationPath(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose, float TargetWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:235

---

#### BlendRotationByLockedPath { #blendrotationbylockedpath-1 }

`const`

```cpp
FRotator BlendRotationByLockedPath(float TargetWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:240

---

#### ApplyLiveRotationOffsetsToBaseRotation { #applyliverotationoffsetstobaserotation-1 }

`const`

```cpp
FRotator ApplyLiveRotationOffsetsToBaseRotation(const FRotator & BaseRotation, float TargetWeight) const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:242

---

#### GetInitialTargetRotation { #getinitialtargetrotation-1 }

`const` `inline`

```cpp
inline const FRotator & GetInitialTargetRotation() const
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:246

---

#### InitializeLockedRotationPathState { #initializelockedrotationpathstate-1 }

```cpp
void InitializeLockedRotationPathState(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:248

---

#### UpdateLockedRotationPathState { #updatelockedrotationpathstate-1 }

```cpp
void UpdateLockedRotationPathState(const FComposableCameraPose & CurrentSourcePose, const FComposableCameraPose & CurrentTargetPose)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionEvaluator.h:252
