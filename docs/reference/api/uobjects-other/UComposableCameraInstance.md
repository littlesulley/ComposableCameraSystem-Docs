
# UComposableCameraInstance { #ucomposablecamerainstance }

```cpp
#include <ComposableCameraInstance.h>
```

```cpp
class UComposableCameraInstance
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:40

> **Inherits:** `UObject`

Lightweight UObject handle wrapping a pure [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) for Tier 1/2 Gameplay cameras.

Replaces World->SpawnActor<AComposableCameraCameraBase> across ContextStack, Director, EvaluationTree, PlayerCameraManager, Blueprint activation nodes, and Editor LiveEdit / Debug tooling:

* Zero AActor, USceneComponent, UCameraComponent, ULevel::Actors, or physics registration overhead.
* Zero duplicated evaluation logic: all node execution, compiled RuntimeDataBlock evaluation, Modifier runtime state, Action hooks, and Debug snapshots delegate directly to Evaluator.
* Deterministic synchronous retirement via [Retire()](#retire) + OnCameraRetired when the final EvaluationTree leaf releases its shared [FComposableCameraEvaluationCameraLifetime](../structs/FComposableCameraEvaluationCameraLifetime.md#fcomposablecameraevaluationcameralifetime) token.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnComposableCameraInstanceRetired` | [`OnCameraRetired`](#oncameraretired)  | Fired synchronously when this camera instance retires (replacing AActor::OnDestroyed). |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionStarted`](#ontransitionstarted)  | A blend involving this instance started. Role identifies the source or target. |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionCompleted`](#ontransitioncompleted)  | The blend completed. The original camera may already have retired by delivery. |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionInterrupted`](#ontransitioninterrupted)  | An unfinished blend involving this instance lost its last path or its source became unavailable. |

---

#### OnCameraRetired { #oncameraretired }

```cpp
FOnComposableCameraInstanceRetired OnCameraRetired
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:98

Fired synchronously when this camera instance retires (replacing AActor::OnDestroyed).

---

#### OnTransitionStarted { #ontransitionstarted }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionStarted
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:102

A blend involving this instance started. Role identifies the source or target.

---

#### OnTransitionCompleted { #ontransitioncompleted }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionCompleted
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:106

The blend completed. The original camera may already have retired by delivery.

---

#### OnTransitionInterrupted { #ontransitioninterrupted }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionInterrupted
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:110

An unfinished blend involving this instance lost its last path or its source became unavailable.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraInstance`](#ucomposablecamerainstance-1)  |  |
| `UWorld *` | [`GetWorld`](#getworld) `virtual` `const` `override` |  |
| [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) & | [`GetEvaluator`](#getevaluator) `inline` | Direct access to the underlying unified evaluation kernel. |
| const [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) & | [`GetEvaluator`](#getevaluator-1) `const` `inline` |  |
| `void` | [`BindToPlayerCameraManager`](#bindtoplayercameramanager)  | Bind owning PCM, register evaluator for evaluation reconciliation, and bind active PCM actions without running InitializeNodes. |
| `void` | [`Initialize`](#initialize)  | Bind owning PCM, register evaluator for evaluation reconciliation, bind active PCM actions, and initialize existing nodes. |
| `void` | [`InitializeNodes`](#initializenodes) `inline` | Re-initialize all CameraNodes and ComputeNodes on the underlying evaluator. |
| `void` | [`BeginPlayCamera`](#beginplaycamera) `inline` | Run the one-shot BeginPlay compute chain on the underlying evaluator. |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`TickCamera`](#tickcamera) `inline` `nodiscard` | Evaluate one frame (idempotent per GFrameCounter within the EvaluationTree DAG). |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`TickWithInputPose`](#tickwithinputpose) `inline` `nodiscard` | Evaluate one frame seeded from an upstream pose (preserving COW PostProcessPayload). |
| `void` | [`InvalidateTickCache`](#invalidatetickcache) `inline` |  |
| `void` | [`ForcePoses`](#forceposes) `inline` |  |
| `void` | [`RefreshCameraTags`](#refreshcameratags) `inline` |  |
| `void` | [`SetTransientLifetime`](#settransientlifetime) `inline` |  |
| TSharedPtr< [`FComposableCameraEvaluationCameraLifetime`](../structs/FComposableCameraEvaluationCameraLifetime.md#fcomposablecameraevaluationcameralifetime) > | [`AcquireEvaluationLifetime`](#acquireevaluationlifetime)  | Shared retirement token acquired by every EvaluationTree leaf referencing this camera instance. |
| `void` | [`Retire`](#retire)  | Deterministically stop evaluation, tear down node resources, broadcast OnCameraRetired, and mark this UObject as garbage so IsValid(Instance) becomes false immediately. |
| `bool` | [`IsRetired`](#isretired) `const` `inline` |  |
| TSharedRef< [`FComposableCameraRetiredTransitionListeners`](../structs/FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) > | [`AcquireTransitionListeners`](#acquiretransitionlisteners)  | Reserve storage at blend installation for listeners still bound at retirement. |
| `void` | [`ApplyEffectiveModifiers`](#applyeffectivemodifiers) `inline` |  |
| `void` | [`ReconcileInPlaceEffectiveModifiersFromAssets`](#reconcileinplaceeffectivemodifiersfromassets) `inline` |  |
| `void` | [`ReconcileInPlaceModifiersFromAssets`](#reconcileinplacemodifiersfromassets) `inline` |  |
| `void` | [`ReconcileInPlaceModifiers`](#reconcileinplacemodifiers) `inline` |  |
| `void` | [`BuildModifierDebugSnapshot`](#buildmodifierdebugsnapshot) `const` `inline` |  |
| `void` | [`RegisterCameraAction`](#registercameraaction) `inline` |  |
| `void` | [`RegisterNodeAction`](#registernodeaction) `inline` |  |
| [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetNodeByClass`](#getnodebyclass) `const` `inline` |  |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager) `const` `inline` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`GetCameraPose`](#getcamerapose) `const` `inline` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`GetLastFrameCameraPose`](#getlastframecamerapose) `const` `inline` |  |
| [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | [`GetSourceTypeAsset`](#getsourcetypeasset) `const` `inline` |  |
| `FGameplayTagContainer` | [`GetCameraTags`](#getcameratags) `const` `inline` |  |
| `bool` | [`IsTransient`](#istransient) `const` `inline` |  |
| `float` | [`GetLifeTime`](#getlifetime) `const` `inline` |  |
| `float` | [`GetRemainingLifeTime`](#getremaininglifetime) `const` `inline` |  |
| `bool` | [`IsFinished`](#isfinished) `const` `inline` |  |
| TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > > & | [`GetCameraNodes`](#getcameranodes) `inline` |  |
| const TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > > & | [`GetCameraNodes`](#getcameranodes-1) `const` `inline` |  |
| TArray< TObjectPtr< [`UComposableCameraComputeNodeBase`](UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) > > & | [`GetComputeNodes`](#getcomputenodes) `inline` |  |
| const TArray< TObjectPtr< [`UComposableCameraComputeNodeBase`](UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) > > & | [`GetComputeNodes`](#getcomputenodes-1) `const` `inline` |  |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`GetEnterTransition`](#getentertransition) `const` `inline` |  |
| `void` | [`DrawCameraDebug`](#drawcameradebug) `const` `inline` |  |
| `void` | [`DrawCameraDebug`](#drawcameradebug-1) `const` `inline` |  |
| `void` | [`DrawCameraDebug2D`](#drawcameradebug2d) `const` `inline` |  |

---

#### UComposableCameraInstance { #ucomposablecamerainstance-1 }

```cpp
UComposableCameraInstance()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:45

---

#### GetWorld { #getworld }

`virtual` `const` `override`

```cpp
virtual UWorld * GetWorld() const override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:48

---

#### GetEvaluator { #getevaluator }

`inline`

```cpp
inline FComposableCameraEvaluator & GetEvaluator()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:51

Direct access to the underlying unified evaluation kernel.

---

#### GetEvaluator { #getevaluator-1 }

`const` `inline`

```cpp
inline const FComposableCameraEvaluator & GetEvaluator() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:52

---

#### BindToPlayerCameraManager { #bindtoplayercameramanager }

```cpp
void BindToPlayerCameraManager(AComposableCameraPlayerCameraManager * InManager)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:55

Bind owning PCM, register evaluator for evaluation reconciliation, and bind active PCM actions without running InitializeNodes.

---

#### Initialize { #initialize }

```cpp
void Initialize(AComposableCameraPlayerCameraManager * InManager)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:58

Bind owning PCM, register evaluator for evaluation reconciliation, bind active PCM actions, and initialize existing nodes.

---

#### InitializeNodes { #initializenodes }

`inline`

```cpp
inline void InitializeNodes()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:61

Re-initialize all CameraNodes and ComputeNodes on the underlying evaluator.

---

#### BeginPlayCamera { #beginplaycamera }

`inline`

```cpp
inline void BeginPlayCamera()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:64

Run the one-shot BeginPlay compute chain on the underlying evaluator.

---

#### TickCamera { #tickcamera }

`inline` `nodiscard`

```cpp
[[nodiscard]] inline FComposableCameraPose TickCamera(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:67

Evaluate one frame (idempotent per GFrameCounter within the EvaluationTree DAG).

---

#### TickWithInputPose { #tickwithinputpose }

`inline` `nodiscard`

```cpp
[[nodiscard]] inline FComposableCameraPose TickWithInputPose(float DeltaTime, const FComposableCameraPose & InputPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:70

Evaluate one frame seeded from an upstream pose (preserving COW PostProcessPayload).

---

#### InvalidateTickCache { #invalidatetickcache }

`inline`

```cpp
inline void InvalidateTickCache()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:75

---

#### ForcePoses { #forceposes }

`inline`

```cpp
inline void ForcePoses(const FTransform & Transform)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:76

---

#### RefreshCameraTags { #refreshcameratags }

`inline`

```cpp
inline void RefreshCameraTags()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:77

---

#### SetTransientLifetime { #settransientlifetime }

`inline`

```cpp
inline void SetTransientLifetime(bool bInIsTransient, float InLifeTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:79

---

#### AcquireEvaluationLifetime { #acquireevaluationlifetime }

```cpp
TSharedPtr< FComposableCameraEvaluationCameraLifetime > AcquireEvaluationLifetime()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:87

Shared retirement token acquired by every EvaluationTree leaf referencing this camera instance.

---

#### Retire { #retire }

```cpp
void Retire()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:93

Deterministically stop evaluation, tear down node resources, broadcast OnCameraRetired, and mark this UObject as garbage so IsValid(Instance) becomes false immediately.

---

#### IsRetired { #isretired }

`const` `inline`

```cpp
inline bool IsRetired() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:94

---

#### AcquireTransitionListeners { #acquiretransitionlisteners }

```cpp
TSharedRef< FComposableCameraRetiredTransitionListeners > AcquireTransitionListeners()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:113

Reserve storage at blend installation for listeners still bound at retirement.

---

#### ApplyEffectiveModifiers { #applyeffectivemodifiers }

`inline`

```cpp
inline void ApplyEffectiveModifiers(const ComposableCameraModifier::T_EffectiveModifier & Modifiers, bool bApplyNodeTemplateModifiers = true, bool bApplyLegacyBlueprintModifiers = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:117

---

#### ReconcileInPlaceEffectiveModifiersFromAssets { #reconcileinplaceeffectivemodifiersfromassets }

`inline`

```cpp
inline void ReconcileInPlaceEffectiveModifiersFromAssets(const ComposableCameraModifier::T_EffectiveModifier & Modifiers)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:125

---

#### ReconcileInPlaceModifiersFromAssets { #reconcileinplacemodifiersfromassets }

`inline`

```cpp
inline void ReconcileInPlaceModifiersFromAssets(const ComposableCameraModifier::T_NodeModifier & Modifiers)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:130

---

#### ReconcileInPlaceModifiers { #reconcileinplacemodifiers }

`inline`

```cpp
inline void ReconcileInPlaceModifiers(const ComposableCameraModifier::T_NodeModifier & Modifiers, UComposableCameraModifierTransitionBase * TransitionOverride)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:135

---

#### BuildModifierDebugSnapshot { #buildmodifierdebugsnapshot }

`const` `inline`

```cpp
inline void BuildModifierDebugSnapshot(TArray< FComposableCameraModifierPropertyDebugSnapshot > & Out) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:142

---

#### RegisterCameraAction { #registercameraaction }

`inline`

```cpp
inline void RegisterCameraAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:147

---

#### RegisterNodeAction { #registernodeaction }

`inline`

```cpp
inline void RegisterNodeAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:148

---

#### GetNodeByClass { #getnodebyclass }

`const` `inline`

```cpp
inline UComposableCameraCameraNodeBase * GetNodeByClass(TSubclassOf< UComposableCameraCameraNodeBase > NodeClass) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:153

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager }

`const` `inline`

```cpp
inline AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:159

---

#### GetCameraPose { #getcamerapose }

`const` `inline`

```cpp
inline FComposableCameraPose GetCameraPose() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:165

---

#### GetLastFrameCameraPose { #getlastframecamerapose }

`const` `inline`

```cpp
inline FComposableCameraPose GetLastFrameCameraPose() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:168

---

#### GetSourceTypeAsset { #getsourcetypeasset }

`const` `inline`

```cpp
inline UComposableCameraTypeAsset * GetSourceTypeAsset() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:171

---

#### GetCameraTags { #getcameratags }

`const` `inline`

```cpp
inline FGameplayTagContainer GetCameraTags() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:174

---

#### IsTransient { #istransient }

`const` `inline`

```cpp
inline bool IsTransient() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:177

---

#### GetLifeTime { #getlifetime }

`const` `inline`

```cpp
inline float GetLifeTime() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:180

---

#### GetRemainingLifeTime { #getremaininglifetime }

`const` `inline`

```cpp
inline float GetRemainingLifeTime() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:183

---

#### IsFinished { #isfinished }

`const` `inline`

```cpp
inline bool IsFinished() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:186

---

#### GetCameraNodes { #getcameranodes }

`inline`

```cpp
inline TArray< TObjectPtr< UComposableCameraCameraNodeBase > > & GetCameraNodes()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:188

---

#### GetCameraNodes { #getcameranodes-1 }

`const` `inline`

```cpp
inline const TArray< TObjectPtr< UComposableCameraCameraNodeBase > > & GetCameraNodes() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:189

---

#### GetComputeNodes { #getcomputenodes }

`inline`

```cpp
inline TArray< TObjectPtr< UComposableCameraComputeNodeBase > > & GetComputeNodes()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:191

---

#### GetComputeNodes { #getcomputenodes-1 }

`const` `inline`

```cpp
inline const TArray< TObjectPtr< UComposableCameraComputeNodeBase > > & GetComputeNodes() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:192

---

#### GetEnterTransition { #getentertransition }

`const` `inline`

```cpp
inline UComposableCameraTransitionBase * GetEnterTransition() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:194

---

#### DrawCameraDebug { #drawcameradebug }

`const` `inline`

```cpp
inline void DrawCameraDebug(UWorld * World, bool bDrawFrustum) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:201

---

#### DrawCameraDebug { #drawcameradebug-1 }

`const` `inline`

```cpp
inline void DrawCameraDebug(FComposableCameraDebugDrawSink & Draw, bool bDrawFrustum) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:202

---

#### DrawCameraDebug2D { #drawcameradebug2d }

`const` `inline`

```cpp
inline void DrawCameraDebug2D(UCanvas * Canvas, APlayerController * PC) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:203

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-1) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-1 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:47

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedRef< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > | [`Evaluator`](#evaluator)  |  |
| TWeakPtr< [`FComposableCameraEvaluationCameraLifetime`](../structs/FComposableCameraEvaluationCameraLifetime.md#fcomposablecameraevaluationcameralifetime) > | [`EvaluationLifetime`](#evaluationlifetime)  |  |
| TWeakPtr< [`FComposableCameraRetiredTransitionListeners`](../structs/FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) > | [`PendingTransitionListeners`](#pendingtransitionlisteners)  |  |
| `bool` | [`bIsRetired`](#bisretired)  |  |

---

#### Evaluator { #evaluator }

```cpp
TSharedRef< FComposableCameraEvaluator > Evaluator
```

Type: TSharedRef< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:207

---

#### EvaluationLifetime { #evaluationlifetime }

```cpp
TWeakPtr< FComposableCameraEvaluationCameraLifetime > EvaluationLifetime
```

Type: TWeakPtr< [`FComposableCameraEvaluationCameraLifetime`](../structs/FComposableCameraEvaluationCameraLifetime.md#fcomposablecameraevaluationcameralifetime) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:208

---

#### PendingTransitionListeners { #pendingtransitionlisteners }

```cpp
TWeakPtr< FComposableCameraRetiredTransitionListeners > PendingTransitionListeners
```

Type: TWeakPtr< [`FComposableCameraRetiredTransitionListeners`](../structs/FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:209

---

#### bIsRetired { #bisretired }

```cpp
bool bIsRetired = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:210
