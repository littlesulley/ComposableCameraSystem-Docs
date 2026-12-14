
# AComposableCameraPlayerCameraManager { #acomposablecameraplayercameramanager }

```cpp
#include <ComposableCameraPlayerCameraManager.h>
```

```cpp
class AComposableCameraPlayerCameraManager
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:33

> **Inherits:** `APlayerCameraManager`

### Friends

| Name | Description |
|------|-------------|
| [`FComposableCameraTransitionEventToken`](#fcomposablecameratransitioneventtoken)  |  |

---

#### FComposableCameraTransitionEventToken { #fcomposablecameratransitioneventtoken }

```cpp
friend struct FComposableCameraTransitionEventToken
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:245

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionStarted`](#ontransitionstarted-1)  | Fired after the camera update that installs a blend. Cuts do not start a blend. |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionCompleted`](#ontransitioncompleted-1)  | A blend reached its target. Match the event to its start by `TransitionId`. |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionInterrupted`](#ontransitioninterrupted-1)  | An unfinished blend lost its last path, or its source became unavailable. |
| `bool` | [`bSyncToControlRotation`](#bsynctocontrolrotation)  |  |
| `bool` | [`bSyncControlRotationOnlyInBaseContext`](#bsynccontrolrotationonlyinbasecontext)  | When true, ControlRotation sync only runs while the base Gameplay context is active (skipping cutscenes / UI overlays). |
| `bool` | [`bStripRollWhenSyncingControlRotation`](#bstriprollwhensyncingcontrolrotation)  | When true, Roll is zeroed when syncing camera rotation back to PlayerController::ControlRotation. |
| `FName` | [`CurrentContext`](#currentcontext)  |  |
| TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`RunningCamera`](#runningcamera-2)  |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`CurrentCameraPose`](#currentcamerapose)  |  |
| TSet< TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > | [`CameraActions`](#cameraactions)  |  |
| TArray< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * > | [`CameraActionsRemovalScratch`](#cameraactionsremovalscratch)  | Per-frame scratch buffer for `UpdateActions`: collects pointers of expired/null actions during the iteration so the actual `Remove`s happen in a second pass. TSet mutation during iteration is not). Member-scoped so the TArray's heap allocation amortizes across frames; `Reset()` keeps capacity. Earlier code constructed a fresh `TSet<UObject*>` every tick. TSet allocates a node per insert and may rehash, so even an empty set paid one heap alloc per frame and a populated set paid more. Move to a `TArray` of raw pointers since (a) we never look up by key, (b) actions can't appear twice in the source set so dedup-via-set buys nothing. |
| TArray< TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > | [`CameraActionsPendingAddScratch`](#cameraactionspendingaddscratch)  | Re-entrancy companion to [`CameraActionsRemovalScratch`](#cameraactionsremovalscratch). When `bIsUpdatingActions` is set, [`AddCameraAction`](#addcameraaction) queues newly- constructed actions here instead of mutating [`CameraActions`](#cameraactions) immediately; the post-loop sweep (after the removals sweep) drains this list, adding to [`CameraActions`](#cameraactions) AND binding to RunningCamera in one shot. This also protects future re-entrant additions during `UpdateActions` from invalidating its [`CameraActions`](#cameraactions) iterator. The newly-added Action takes effect on the NEXT frame's UpdateActions tick (it does not retroactively join the iteration that spawned it). |
| TMap< TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >, FOnCameraFinishConstructed, FDefaultSetAllocator, TWeakObjectPtrMapKeyFuncs< TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >, FOnCameraFinishConstructed > > | [`PreBeginplayEventsByCamera`](#prebeginplayeventsbycamera)  | Pre-BeginPlay construct delegate per camera instance, replayed only when THAT instance is reactivated (ReactivateCurrentCamera). A PCM-global "last delegate" was replayed onto whatever camera happened to be running after a context pop (camera hijack). Dynamic delegates hold weak object refs, so no GC reporting is required. Dead keys pruned on write. |

---

#### OnTransitionStarted { #ontransitionstarted-1 }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionStarted
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:47

Fired after the camera update that installs a blend. Cuts do not start a blend.

---

#### OnTransitionCompleted { #ontransitioncompleted-1 }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionCompleted
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:50

---

#### OnTransitionInterrupted { #ontransitioninterrupted-1 }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionInterrupted
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:54

An unfinished blend lost its last path, or its source became unavailable.

---

#### bSyncToControlRotation { #bsynctocontrolrotation }

```cpp
bool bSyncToControlRotation { true }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:356

---

#### bSyncControlRotationOnlyInBaseContext { #bsynccontrolrotationonlyinbasecontext }

```cpp
bool bSyncControlRotationOnlyInBaseContext { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:360

When true, ControlRotation sync only runs while the base Gameplay context is active (skipping cutscenes / UI overlays).

---

#### bStripRollWhenSyncingControlRotation { #bstriprollwhensyncingcontrolrotation }

```cpp
bool bStripRollWhenSyncingControlRotation { true }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:364

When true, Roll is zeroed when syncing camera rotation back to PlayerController::ControlRotation.

---

#### CurrentContext { #currentcontext }

```cpp
FName CurrentContext
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:368

---

#### RunningCamera { #runningcamera-2 }

```cpp
TObjectPtr< UComposableCameraInstance > RunningCamera
```

Type: TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:372

---

#### CurrentCameraPose { #currentcamerapose }

```cpp
FComposableCameraPose CurrentCameraPose
```

Type: [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:376

---

#### CameraActions { #cameraactions }

```cpp
TSet< TObjectPtr< UComposableCameraActionBase > > CameraActions
```

Type: TSet< TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:380

---

#### CameraActionsRemovalScratch { #cameraactionsremovalscratch }

```cpp
TArray< UComposableCameraActionBase * > CameraActionsRemovalScratch
```

Type: TArray< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:401

Per-frame scratch buffer for `UpdateActions`: collects pointers of expired/null actions during the iteration so the actual `Remove`s happen in a second pass. TSet mutation during iteration is not). Member-scoped so the TArray's heap allocation amortizes across frames; `Reset()` keeps capacity. Earlier code constructed a fresh `TSet<UObject*>` every tick. TSet allocates a node per insert and may rehash, so even an empty set paid one heap alloc per frame and a populated set paid more. Move to a `TArray` of raw pointers since (a) we never look up by key, (b) actions can't appear twice in the source set so dedup-via-set buys nothing.

**Lifetime contract**: this scratch is intentionally NOT UPROPERTY and NOT TWeakObjectPtr. It must therefore be EMPTY whenever control is outside `UpdateActions` -`Reset()` runs both at the start AND at the end of the function so a GC sweep between frames cannot encounter stale raw `UObject*` entries here. Do not add any code path that leaves entries live across the function boundary; if a future use case requires that, switch the storage to `TArray<TWeakObjectPtr<UComposableCameraActionBase>>`.

---

#### CameraActionsPendingAddScratch { #cameraactionspendingaddscratch }

```cpp
TArray< TObjectPtr< UComposableCameraActionBase > > CameraActionsPendingAddScratch
```

Type: TArray< TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:427

Re-entrancy companion to [`CameraActionsRemovalScratch`](#cameraactionsremovalscratch). When `bIsUpdatingActions` is set, [`AddCameraAction`](#addcameraaction) queues newly- constructed actions here instead of mutating [`CameraActions`](#cameraactions) immediately; the post-loop sweep (after the removals sweep) drains this list, adding to [`CameraActions`](#cameraactions) AND binding to RunningCamera in one shot. This also protects future re-entrant additions during `UpdateActions` from invalidating its [`CameraActions`](#cameraactions) iterator. The newly-added Action takes effect on the NEXT frame's UpdateActions tick (it does not retroactively join the iteration that spawned it).

This list IS `UPROPERTY(Transient)` because. Unlike [`CameraActionsRemovalScratch`](#cameraactionsremovalscratch) whose entries are still members of the GC-visible [`CameraActions`](#cameraactions) TSet for the duration of the function. Pending-add entries are freshly `NewObject`ed and have NOT been registered into any reflected container yet. A GC pass triggered during a future re-entrant action update would reclaim the half-constructed Action and the post-loop drain would then read a dangling pointer. The TObjectPtr inside a UPROPERTY array makes the Action root- reachable for the whole gap, closing that window without introducing any per-frame allocation cost (the array's storage amortises across activations the same way the raw form did).

---

#### PreBeginplayEventsByCamera { #prebeginplayeventsbycamera }

```cpp
TMap< TWeakObjectPtr< UComposableCameraInstance >, FOnCameraFinishConstructed, FDefaultSetAllocator, TWeakObjectPtrMapKeyFuncs< TWeakObjectPtr< UComposableCameraInstance >, FOnCameraFinishConstructed > > PreBeginplayEventsByCamera
```

Type: TMap< TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >, FOnCameraFinishConstructed, FDefaultSetAllocator, TWeakObjectPtrMapKeyFuncs< TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >, FOnCameraFinishConstructed > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:434

Pre-BeginPlay construct delegate per camera instance, replayed only when THAT instance is reactivated (ReactivateCurrentCamera). A PCM-global "last delegate" was replayed onto whatever camera happened to be running after a context pop (camera hijack). Dynamic delegates hold weak object refs, so no GC reporting is required. Dead keys pruned on write.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`AComposableCameraPlayerCameraManager`](#acomposablecameraplayercameramanager-1)  |  |
| `void` | [`BeginPlay`](#beginplay-2) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-2) `virtual` `override` |  |
| `void` | [`InitializeFor`](#initializefor) `virtual` `override` |  |
| `void` | [`RegisterEvaluatorForEvaluation`](#registerevaluatorforevaluation)  |  |
| `void` | [`SetViewTarget`](#setviewtarget) `virtual` `override` |  |
| `void` | [`SetExplicitViewTargetDirector`](#setexplicitviewtargetdirector)  |  |
| `void` | [`ClearExplicitViewTargetDirector`](#clearexplicitviewtargetdirector)  |  |
| `void` | [`PushSuppressImplicitViewTargetActivation`](#pushsuppressimplicitviewtargetactivation)  |  |
| `void` | [`PopSuppressImplicitViewTargetActivation`](#popsuppressimplicitviewtargetactivation)  |  |
| `void` | [`ProcessViewRotation`](#processviewrotation) `virtual` `override` |  |
| `void` | [`DisplayDebug`](#displaydebug) `virtual` `override` |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCamera`](#activatenewcamera-1)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCamera`](#activatenewcamera-2)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCameraFromTypeAsset`](#activatenewcamerafromtypeasset-1)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCameraFromTypeAssetInTemporaryContext`](#activatenewcamerafromtypeassetintemporarycontext)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ReactivateCurrentCamera`](#reactivatecurrentcamera-1)  |  |
| const TSet< TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > & | [`GetCameraActions`](#getcameraactions)  |  |
| `void` | [`AddModifier`](#addmodifier-2)  |  |
| `void` | [`RemoveModifier`](#removemodifier-2)  |  |
| `void` | [`ReplaceModifiers`](#replacemodifiers)  | Applies a source-owned modifier-set replacement. |
| `void` | [`RefreshEffectiveModifierSelection`](#refresheffectivemodifierselection)  | Recompute ModifierManager selection without rebuilding or mutating the running camera. |
| `void` | [`ApplyModifiers`](#applymodifiers)  |  |
| `FString` | [`GetRunningCameraModifierDecision`](#getrunningcameramodifierdecision) `const` | Last modifier-selection decision for this exact running camera; debug only. |
| `void` | [`OnModifierChanged`](#onmodifierchanged)  |  |
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`AddCameraAction`](#addcameraaction)  |  |
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`AddCameraActionFromAsset`](#addcameraactionfromasset)  |  |
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`FindCameraAction`](#findcameraaction)  |  |
| `void` | [`RemoveCameraAction`](#removecameraaction)  | Public API: fully remove an action. Unbind from RunningCamera AND drop it from the [`CameraActions`](#cameraactions) TSet so neither [`FindCameraAction`](#findcameraaction) returns it nor [`BindCameraActionsForNewCamera`](#bindcameraactionsfornewcamera) re-binds it onto the next camera. Previously this only unbound from RunningCamera, leaving the action strongly referenced by the PCM's TSet. External callers that expected "remove" semantics ended up with the action zombie-bound to every subsequent camera switch. |
| `void` | [`ExpireCameraAction`](#expirecameraaction)  |  |
| `void` | [`BindCameraActionsForNewCamera`](#bindcameraactionsfornewcamera)  |  |
| `void` | [`PopCameraContext`](#popcameracontext-1)  | Pop a specific camera context by name. If this is the active context, the previous context resumes with an optional transition. Cannot pop the base context if it is the last one remaining. |
| `void` | [`TerminateCurrentCamera`](#terminatecurrentcamera-1)  | Terminate the current camera context. Pops the active (top) context off the stack. The previous context resumes with an optional transition. Cannot pop the base context. This is the explicit way to end a context. Transient cameras trigger this automatically. |
| `int32` | [`GetContextStackDepth`](#getcontextstackdepth) `const` | Get the number of contexts on the stack. |
| `FName` | [`GetActiveContextName`](#getactivecontextname-2) `const` | Get the name of the currently active (top) context. |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetRunningCamera`](#getrunningcamera-3) `const` `inline` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`GetCurrentCameraPose`](#getcurrentcamerapose) `const` `inline` |  |
| const [`UComposableCameraContextStack`](../core/UComposableCameraContextStack.md#ucomposablecameracontextstack) * | [`GetContextStack`](#getcontextstack) `const` `inline` | Read-only access to the Tier-1 context stack. Intended for debug tooling ([FComposableCameraDebugPanel](../structs/FComposableCameraDebugPanel.md#fcomposablecameradebugpanel), editor inspectors, tests). Gameplay code should go through the PCM's ActivateCamera / Pop* methods. Do not mutate the stack through this pointer. |
| `FName` | [`PushTemporaryCameraContext`](#pushtemporarycameracontext)  | Push a unique transient camera context above the current active context and return its generated FName (NAME_None on failure). |
| const [`UComposableCameraModifierManager`](../modifiers/UComposableCameraModifierManager.md#ucomposablecameramodifiermanager) * | [`GetModifierManager`](#getmodifiermanager) `const` `inline` | Read-only access to the modifier manager. Intended for debug tooling ([FComposableCameraDebugPanel](../structs/FComposableCameraDebugPanel.md#fcomposablecameradebugpanel)'s Modifier region). Gameplay code should go through [`AddModifier`](#addmodifier-2) / [`RemoveModifier`](#removemodifier-2) on the PCM, which also triggers reactivation on change. |
| [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) * | [`GetGlobalPatchManager`](#getglobalpatchmanager) `const` `inline` | Global PCM-level PatchManager applied after ContextStack evaluation across all contexts. |
| `void` | [`BuildActivePatchDebugSnapshot`](#buildactivepatchdebugsnapshot) `const` | In non-Shipping builds, replace the output with active context, global and same-world Sequencer patches, in that order. |
| `void` | [`GetPoseHistory`](#getposehistory) `const` | Copy the per-frame pose history ring into `OutHistory`, oldest entry first. The PCM captures one entry per [`DoUpdateCamera`](#doupdatecamera) tick after the current-frame pose is finalized; capacity caps at [`PoseHistoryCapacity`](#posehistorycapacity) frames (~2 s at 60 fps). |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`ResolveTransition`](#resolvetransition) `const` | Resolve which transition to use when switching from one type-asset camera to another. Implements the five-tier resolution chain: |
| `void` | [`SetCameraPreBeginplayEvent`](#setcameraprebeginplayevent)  |  |

---

#### AComposableCameraPlayerCameraManager { #acomposablecameraplayercameramanager-1 }

```cpp
AComposableCameraPlayerCameraManager(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:39

---

#### BeginPlay { #beginplay-2 }

`virtual` `override`

```cpp
virtual void BeginPlay() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:41

---

#### EndPlay { #endplay-2 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:42

---

#### InitializeFor { #initializefor }

`virtual` `override`

```cpp
virtual void InitializeFor(APlayerController * PlayerController) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:43

---

#### RegisterEvaluatorForEvaluation { #registerevaluatorforevaluation }

```cpp
void RegisterEvaluatorForEvaluation(const TWeakPtr< FComposableCameraEvaluator > & Evaluator)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:56

---

#### SetViewTarget { #setviewtarget }

`virtual` `override`

```cpp
virtual void SetViewTarget(AActor * NewViewTarget, FViewTargetTransitionParams TransitionParams = FViewTargetTransitionParams()) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:57

---

#### SetExplicitViewTargetDirector { #setexplicitviewtargetdirector }

```cpp
void SetExplicitViewTargetDirector(UComposableCameraDirector * InDirector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:58

---

#### ClearExplicitViewTargetDirector { #clearexplicitviewtargetdirector }

```cpp
void ClearExplicitViewTargetDirector(UComposableCameraDirector * InDirector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:59

---

#### PushSuppressImplicitViewTargetActivation { #pushsuppressimplicitviewtargetactivation }

```cpp
void PushSuppressImplicitViewTargetActivation()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:60

---

#### PopSuppressImplicitViewTargetActivation { #popsuppressimplicitviewtargetactivation }

```cpp
void PopSuppressImplicitViewTargetActivation()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:61

---

#### ProcessViewRotation { #processviewrotation }

`virtual` `override`

```cpp
virtual void ProcessViewRotation(float DeltaTime, FRotator & OutViewRotation, FRotator & OutDeltaRot) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:62

---

#### DisplayDebug { #displaydebug }

`virtual` `override`

```cpp
virtual void DisplayDebug(class UCanvas * Canvas, const class FDebugDisplayInfo & DebugDisplay, float & YL, float & YPos) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:63

---

#### ActivateNewCamera { #activatenewcamera-1 }

```cpp
UComposableCameraInstance * ActivateNewCamera(TSubclassOf< AComposableCameraCameraBase > CameraClass, UComposableCameraTransitionDataAsset * Transition, const FComposableCameraActivateParams & ActivationParams, FOnCameraFinishConstructed OnPreBeginplayEvent, FName ContextName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:65

---

#### ActivateNewCamera { #activatenewcamera-2 }

```cpp
UComposableCameraInstance * ActivateNewCamera(TSubclassOf< AComposableCameraCameraBase > CameraClass, UComposableCameraTransitionBase * TransitionInstance, const FComposableCameraActivateParams & ActivationParams, FOnCameraFinishConstructed OnPreBeginplayEvent, FName ContextName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:72

---

#### ActivateNewCameraFromTypeAsset { #activatenewcamerafromtypeasset-1 }

```cpp
UComposableCameraInstance * ActivateNewCameraFromTypeAsset(UComposableCameraTypeAsset * CameraTypeAsset, UComposableCameraTransitionDataAsset * TransitionOverride, const FComposableCameraActivateParams & ActivationParams, const FComposableCameraParameterBlock & Parameters, FName ContextName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:79

---

#### ActivateNewCameraFromTypeAssetInTemporaryContext { #activatenewcamerafromtypeassetintemporarycontext }

```cpp
UComposableCameraInstance * ActivateNewCameraFromTypeAssetInTemporaryContext(UComposableCameraTypeAsset * CameraTypeAsset, UComposableCameraTransitionDataAsset * TransitionOverride, const FComposableCameraActivateParams & ActivationParams, const FComposableCameraParameterBlock & Parameters, FName DebugNameHint, FName & OutTemporaryContextName, FName InsertBelowContextName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:86

---

#### ReactivateCurrentCamera { #reactivatecurrentcamera-1 }

```cpp
UComposableCameraInstance * ReactivateCurrentCamera(UComposableCameraTransitionBase * Transition)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:95

---

#### GetCameraActions { #getcameraactions }

```cpp
const TSet< TObjectPtr< UComposableCameraActionBase > > & GetCameraActions()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:98

---

#### AddModifier { #addmodifier-2 }

```cpp
void AddModifier(UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:99

---

#### RemoveModifier { #removemodifier-2 }

```cpp
void RemoveModifier(UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:100

---

#### ReplaceModifiers { #replacemodifiers }

```cpp
void ReplaceModifiers(TConstArrayView< UComposableCameraNodeModifierDataAsset * > ModifierAssetsToRemove, TConstArrayView< UComposableCameraNodeModifierDataAsset * > ModifierAssetsToAdd, bool bReactivateCurrentCamera = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:108

Applies a source-owned modifier-set replacement.

Set bReactivateCurrentCamera false when a new Camera Type activation will immediately follow. The new camera construction path resolves and applies the updated Modifier set, avoiding an unnecessary intermediate activation.

---

#### RefreshEffectiveModifierSelection { #refresheffectivemodifierselection }

```cpp
void RefreshEffectiveModifierSelection()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:113

Recompute ModifierManager selection without rebuilding or mutating the running camera.

---

#### ApplyModifiers { #applymodifiers }

```cpp
void ApplyModifiers(UComposableCameraInstance * Camera, bool bRefreshModifierData = false, bool bApplyNodeTemplateModifiers = true, bool bApplyLegacyBlueprintModifiers = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:114

---

#### GetRunningCameraModifierDecision { #getrunningcameramodifierdecision }

`const`

```cpp
FString GetRunningCameraModifierDecision() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:120

Last modifier-selection decision for this exact running camera; debug only.

---

#### OnModifierChanged { #onmodifierchanged }

```cpp
void OnModifierChanged()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:123

---

#### AddCameraAction { #addcameraaction }

```cpp
UComposableCameraActionBase * AddCameraAction(TSubclassOf< UComposableCameraActionBase > ActionClass, bool bOnlyForCurrentCamera)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:127

---

#### AddCameraActionFromAsset { #addcameraactionfromasset }

```cpp
UComposableCameraActionBase * AddCameraActionFromAsset(UComposableCameraActionTypeAsset * ActionAsset, const FComposableCameraParameterBlock & Parameters, bool bOnlyForCurrentCamera)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:128

---

#### FindCameraAction { #findcameraaction }

```cpp
UComposableCameraActionBase * FindCameraAction(TSubclassOf< UComposableCameraActionBase > ActionClass)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:132

---

#### RemoveCameraAction { #removecameraaction }

```cpp
void RemoveCameraAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:140

Public API: fully remove an action. Unbind from RunningCamera AND drop it from the [`CameraActions`](#cameraactions) TSet so neither [`FindCameraAction`](#findcameraaction) returns it nor [`BindCameraActionsForNewCamera`](#bindcameraactionsfornewcamera) re-binds it onto the next camera. Previously this only unbound from RunningCamera, leaving the action strongly referenced by the PCM's TSet. External callers that expected "remove" semantics ended up with the action zombie-bound to every subsequent camera switch.

---

#### ExpireCameraAction { #expirecameraaction }

```cpp
void ExpireCameraAction(TSubclassOf< UComposableCameraActionBase > ActionClass)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:141

---

#### BindCameraActionsForNewCamera { #bindcameraactionsfornewcamera }

```cpp
void BindCameraActionsForNewCamera(UComposableCameraInstance * Camera)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:142

---

#### PopCameraContext { #popcameracontext-1 }

```cpp
void PopCameraContext(FName ContextName, UComposableCameraTransitionDataAsset * TransitionOverride = nullptr, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:156

Pop a specific camera context by name. If this is the active context, the previous context resumes with an optional transition. Cannot pop the base context if it is the last one remaining.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ContextName` | `FName` | The name identifying which context to pop. |
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition. If nullptr, falls back to the resume camera's DefaultTransition. |
| `ActivationParams` | const [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) & | Optional activation params for the resume camera. |

---

#### TerminateCurrentCamera { #terminatecurrentcamera-1 }

```cpp
void TerminateCurrentCamera(UComposableCameraTransitionDataAsset * TransitionOverride = nullptr, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:170

Terminate the current camera context. Pops the active (top) context off the stack. The previous context resumes with an optional transition. Cannot pop the base context. This is the explicit way to end a context. Transient cameras trigger this automatically.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition. If nullptr, falls back to the resume camera's DefaultTransition. |
| `ActivationParams` | const [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) & | Optional activation params for the resume camera. |

---

#### GetContextStackDepth { #getcontextstackdepth }

`const`

```cpp
int32 GetContextStackDepth() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:176

Get the number of contexts on the stack.

---

#### GetActiveContextName { #getactivecontextname-2 }

`const`

```cpp
FName GetActiveContextName() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:180

Get the name of the currently active (top) context.

---

#### GetRunningCamera { #getrunningcamera-3 }

`const` `inline`

```cpp
inline UComposableCameraInstance * GetRunningCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:184

---

#### GetCurrentCameraPose { #getcurrentcamerapose }

`const` `inline`

```cpp
inline FComposableCameraPose GetCurrentCameraPose() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:190

---

#### GetContextStack { #getcontextstack }

`const` `inline`

```cpp
inline const UComposableCameraContextStack * GetContextStack() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:199

Read-only access to the Tier-1 context stack. Intended for debug tooling ([FComposableCameraDebugPanel](../structs/FComposableCameraDebugPanel.md#fcomposablecameradebugpanel), editor inspectors, tests). Gameplay code should go through the PCM's ActivateCamera / Pop* methods. Do not mutate the stack through this pointer.

---

#### PushTemporaryCameraContext { #pushtemporarycameracontext }

```cpp
FName PushTemporaryCameraContext(FName DebugNameHint = TEXT("Temporary"))
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:202

Push a unique transient camera context above the current active context and return its generated FName (NAME_None on failure).

---

#### GetModifierManager { #getmodifiermanager }

`const` `inline`

```cpp
inline const UComposableCameraModifierManager * GetModifierManager() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:208

Read-only access to the modifier manager. Intended for debug tooling ([FComposableCameraDebugPanel](../structs/FComposableCameraDebugPanel.md#fcomposablecameradebugpanel)'s Modifier region). Gameplay code should go through [`AddModifier`](#addmodifier-2) / [`RemoveModifier`](#removemodifier-2) on the PCM, which also triggers reactivation on change.

---

#### GetGlobalPatchManager { #getglobalpatchmanager }

`const` `inline`

```cpp
inline UComposableCameraPatchManager * GetGlobalPatchManager() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:211

Global PCM-level PatchManager applied after ContextStack evaluation across all contexts.

---

#### BuildActivePatchDebugSnapshot { #buildactivepatchdebugsnapshot }

`const`

```cpp
void BuildActivePatchDebugSnapshot(TArray< struct FComposableCameraPatchSnapshot > & OutPatches) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:215

In non-Shipping builds, replace the output with active context, global and same-world Sequencer patches, in that order.

---

#### GetPoseHistory { #getposehistory }

`const`

```cpp
void GetPoseHistory(TArray< FComposableCameraPoseHistoryEntry > & OutHistory) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:232

Copy the per-frame pose history ring into `OutHistory`, oldest entry first. The PCM captures one entry per [`DoUpdateCamera`](#doupdatecamera) tick after the current-frame pose is finalized; capacity caps at [`PoseHistoryCapacity`](#posehistorycapacity) frames (~2 s at 60 fps).

Debug-only consumer: the Pose History panel reads this every frame to render sparklines and hover tooltips. Not exposed to Blueprint - gameplay code should not depend on it.

In shipping builds this is a no-op returning an empty array (the ring itself is `#if !UE_BUILD_SHIPPING`). The signature is kept in all configurations so panel code can call it unconditionally without per-config `#if` guards at every call site.

---

#### ResolveTransition { #resolvetransition }

`const`

```cpp
UComposableCameraTransitionBase * ResolveTransition(const UComposableCameraTypeAsset * SourceTypeAsset, const UComposableCameraTypeAsset * TargetTypeAsset, UComposableCameraTransitionDataAsset * CallerOverride) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:330

Resolve which transition to use when switching from one type-asset camera to another. Implements the five-tier resolution chain:

1. CallerOverride (returned directly if non-null)
1. Transition table lookup (exact A->A pair from project settings)
1. Source's ExitTransition (SourceTypeAsset field -"always leave this way")
1. Target's EnterTransition (TargetTypeAsset field -"always enter this way")
1. nullptr (hard cut)

The table (tier 2) performs exact-match only. No wildcards. Per-camera ExitTransition and EnterTransition (tiers 3/4) serve as the per-camera fallbacks when no explicit pair is defined in the table.

**Returns**

The resolved transition instance (owned by the type asset or table entry), or nullptr for a hard cut. Caller must DuplicateObject before mutating.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `SourceTypeAsset` | const [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The type asset of the currently-running camera (may be nullptr). |
| `TargetTypeAsset` | const [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The type asset being activated (may be nullptr). |
| `CallerOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Explicit caller transition. If non-null, wins unconditionally. |

---

#### SetCameraPreBeginplayEvent { #setcameraprebeginplayevent }

```cpp
void SetCameraPreBeginplayEvent(UComposableCameraInstance * Camera, const FOnCameraFinishConstructed & Event)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:436

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`PoseHistoryCapacity`](#posehistorycapacity) `static` `constexpr` | Fixed ring-buffer capacity. 120 frames <=2 seconds at 60 fps, which is enough to catch the "what happened half a second ago?" class of debug questions without blowing memory. Per-entry footprint is ~48 bytes so total is ~6 KB per PCM. |

---

#### PoseHistoryCapacity { #posehistorycapacity }

`static` `constexpr`

```cpp
int32 PoseHistoryCapacity = 120
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:238

Fixed ring-buffer capacity. 120 frames <=2 seconds at 60 fps, which is enough to catch the "what happened half a second ago?" class of debug questions without blowing memory. Per-entry footprint is ~48 bytes so total is ~6 KB per PCM.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsPoseHistoryFrozen`](#isposehistoryfrozen) `static` | Whether the pose-history ring buffer is currently frozen (driven by `CCS.Debug.Panel.PoseHistory.Freeze`). Read-only accessor for the debug panel so it can render a `[FROZEN]` indicator in the title bar without having to duplicate the CVar declaration. Shipping builds return false because the debug CVar is compiled out. |

---

#### IsPoseHistoryFrozen { #isposehistoryfrozen }

`static`

```cpp
static bool IsPoseHistoryFrozen()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:510

Whether the pose-history ring buffer is currently frozen (driven by `CCS.Debug.Panel.PoseHistory.Freeze`). Read-only accessor for the debug panel so it can render a `[FROZEN]` indicator in the title bar without having to duplicate the CVar declaration. Shipping builds return false because the debug CVar is compiled out.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PopulateCameraViewFromCameraPose`](#populatecameraviewfromcamerapose) `const` |  |
| `void` | [`DoUpdateCamera`](#doupdatecamera) `virtual` `override` |  |

---

#### PopulateCameraViewFromCameraPose { #populatecameraviewfromcamerapose }

`const`

```cpp
void PopulateCameraViewFromCameraPose(const FComposableCameraPose & OutPose, FMinimalViewInfo & OutDesiredView) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:241

---

#### DoUpdateCamera { #doupdatecamera }

`virtual` `override`

```cpp
virtual void DoUpdateCamera(float DeltaTime) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:242

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`OpenTransitionCount`](#opentransitioncount)  |  |
| `int64` | [`NextTransitionId`](#nexttransitionid)  |  |
| `bool` | [`bInsideCameraUpdate`](#binsidecameraupdate)  |  |
| `bool` | [`bCameraEventsClosed`](#bcameraeventsclosed)  |  |
| TArray< [`FComposableCameraQueuedEvent`](../structs/FComposableCameraQueuedEvent.md#fcomposablecameraqueuedevent) > | [`QueuedCameraEvents`](#queuedcameraevents)  |  |
| TObjectPtr< [`UComposableCameraTransitionTableDataAsset`](../data-assets/UComposableCameraTransitionTableDataAsset.md#ucomposablecameratransitiontabledataasset) > | [`LoadedTransitionTable`](#loadedtransitiontable)  | Preloaded before PCM initialization callbacks; strong for this PCM's lifetime. |
| TArray< TWeakPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > > | [`RegisteredEvaluators`](#registeredevaluators)  |  |
| TObjectPtr< [`UComposableCameraContextStack`](../core/UComposableCameraContextStack.md#ucomposablecameracontextstack) > | [`ContextStack`](#contextstack)  |  |
| TObjectPtr< [`UComposableCameraModifierManager`](../modifiers/UComposableCameraModifierManager.md#ucomposablecameramodifiermanager) > | [`ModifierManager`](#modifiermanager)  |  |
| TObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) > | [`GlobalPatchManager`](#globalpatchmanager)  |  |
| `FString` | [`LastModifierDecision`](#lastmodifierdecision)  |  |
| TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`LastModifierDecisionCamera`](#lastmodifierdecisioncamera)  |  |
| `FMinimalViewInfo` | [`LastDesiredView`](#lastdesiredview)  |  |
| `bool` | [`bHasLastDesiredView`](#bhaslastdesiredview)  |  |
| `bool` | [`bLastDesiredViewHadPostProcess`](#blastdesiredviewhadpostprocess)  |  |
| `bool` | [`bIsImplicitlyActivating`](#bisimplicitlyactivating)  | Guard against re-entrant SetViewTarget calls during implicit activation. When the PCM calls ActivateNewCamera internally, the Director may call Super::SetViewTarget as part of its bookkeeping. The guard prevents that from recursing back into implicit activation. |
| `int32` | [`ImplicitViewTargetSuppressionCount`](#implicitviewtargetsuppressioncount)  |  |
| `FName` | [`ImplicitViewTargetContextName`](#implicitviewtargetcontextname)  | Temporary context owned by standalone SetViewTarget(CameraActor) so switching back to a Pawn cleanly pops and resumes gameplay. |
| `TWeakObjectPtr< AActor >` | [`PendingImplicitViewTarget`](#pendingimplicitviewtarget)  |  |
| TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) > | [`ExplicitViewTargetDirector`](#explicitviewtargetdirector)  |  |
| `bool` | [`bIsUpdatingActions`](#bisupdatingactions)  | True only inside `UpdateActions`'s range-for over [`CameraActions`](#cameraactions). The public [`RemoveCameraAction`](#removecameraaction) checks this. When set, it performs the unbind half + queues the action into [`CameraActionsRemovalScratch`](#cameraactionsremovalscratch) instead of mutating the TSet directly. UpdateActions then does a single post-loop sweep that drains the scratch with `Remove`. Without this gate, a re-entrant `PCM->RemoveCameraAction` call would mutate the very TSet the caller is iterating, invalidating the range-for's hash buckets and crashing on the next advance. Outside UpdateActions, RemoveCameraAction is the regular "unbind + drop from TSet" public API. |
| TArray< [`FComposableCameraPoseHistoryEntry`](../structs/FComposableCameraPoseHistoryEntry.md#fcomposablecameraposehistoryentry) > | [`PoseHistoryRing`](#posehistoryring)  |  |
| `int32` | [`PoseHistoryHead`](#posehistoryhead)  |  |
| `int32` | [`PoseHistoryCountUsed`](#posehistorycountused)  |  |

---

#### OpenTransitionCount { #opentransitioncount }

```cpp
int32 OpenTransitionCount = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:249

---

#### NextTransitionId { #nexttransitionid }

```cpp
int64 NextTransitionId = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:250

---

#### bInsideCameraUpdate { #binsidecameraupdate }

```cpp
bool bInsideCameraUpdate = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:251

---

#### bCameraEventsClosed { #bcameraeventsclosed }

```cpp
bool bCameraEventsClosed = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:252

---

#### QueuedCameraEvents { #queuedcameraevents }

```cpp
TArray< FComposableCameraQueuedEvent > QueuedCameraEvents
```

Type: TArray< [`FComposableCameraQueuedEvent`](../structs/FComposableCameraQueuedEvent.md#fcomposablecameraqueuedevent) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:254

---

#### LoadedTransitionTable { #loadedtransitiontable }

```cpp
TObjectPtr< UComposableCameraTransitionTableDataAsset > LoadedTransitionTable
```

Type: TObjectPtr< [`UComposableCameraTransitionTableDataAsset`](../data-assets/UComposableCameraTransitionTableDataAsset.md#ucomposablecameratransitiontabledataasset) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:338

Preloaded before PCM initialization callbacks; strong for this PCM's lifetime.

---

#### RegisteredEvaluators { #registeredevaluators }

```cpp
TArray< TWeakPtr< FComposableCameraEvaluator > > RegisteredEvaluators
```

Type: TArray< TWeakPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:340

---

#### ContextStack { #contextstack }

```cpp
TObjectPtr< UComposableCameraContextStack > ContextStack
```

Type: TObjectPtr< [`UComposableCameraContextStack`](../core/UComposableCameraContextStack.md#ucomposablecameracontextstack) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:440

---

#### ModifierManager { #modifiermanager }

```cpp
TObjectPtr< UComposableCameraModifierManager > ModifierManager
```

Type: TObjectPtr< [`UComposableCameraModifierManager`](../modifiers/UComposableCameraModifierManager.md#ucomposablecameramodifiermanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:443

---

#### GlobalPatchManager { #globalpatchmanager }

```cpp
TObjectPtr< UComposableCameraPatchManager > GlobalPatchManager
```

Type: TObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:446

---

#### LastModifierDecision { #lastmodifierdecision }

```cpp
FString LastModifierDecision
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:448

---

#### LastModifierDecisionCamera { #lastmodifierdecisioncamera }

```cpp
TWeakObjectPtr< UComposableCameraInstance > LastModifierDecisionCamera
```

Type: TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:449

---

#### LastDesiredView { #lastdesiredview }

```cpp
FMinimalViewInfo LastDesiredView
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:452

---

#### bHasLastDesiredView { #bhaslastdesiredview }

```cpp
bool bHasLastDesiredView { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:454

---

#### bLastDesiredViewHadPostProcess { #blastdesiredviewhadpostprocess }

```cpp
bool bLastDesiredViewHadPostProcess { true }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:455

---

#### bIsImplicitlyActivating { #bisimplicitlyactivating }

```cpp
bool bIsImplicitlyActivating { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:462

Guard against re-entrant SetViewTarget calls during implicit activation. When the PCM calls ActivateNewCamera internally, the Director may call Super::SetViewTarget as part of its bookkeeping. The guard prevents that from recursing back into implicit activation.

---

#### ImplicitViewTargetSuppressionCount { #implicitviewtargetsuppressioncount }

```cpp
int32 ImplicitViewTargetSuppressionCount { 0 }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:463

---

#### ImplicitViewTargetContextName { #implicitviewtargetcontextname }

```cpp
FName ImplicitViewTargetContextName
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:469

Temporary context owned by standalone SetViewTarget(CameraActor) so switching back to a Pawn cleanly pops and resumes gameplay.

---

#### PendingImplicitViewTarget { #pendingimplicitviewtarget }

```cpp
TWeakObjectPtr< AActor > PendingImplicitViewTarget
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:470

---

#### ExplicitViewTargetDirector { #explicitviewtargetdirector }

```cpp
TWeakObjectPtr< UComposableCameraDirector > ExplicitViewTargetDirector
```

Type: TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:471

---

#### bIsUpdatingActions { #bisupdatingactions }

```cpp
bool bIsUpdatingActions { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:483

True only inside `UpdateActions`'s range-for over [`CameraActions`](#cameraactions). The public [`RemoveCameraAction`](#removecameraaction) checks this. When set, it performs the unbind half + queues the action into [`CameraActionsRemovalScratch`](#cameraactionsremovalscratch) instead of mutating the TSet directly. UpdateActions then does a single post-loop sweep that drains the scratch with `Remove`. Without this gate, a re-entrant `PCM->RemoveCameraAction` call would mutate the very TSet the caller is iterating, invalidating the range-for's hash buckets and crashing on the next advance. Outside UpdateActions, RemoveCameraAction is the regular "unbind + drop from TSet" public API.

---

#### PoseHistoryRing { #posehistoryring }

```cpp
TArray< FComposableCameraPoseHistoryEntry > PoseHistoryRing
```

Type: TArray< [`FComposableCameraPoseHistoryEntry`](../structs/FComposableCameraPoseHistoryEntry.md#fcomposablecameraposehistoryentry) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:495

---

#### PoseHistoryHead { #posehistoryhead }

```cpp
int32 PoseHistoryHead = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:496

---

#### PoseHistoryCountUsed { #posehistorycountused }

```cpp
int32 PoseHistoryCountUsed = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:497

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`DispatchCameraEvents`](#dispatchcameraevents)  |  |
| [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) * | [`GetActiveDirectorSafe`](#getactivedirectorsafe) `const` | Safe accessor for the current active director. Returns nullptr if `ContextStack` itself is null (subobject creation failed, post-teardown reentry, etc.) so callers can branch on the result without paying for a manual `ContextStack ? ... : nullptr` expression at every site. Public-edge call sites that need a guaranteed non-null director should use `ResolveActiveDirectorOrFallback` instead. |
| [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) * | [`ResolveActiveDirectorOrFallback`](#resolveactivedirectororfallback)  | Resolve a non-null director by: |
| `void` | [`UnbindCameraActionFromCamera`](#unbindcameraactionfromcamera)  | Unbind an action's delegates / node hooks from the running camera, but do NOT touch the [`CameraActions`](#cameraactions) TSet. Used by `UpdateActions`'s iterate-then-remove pattern (mutating the TSet during iteration is unsafe; the scratch + post-loop `Remove` handles the membership side). External callers wanting "remove and forget" should call the public [`RemoveCameraAction`](#removecameraaction), which composes this helper with the TSet drop. |
| `void` | [`BindCameraActionToRunningCamera`](#bindcameraactiontorunningcamera)  | Mirror of `UnbindCameraActionFromCamera`. The bind side of the per-Action delegate / node-hook setup. Pulled out of the public [`AddCameraAction`](#addcameraaction) body so the post-loop sweep in `UpdateActions` can finish the deferred-add path without duplicating the dispatch switch. No-op if Action or RunningCamera is null. |
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`RegisterCameraActionInstance`](#registercameraactioninstance)  |  |
| `void` | [`UpdateActions`](#updateactions)  |  |
| `void` | [`BuildModifierDebugString`](#buildmodifierdebugstring)  |  |
| `void` | [`ReconcileCameraEvaluation`](#reconcilecameraevaluation)  |  |
| `void` | [`ConstructImplicitViewTargetCamera`](#constructimplicitviewtargetcamera)  |  |
| `void` | [`CaptureCurrentFrameToPoseHistory`](#capturecurrentframetoposehistory)  | Capture one frame into the ring. Called from [`DoUpdateCamera`](#doupdatecamera) after [`CurrentCameraPose`](#currentcamerapose) is finalized. |

---

#### DispatchCameraEvents { #dispatchcameraevents }

```cpp
void DispatchCameraEvents()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:246

---

#### GetActiveDirectorSafe { #getactivedirectorsafe }

`const`

```cpp
UComposableCameraDirector * GetActiveDirectorSafe() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:262

Safe accessor for the current active director. Returns nullptr if `ContextStack` itself is null (subobject creation failed, post-teardown reentry, etc.) so callers can branch on the result without paying for a manual `ContextStack ? ... : nullptr` expression at every site. Public-edge call sites that need a guaranteed non-null director should use `ResolveActiveDirectorOrFallback` instead.

---

#### ResolveActiveDirectorOrFallback { #resolveactivedirectororfallback }

```cpp
UComposableCameraDirector * ResolveActiveDirectorOrFallback(const TCHAR * Caller)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:272

Resolve a non-null director by:

1. Trying the current active director (via `GetActiveDirectorSafe`)
1. Falling back to ensuring the project-settings base context Returns nullptr only if both paths fail (no stack, no configured context names). The single shared implementation prevents the "n public APIs, nin of them remembered to fall back" drift pattern that recurs whenever a new public entry-point is added. `Caller` is used purely to attribute the failure log. Pass a literal string.

---

#### UnbindCameraActionFromCamera { #unbindcameraactionfromcamera }

```cpp
void UnbindCameraActionFromCamera(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:280

Unbind an action's delegates / node hooks from the running camera, but do NOT touch the [`CameraActions`](#cameraactions) TSet. Used by `UpdateActions`'s iterate-then-remove pattern (mutating the TSet during iteration is unsafe; the scratch + post-loop `Remove` handles the membership side). External callers wanting "remove and forget" should call the public [`RemoveCameraAction`](#removecameraaction), which composes this helper with the TSet drop.

---

#### BindCameraActionToRunningCamera { #bindcameraactiontorunningcamera }

```cpp
void BindCameraActionToRunningCamera(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:287

Mirror of `UnbindCameraActionFromCamera`. The bind side of the per-Action delegate / node-hook setup. Pulled out of the public [`AddCameraAction`](#addcameraaction) body so the post-loop sweep in `UpdateActions` can finish the deferred-add path without duplicating the dispatch switch. No-op if Action or RunningCamera is null.

---

#### RegisterCameraActionInstance { #registercameraactioninstance }

```cpp
UComposableCameraActionBase * RegisterCameraActionInstance(UComposableCameraActionBase * Action, bool bOnlyForCurrentCamera)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:288

---

#### UpdateActions { #updateactions }

```cpp
void UpdateActions(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:292

---

#### BuildModifierDebugString { #buildmodifierdebugstring }

```cpp
void BuildModifierDebugString(FDisplayDebugManager & DisplayDebugManager)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:295

---

#### ReconcileCameraEvaluation { #reconcilecameraevaluation }

```cpp
void ReconcileCameraEvaluation()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:341

---

#### ConstructImplicitViewTargetCamera { #constructimplicitviewtargetcamera }

```cpp
void ConstructImplicitViewTargetCamera(UComposableCameraInstance * Camera)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:466

---

#### CaptureCurrentFrameToPoseHistory { #capturecurrentframetoposehistory }

```cpp
void CaptureCurrentFrameToPoseHistory()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraPlayerCameraManager.h:501

Capture one frame into the ring. Called from [`DoUpdateCamera`](#doupdatecamera) after [`CurrentCameraPose`](#currentcamerapose) is finalized.
