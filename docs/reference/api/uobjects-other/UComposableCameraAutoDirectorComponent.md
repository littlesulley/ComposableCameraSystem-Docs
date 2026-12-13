
# UComposableCameraAutoDirectorComponent { #ucomposablecameraautodirectorcomponent }

```cpp
#include <ComposableCameraAutoDirectorComponent.h>
```

```cpp
class UComposableCameraAutoDirectorComponent
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:39

> **Inherits:** `UActorComponent`

Lightweight gameplay camera state evaluation component.

Attach to a PlayerController or Pawn and assign a [UComposableCameraAutoDirectorDataAsset](../data-assets/UComposableCameraAutoDirectorDataAsset.md#ucomposablecameraautodirectordataasset). Each frame (zero heap allocations on steady-state frames), aggregates GameplayTags from:

1. Subject Actor / Possessed Pawn (via IGameplayTagAssetInterface, if implemented)
1. Owning PlayerController (via IGameplayTagAssetInterface, if implemented)
1. Component-owned LooseTags (mutated from Blueprint or C++ without requiring GAS)

Evaluates enabled rules in priority order with ActivationDelay / MinActiveDuration anti-thrash hysteresis, injects SubjectActor into PivotActor automatically, and respects external modal contexts (such as Cutscenes) on the Tier-1 ContextStack.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraAutoDirectorDataAsset`](../data-assets/UComposableCameraAutoDirectorDataAsset.md#ucomposablecameraautodirectordataasset) > | [`AutoDirectorAsset`](#autodirectorasset)  | Rule table driving automatic camera selection. |
| `bool` | [`bAutoEvaluate`](#bautoevaluate)  | When true, evaluates rules automatically every tick. |
| `FName` | [`ExplicitTargetContextName`](#explicittargetcontextname)  | Optional component-level context override when AutoDirectorAsset uses BaseContext policy. Leave NAME_None to use AutoDirectorAsset->TargetContextName (or the foundational base context). |
| `FGameplayTagContainer` | [`LooseTags`](#loosetags)  | Component-local gameplay tags merged with Subject and Controller IGameplayTagAssetInterface tags. Enables pure Blueprint / EnhancedInput camera state driving without requiring GameplayAbilities (GAS). |
| `FOnComposableCameraAutoDirectorRuleChanged` | [`OnActiveRuleChanged`](#onactiverulechanged)  | Broadcast whenever the active winning rule changes. |

---

#### AutoDirectorAsset { #autodirectorasset }

```cpp
TObjectPtr< UComposableCameraAutoDirectorDataAsset > AutoDirectorAsset
```

Type: TObjectPtr< [`UComposableCameraAutoDirectorDataAsset`](../data-assets/UComposableCameraAutoDirectorDataAsset.md#ucomposablecameraautodirectordataasset) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:48

Rule table driving automatic camera selection.

---

#### bAutoEvaluate { #bautoevaluate }

```cpp
bool bAutoEvaluate = true
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:52

When true, evaluates rules automatically every tick.

---

#### ExplicitTargetContextName { #explicittargetcontextname }

```cpp
FName ExplicitTargetContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:60

Optional component-level context override when AutoDirectorAsset uses BaseContext policy. Leave NAME_None to use AutoDirectorAsset->TargetContextName (or the foundational base context).

---

#### LooseTags { #loosetags }

```cpp
FGameplayTagContainer LooseTags
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:67

Component-local gameplay tags merged with Subject and Controller IGameplayTagAssetInterface tags. Enables pure Blueprint / EnhancedInput camera state driving without requiring GameplayAbilities (GAS).

---

#### OnActiveRuleChanged { #onactiverulechanged }

```cpp
FOnComposableCameraAutoDirectorRuleChanged OnActiveRuleChanged
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:71

Broadcast whenever the active winning rule changes.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraAutoDirectorComponent`](#ucomposablecameraautodirectorcomponent-1)  |  |
| `void` | [`BeginPlay`](#beginplay-4) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-4) `virtual` `override` |  |
| `void` | [`TickComponent`](#tickcomponent-1) `virtual` `override` |  |
| `void` | [`SetAutoDirectorAsset`](#setautodirectorasset)  | Swap the active Auto-Director DataAsset at runtime, preload its rules, and optionally evaluate immediately. |
| `void` | [`SetAutoEvaluateEnabled`](#setautoevaluateenabled)  | Enable or disable per-frame automatic evaluation. |
| `void` | [`AddCameraStateTag`](#addcamerastatetag)  | Add a loose camera state tag (e.g. Camera.State.Aiming). |
| `void` | [`RemoveCameraStateTag`](#removecamerastatetag)  | Remove a loose camera state tag. |
| `void` | [`SetCameraStateTagActive`](#setcamerastatetagactive)  | Set whether a loose camera state tag is present or absent. |
| `void` | [`ClearCameraStateTags`](#clearcamerastatetags)  | Remove all loose camera state tags on this component. |
| `void` | [`SetExplicitSubjectActor`](#setexplicitsubjectactor)  | Override the subject actor evaluated for tags, velocity, and PivotActor auto-binding (nullptr = auto-resolve possessed Pawn). |
| `void` | [`SetExplicitCameraManager`](#setexplicitcameramanager)  | Override the target PlayerCameraManager (nullptr = auto-resolve from owning PlayerController). |
| `void` | [`ForceReevaluateNow`](#forcereevaluatenow)  | Force an immediate rule evaluation pass (DeltaTime = 0). |
| `void` | [`EvaluateDirector`](#evaluatedirector)  | Run one deterministic evaluation step with explicit DeltaTime. |
| `FName` | [`GetActiveRuleName`](#getactiverulename) `const` `inline` | Name of the currently latched rule (or NAME_None if no rule is active). |
| `int32` | [`GetActiveRuleIndex`](#getactiveruleindex) `const` `inline` | Index of the currently latched rule in AutoDirectorAsset->Rules (or INDEX_NONE). |
| `const FGameplayTagContainer &` | [`GetLastAggregatedTags`](#getlastaggregatedtags) `const` `inline` | Snapshot of the last aggregated GameplayTagContainer evaluated by this component. |
| `FName` | [`GetManagedTemporaryContextName`](#getmanagedtemporarycontextname) `const` `inline` | Managed temporary context name when using ManagedTemporaryContext policy (NAME_None otherwise). |
| `FString` | [`BuildDebugSummary`](#builddebugsummary) `const` | Build a compact one-line diagnostic summary for Debug HUD and CCS.Dump.Stack / CCS.Dump.All. |

---

#### UComposableCameraAutoDirectorComponent { #ucomposablecameraautodirectorcomponent-1 }

```cpp
UComposableCameraAutoDirectorComponent()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:44

---

#### BeginPlay { #beginplay-4 }

`virtual` `override`

```cpp
virtual void BeginPlay() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:75

---

#### EndPlay { #endplay-4 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:76

---

#### TickComponent { #tickcomponent-1 }

`virtual` `override`

```cpp
virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction * ThisTickFunction) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:77

---

#### SetAutoDirectorAsset { #setautodirectorasset }

```cpp
void SetAutoDirectorAsset(UComposableCameraAutoDirectorDataAsset * NewAsset, bool bEvaluateImmediately = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:83

Swap the active Auto-Director DataAsset at runtime, preload its rules, and optionally evaluate immediately.

---

#### SetAutoEvaluateEnabled { #setautoevaluateenabled }

```cpp
void SetAutoEvaluateEnabled(bool bEnabled)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:87

Enable or disable per-frame automatic evaluation.

---

#### AddCameraStateTag { #addcamerastatetag }

```cpp
void AddCameraStateTag(FGameplayTag Tag)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:91

Add a loose camera state tag (e.g. Camera.State.Aiming).

---

#### RemoveCameraStateTag { #removecamerastatetag }

```cpp
void RemoveCameraStateTag(FGameplayTag Tag)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:95

Remove a loose camera state tag.

---

#### SetCameraStateTagActive { #setcamerastatetagactive }

```cpp
void SetCameraStateTagActive(FGameplayTag Tag, bool bActive)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:99

Set whether a loose camera state tag is present or absent.

---

#### ClearCameraStateTags { #clearcamerastatetags }

```cpp
void ClearCameraStateTags()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:103

Remove all loose camera state tags on this component.

---

#### SetExplicitSubjectActor { #setexplicitsubjectactor }

```cpp
void SetExplicitSubjectActor(AActor * NewSubjectActor)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:107

Override the subject actor evaluated for tags, velocity, and PivotActor auto-binding (nullptr = auto-resolve possessed Pawn).

---

#### SetExplicitCameraManager { #setexplicitcameramanager }

```cpp
void SetExplicitCameraManager(AComposableCameraPlayerCameraManager * NewCameraManager)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:110

Override the target PlayerCameraManager (nullptr = auto-resolve from owning PlayerController).

---

#### ForceReevaluateNow { #forcereevaluatenow }

```cpp
void ForceReevaluateNow()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:114

Force an immediate rule evaluation pass (DeltaTime = 0).

---

#### EvaluateDirector { #evaluatedirector }

```cpp
void EvaluateDirector(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:117

Run one deterministic evaluation step with explicit DeltaTime.

---

#### GetActiveRuleName { #getactiverulename }

`const` `inline`

```cpp
inline FName GetActiveRuleName() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:121

Name of the currently latched rule (or NAME_None if no rule is active).

---

#### GetActiveRuleIndex { #getactiveruleindex }

`const` `inline`

```cpp
inline int32 GetActiveRuleIndex() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:125

Index of the currently latched rule in AutoDirectorAsset->Rules (or INDEX_NONE).

---

#### GetLastAggregatedTags { #getlastaggregatedtags }

`const` `inline`

```cpp
inline const FGameplayTagContainer & GetLastAggregatedTags() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:129

Snapshot of the last aggregated GameplayTagContainer evaluated by this component.

---

#### GetManagedTemporaryContextName { #getmanagedtemporarycontextname }

`const` `inline`

```cpp
inline FName GetManagedTemporaryContextName() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:133

Managed temporary context name when using ManagedTemporaryContext policy (NAME_None otherwise).

---

#### BuildDebugSummary { #builddebugsummary }

`const`

```cpp
FString BuildDebugSummary() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:140

Build a compact one-line diagnostic summary for Debug HUD and CCS.Dump.Stack / CCS.Dump.All.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| const [`UComposableCameraAutoDirectorComponent`](#ucomposablecameraautodirectorcomponent) * | [`FindForCameraManager`](#findforcameramanager) `static` | Locate the active AutoDirectorComponent driving the specified PCM (checks possessed Pawn first, then PC). |

---

#### FindForCameraManager { #findforcameramanager }

`static`

```cpp
static const UComposableCameraAutoDirectorComponent * FindForCameraManager(const AComposableCameraPlayerCameraManager * CameraManager)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:137

Locate the active AutoDirectorComponent driving the specified PCM (checks possessed Pawn first, then PC).

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > > | [`CachedRuleTypeAssets`](#cachedruletypeassets)  | Preloaded TypeAssets parallel to AutoDirectorAsset->Rules so TickComponent never calls LoadSynchronous(). |
| TArray< TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > > | [`CachedRuleRowTransitions`](#cachedrulerowtransitions)  | Preloaded DataTableRow TransitionOverrides parallel to AutoDirectorAsset->Rules so TickComponent never calls LoadSynchronous(). |
| `TWeakObjectPtr< AActor >` | [`ExplicitSubjectActor`](#explicitsubjectactor)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`ExplicitCameraManager`](#explicitcameramanager)  |  |
| `TWeakObjectPtr< AActor >` | [`LastActivatedSubject`](#lastactivatedsubject)  |  |
| TWeakObjectPtr< [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) > | [`ActiveCameraInstance`](#activecamerainstance)  |  |
| TWeakObjectPtr< const [`UComposableCameraAutoDirectorDataAsset`](../data-assets/UComposableCameraAutoDirectorDataAsset.md#ucomposablecameraautodirectordataasset) > | [`CachedAssetForRules`](#cachedassetforrules)  |  |
| `FGameplayTagContainer` | [`ScratchAggregatedTags`](#scratchaggregatedtags)  | Pre-allocated tag buffers reused across frames to guarantee zero heap allocations on Tick. |
| `FGameplayTagContainer` | [`ScratchInterfaceQueryTags`](#scratchinterfacequerytags)  |  |
| `int32` | [`ActiveRuleIndex`](#activeruleindex)  |  |
| `FName` | [`ActiveRuleName`](#activerulename)  |  |
| `float` | [`ActiveRuleElapsed`](#activeruleelapsed)  |  |
| `int32` | [`PendingRuleIndex`](#pendingruleindex)  |  |
| `float` | [`PendingRuleElapsed`](#pendingruleelapsed)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`ManagedContextOwner`](#managedcontextowner)  |  |
| `FName` | [`ManagedTemporaryContextName`](#managedtemporarycontextname)  |  |
| `uint64` | [`EvaluationEpoch`](#evaluationepoch)  |  |

---

#### CachedRuleTypeAssets { #cachedruletypeassets }

```cpp
TArray< TObjectPtr< UComposableCameraTypeAsset > > CachedRuleTypeAssets
```

Type: TArray< TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:162

Preloaded TypeAssets parallel to AutoDirectorAsset->Rules so TickComponent never calls LoadSynchronous().

---

#### CachedRuleRowTransitions { #cachedrulerowtransitions }

```cpp
TArray< TObjectPtr< UComposableCameraTransitionDataAsset > > CachedRuleRowTransitions
```

Type: TArray< TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:166

Preloaded DataTableRow TransitionOverrides parallel to AutoDirectorAsset->Rules so TickComponent never calls LoadSynchronous().

---

#### ExplicitSubjectActor { #explicitsubjectactor }

```cpp
TWeakObjectPtr< AActor > ExplicitSubjectActor
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:168

---

#### ExplicitCameraManager { #explicitcameramanager }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > ExplicitCameraManager
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:169

---

#### LastActivatedSubject { #lastactivatedsubject }

```cpp
TWeakObjectPtr< AActor > LastActivatedSubject
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:170

---

#### ActiveCameraInstance { #activecamerainstance }

```cpp
TWeakObjectPtr< UComposableCameraInstance > ActiveCameraInstance
```

Type: TWeakObjectPtr< [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:171

---

#### CachedAssetForRules { #cachedassetforrules }

```cpp
TWeakObjectPtr< const UComposableCameraAutoDirectorDataAsset > CachedAssetForRules
```

Type: TWeakObjectPtr< const [`UComposableCameraAutoDirectorDataAsset`](../data-assets/UComposableCameraAutoDirectorDataAsset.md#ucomposablecameraautodirectordataasset) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:172

---

#### ScratchAggregatedTags { #scratchaggregatedtags }

```cpp
FGameplayTagContainer ScratchAggregatedTags
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:175

Pre-allocated tag buffers reused across frames to guarantee zero heap allocations on Tick.

---

#### ScratchInterfaceQueryTags { #scratchinterfacequerytags }

```cpp
FGameplayTagContainer ScratchInterfaceQueryTags
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:176

---

#### ActiveRuleIndex { #activeruleindex }

```cpp
int32 ActiveRuleIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:178

---

#### ActiveRuleName { #activerulename }

```cpp
FName ActiveRuleName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:179

---

#### ActiveRuleElapsed { #activeruleelapsed }

```cpp
float ActiveRuleElapsed = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:180

---

#### PendingRuleIndex { #pendingruleindex }

```cpp
int32 PendingRuleIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:182

---

#### PendingRuleElapsed { #pendingruleelapsed }

```cpp
float PendingRuleElapsed = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:183

---

#### ManagedContextOwner { #managedcontextowner }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > ManagedContextOwner
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:186

---

#### ManagedTemporaryContextName { #managedtemporarycontextname }

```cpp
FName ManagedTemporaryContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:187

---

#### EvaluationEpoch { #evaluationepoch }

```cpp
uint64 EvaluationEpoch = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:188

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RebuildRuleAssetCache`](#rebuildruleassetcache)  |  |
| `bool` | [`ResolveExecutionContext`](#resolveexecutioncontext) `const` |  |
| `void` | [`GatherAggregatedTags`](#gatheraggregatedtags)  |  |
| `int32` | [`SelectHighestPriorityMatchingRule`](#selecthighestprioritymatchingrule) `const` |  |
| `bool` | [`ActivateWinningRule`](#activatewinningrule)  |  |
| `void` | [`PopManagedTemporaryContextIfNeeded`](#popmanagedtemporarycontextifneeded)  |  |
| `void` | [`ReleaseContextIfManagerChanged`](#releasecontextifmanagerchanged)  |  |

---

#### RebuildRuleAssetCache { #rebuildruleassetcache }

```cpp
void RebuildRuleAssetCache()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:144

---

#### ResolveExecutionContext { #resolveexecutioncontext }

`const`

```cpp
bool ResolveExecutionContext(APlayerController *& OutController, AActor *& OutSubjectActor, AComposableCameraPlayerCameraManager *& OutCameraManager) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:145

---

#### GatherAggregatedTags { #gatheraggregatedtags }

```cpp
void GatherAggregatedTags(const AActor * SubjectActor, const APlayerController * Controller)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:149

---

#### SelectHighestPriorityMatchingRule { #selecthighestprioritymatchingrule }

`const`

```cpp
int32 SelectHighestPriorityMatchingRule(const AActor * SubjectActor, const AComposableCameraPlayerCameraManager * CameraManager) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:150

---

#### ActivateWinningRule { #activatewinningrule }

```cpp
bool ActivateWinningRule(int32 RuleIndex, AActor * SubjectActor, AComposableCameraPlayerCameraManager * CameraManager)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:153

---

#### PopManagedTemporaryContextIfNeeded { #popmanagedtemporarycontextifneeded }

```cpp
void PopManagedTemporaryContextIfNeeded()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:157

---

#### ReleaseContextIfManagerChanged { #releasecontextifmanagerchanged }

```cpp
void ReleaseContextIfManagerChanged()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:158
