
# UComposableCameraLevelSequenceComponent { #ucomposablecameralevelsequencecomponent }

```cpp
#include <ComposableCameraLevelSequenceComponent.h>
```

```cpp
class UComposableCameraLevelSequenceComponent
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:117

> **Inherits:** `UActorComponent`

Actor component that drives a composable camera in the Level Sequence path.

Holds a [FComposableCameraTypeAssetReference](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference) (TypeAsset + editable Parameters / Variables bags) and references an OutputCineCameraComponent on the same Actor. On activation, the component spawns a transient [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase), runs its nodes each tick (without a PlayerCameraManager), and projects the resulting pose onto the CineCamera so Sequencer's Camera Cut Track and viewport Pilot both see the CCS camera natively via the standard UCameraComponent path.

Pure UActorComponent, not a USceneComponent. The component holds no transform of its own; it is a logic-and-data driver. The owning Actor is expected to provide a UCineCameraComponent as its RootComponent (that's what [AComposableCameraLevelSequenceActor](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) does), and to hand us the reference via OutputCineCameraComponent during construction. If a designer adds this component to an arbitrary Actor (BlueprintSpawnableComponent), OnRegister falls back to FindComponentByClass<UCineCameraComponent>(GetOwner()) . The component will then drive whatever CineCamera is first found on the owning Actor, or be a no-op if none exists.

{#classUComposableCameraLevelSequenceComponent_1autotoc_md5_1s1}

### Why ActorComponent not SceneComponent { #classUComposableCameraLevelSequenceComponent_1autotoc_md5 }
Previously this was a USceneComponent whose RootComponent role doubled as a parent for the CineCamera child. That arrangement collided with UE's DefaultSubobject semantics (a component creating its own CreateDefaultSubobject<UCineCameraComponent> registered the CineCamera as a sub-subobject of the component, invisible to the Actor's component tree and therefore invisible to USceneComponent::GetChildrenComponents and AActor::FindComponentByClass<UCameraComponent>). PCM::SetViewTarget's implicit-activation filter relies on that traversal and silently bailed, which manifested as "second camera never activates" for blended Camera Cut sections. See the diagnostic log that uncovered it.

With the CineCamera as the Actor's RootComponent and this component as a plain sibling UActorComponent, the engine's standard "find a CameraComponent
 on the actor" path trivially finds the root, PCM::SetViewTarget creates the proxy, and we go down the same fast path ACineCameraActor uses. No special-case walks needed.

Compatibility & responsibilities remain unchanged:

* PCM-independent evaluation (via [UE::ComposableCameras::ConstructCameraFromTypeAsset](../helpers/ComposableCameras.md#constructcamerafromtypeasset)).
* Per-tick bag ->RuntimeDataBlock re-sync before TickCamera.
* Pose projection to OutputCineCameraComponent (position + rotation only).
* On-demand tick gating via SetEvaluationEnabled.

### Friends

| Name | Description |
|------|-------------|
| [`FCCSReviewLegacyVariableTest`](#fccsreviewlegacyvariabletest)  |  |
| [`FComposableCameraBatch7LevelSequenceSubGraphUDSPreChangeTest`](#fcomposablecamerabatch7levelsequencesubgraphudsprechangetest)  |  |
| [`FComposableCameraBatch7InstanceInputsNoResetEveryFramePinTest`](#fcomposablecamerabatch7instanceinputsnoreseteveryframepintest)  |  |
| [`FComposableCameraBatch10WeakObjectPtrKeyFuncsTest`](#fcomposablecamerabatch10weakobjectptrkeyfuncstest)  |  |
| [`FComposableCameraBatch10SequencerPatchPersistentVariableTest`](#fcomposablecamerabatch10sequencerpatchpersistentvariabletest)  |  |

---

#### FCCSReviewLegacyVariableTest { #fccsreviewlegacyvariabletest }

```cpp
friend class FCCSReviewLegacyVariableTest
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:120

---

#### FComposableCameraBatch7LevelSequenceSubGraphUDSPreChangeTest { #fcomposablecamerabatch7levelsequencesubgraphudsprechangetest }

```cpp
friend class FComposableCameraBatch7LevelSequenceSubGraphUDSPreChangeTest
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:121

---

#### FComposableCameraBatch7InstanceInputsNoResetEveryFramePinTest { #fcomposablecamerabatch7instanceinputsnoreseteveryframepintest }

```cpp
friend class FComposableCameraBatch7InstanceInputsNoResetEveryFramePinTest
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:122

---

#### FComposableCameraBatch10WeakObjectPtrKeyFuncsTest { #fcomposablecamerabatch10weakobjectptrkeyfuncstest }

```cpp
friend class FComposableCameraBatch10WeakObjectPtrKeyFuncsTest
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:123

---

#### FComposableCameraBatch10SequencerPatchPersistentVariableTest { #fcomposablecamerabatch10sequencerpatchpersistentvariabletest }

```cpp
friend class FComposableCameraBatch10SequencerPatchPersistentVariableTest
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:124

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraTypeAssetReference`](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference) | [`TypeAssetReference`](#typeassetreference)  | The TypeAsset reference + its per-instance parameter and variable bags. Editing TypeAsset from the Details panel rebuilds the bags on PostEditChangeProperty; editing individual parameter values rebuilds the internal camera so the new values are reflected in the pose. Not BlueprintReadWrite: the nested FInstancedPropertyBag fields are not Blueprint-supported (see the struct comment). |
| `bool` | [`bCameraInstanceDriven`](#bcamerainstancedriven)  | Managed outputs are evaluated by MovieScene, including subframe render samples. |
| TObjectPtr< [`UMovieSceneComposableCameraInstanceTrack`](UMovieSceneComposableCameraInstanceTrack.md#umoviescenecomposablecamerainstancetrack) > | [`CameraInstanceOwner`](#camerainstanceowner)  | Persistent ownership also distinguishes a copied track from the original output. |
| `TObjectPtr< UCineCameraComponent >` | [`OutputCineCameraComponent`](#outputcinecameracomponent-1)  | Reference to the Actor's UCineCameraComponent used as the viewport terminal. Assigned by the owning Actor's constructor (primary path) or resolved in OnRegister via FindComponentByClass (fallback for arbitrary Actor hosts). The component does not own lifetime of the CineCamera. The Actor does. |

---

#### TypeAssetReference { #typeassetreference }

```cpp
FComposableCameraTypeAssetReference TypeAssetReference
```

Type: [`FComposableCameraTypeAssetReference`](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:136

The TypeAsset reference + its per-instance parameter and variable bags. Editing TypeAsset from the Details panel rebuilds the bags on PostEditChangeProperty; editing individual parameter values rebuilds the internal camera so the new values are reflected in the pose. Not BlueprintReadWrite: the nested FInstancedPropertyBag fields are not Blueprint-supported (see the struct comment).

---

#### bCameraInstanceDriven { #bcamerainstancedriven }

```cpp
bool bCameraInstanceDriven = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:140

Managed outputs are evaluated by MovieScene, including subframe render samples.

---

#### CameraInstanceOwner { #camerainstanceowner }

```cpp
TObjectPtr< UMovieSceneComposableCameraInstanceTrack > CameraInstanceOwner
```

Type: TObjectPtr< [`UMovieSceneComposableCameraInstanceTrack`](UMovieSceneComposableCameraInstanceTrack.md#umoviescenecomposablecamerainstancetrack) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:143

Persistent ownership also distinguishes a copied track from the original output.

---

#### OutputCineCameraComponent { #outputcinecameracomponent-1 }

```cpp
TObjectPtr< UCineCameraComponent > OutputCineCameraComponent
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:167

Reference to the Actor's UCineCameraComponent used as the viewport terminal. Assigned by the owning Actor's constructor (primary path) or resolved in OnRegister via FindComponentByClass (fallback for arbitrary Actor hosts). The component does not own lifetime of the CineCamera. The Actor does.

No edit/visible specifier on purpose: [`AComposableCameraLevelSequenceActor`](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) exposes the same `UCineCameraComponent` via its own [`OutputCineCameraComponent`](#outputcinecameracomponent-1) UPROPERTY (the surface designers actually use to author optics). Adding Visible/EditAnywhere here would create TWO UPROPERTY paths reaching the same component instance. When the Details panel walks the actor's property map, `UpdateSinglePropertyMapRecursive` follows both paths, hits the component on the second path, and recurses without cycle detection (StackOverflow inside SDetailsView::SetObjects on Track / actor selection). Plain `UPROPERTY()` keeps GC tracking + retains the value through serialization but skips Details panel walking.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraLevelSequenceComponent`](#ucomposablecameralevelsequencecomponent-1)  |  |
| `void` | [`EvaluateCameraInstance`](#evaluatecamerainstance)  |  |
| `void` | [`FlushPendingSequencerPatchOverlays`](#flushpendingsequencerpatchoverlays)  |  |
| `void` | [`ReleaseCameraInstance`](#releasecamerainstance)  |  |
| `bool` | [`HasCameraInstanceResult`](#hascamerainstanceresult) `const` `inline` |  |
| `void` | [`InvalidateCameraInstanceResult`](#invalidatecamerainstanceresult) `inline` |  |
| `void` | [`OnRegister`](#onregister) `virtual` `override` |  |
| `void` | [`OnUnregister`](#onunregister) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-5) `virtual` `override` |  |
| `void` | [`BeginDestroy`](#begindestroy-8) `virtual` `override` |  |
| `void` | [`TickComponent`](#tickcomponent-2) `virtual` `override` |  |
| `void` | [`SetEvaluationEnabled`](#setevaluationenabled)  | Enable or disable component-driven evaluation. |
| [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`GetInternalEvaluator`](#getinternalevaluator) `const` `inline` | Access the internal non-Actor evaluator for editor-side inspection / testing. |
| `void` | [`NotifyTypeAssetExternallyChanged`](#notifytypeassetexternallychanged)  | External "TypeAsset was just swapped" entry for non-Details-panel paths (e.g. the Sequencer track editor's "Camera Type Asset" picker). Performs the same chain `PostEditChangeProperty` does on a TypeAsset edit: rebuild parameter / variable bag layouts from the new asset, then destroy + respawn the InternalCamera so the next tick reflects the new TypeAsset. Caller is responsible for setting `TypeAssetReference.TypeAsset` before calling this. Marks the component dirty for transaction tracking. |
| `void` | [`SetSequencerPatchOverlay`](#setsequencerpatchoverlay)  | Push (or refresh) an overlay registration for `Section`. Called every frame the section is in-range. The pre-computed `EnvelopeAlpha` (from the section's playhead position via `PatchEnvelope::ComputeStatelessAlpha`) drives the BlendBy. The component caches a transient evaluator actor per section (lazy-spawned on first use, destroyed on Remove or component teardown). Intentionally accepts the parameter block by value. Caller builds it per-frame from the section's channel curves. |
| `void` | [`SetSequencerPatchOverlay`](#setsequencerpatchoverlay-1)  | Same as above with separate ExposedParameters / ExposedVariables blocks. |
| `void` | [`RemoveSequencerPatchOverlay`](#removesequencerpatchoverlay)  | Remove an overlay registration when the section leaves its range or when the TrackInstance shuts down. Destroys the cached evaluator actor. Idempotent. Safe to call on a section that wasn't registered. |
| `void` | [`RemoveSequencerPatchOverlay`](#removesequencerpatchoverlay-1)  |  |
| `void` | [`RemoveStaleSequencerPatchOverlays`](#removestalesequencerpatchoverlays)  | Prune any overlay entries whose section weak key has become stale/invalid. |
| `void` | [`BuildSequencerPatchSnapshot`](#buildsequencerpatchsnapshot) `const` | Capture this LS Component's currently-registered Sequencer patch overlays as Debug Panel snapshot rows. Called by the panel's `BuildPatchesLines` (it walks every LS Component in the world and merges results with the PatchManager-side snapshot). One snapshot row per overlay, sorted by the section's resolved LayerIndex (matches the per-tick apply order so the panel rows reflect actual composition order). Each entry has `Source = EComposableCameraPatchSource::Sequencer` and `HostActorName` populated so the renderer can prefix "[Seq]" / suffix "on Actor". |

---

#### UComposableCameraLevelSequenceComponent { #ucomposablecameralevelsequencecomponent-1 }

```cpp
UComposableCameraLevelSequenceComponent()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:127

---

#### EvaluateCameraInstance { #evaluatecamerainstance }

```cpp
void EvaluateCameraInstance(const UComposableCameraInstanceData & Values, float DeltaTime, bool bReset)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:144

---

#### FlushPendingSequencerPatchOverlays { #flushpendingsequencerpatchoverlays }

```cpp
void FlushPendingSequencerPatchOverlays()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:145

---

#### ReleaseCameraInstance { #releasecamerainstance }

```cpp
void ReleaseCameraInstance()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:146

---

#### HasCameraInstanceResult { #hascamerainstanceresult }

`const` `inline`

```cpp
inline bool HasCameraInstanceResult() const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:147

---

#### InvalidateCameraInstanceResult { #invalidatecamerainstanceresult }

`inline`

```cpp
inline void InvalidateCameraInstanceResult()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:148

---

#### OnRegister { #onregister }

`virtual` `override`

```cpp
virtual void OnRegister() override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:170

---

#### OnUnregister { #onunregister }

`virtual` `override`

```cpp
virtual void OnUnregister() override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:171

---

#### EndPlay { #endplay-5 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:172

---

#### BeginDestroy { #begindestroy-8 }

`virtual` `override`

```cpp
virtual void BeginDestroy() override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:173

---

#### TickComponent { #tickcomponent-2 }

`virtual` `override`

```cpp
virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction * ThisTickFunction) override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:174

---

#### SetEvaluationEnabled { #setevaluationenabled }

```cpp
void SetEvaluationEnabled(bool bEnabled)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:191

Enable or disable component-driven evaluation.

Level Sequence Spawn Tracks own actor lifetime. This flag is a local component switch used by teardown / external hosts; disabling destroys the transient internal camera, and enabling evaluates lazily on the next tick.

---

#### GetInternalEvaluator { #getinternalevaluator }

`const` `inline`

```cpp
inline FComposableCameraEvaluator * GetInternalEvaluator() const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:194

Access the internal non-Actor evaluator for editor-side inspection / testing.

---

#### NotifyTypeAssetExternallyChanged { #notifytypeassetexternallychanged }

```cpp
void NotifyTypeAssetExternallyChanged()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:203

External "TypeAsset was just swapped" entry for non-Details-panel paths (e.g. the Sequencer track editor's "Camera Type Asset" picker). Performs the same chain `PostEditChangeProperty` does on a TypeAsset edit: rebuild parameter / variable bag layouts from the new asset, then destroy + respawn the InternalCamera so the next tick reflects the new TypeAsset. Caller is responsible for setting `TypeAssetReference.TypeAsset` before calling this. Marks the component dirty for transaction tracking.

---

#### SetSequencerPatchOverlay { #setsequencerpatchoverlay }

```cpp
void SetSequencerPatchOverlay(UMovieSceneComposableCameraPatchSection * Section, const FComposableCameraParameterBlock & Parameters, float EnvelopeAlpha)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:236

Push (or refresh) an overlay registration for `Section`. Called every frame the section is in-range. The pre-computed `EnvelopeAlpha` (from the section's playhead position via `PatchEnvelope::ComputeStatelessAlpha`) drives the BlendBy. The component caches a transient evaluator actor per section (lazy-spawned on first use, destroyed on Remove or component teardown). Intentionally accepts the parameter block by value. Caller builds it per-frame from the section's channel curves.

---

#### SetSequencerPatchOverlay { #setsequencerpatchoverlay-1 }

```cpp
void SetSequencerPatchOverlay(UMovieSceneComposableCameraPatchSection * Section, const FComposableCameraParameterBlock & Parameters, const FComposableCameraParameterBlock & Variables, float EnvelopeAlpha)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:241

Same as above with separate ExposedParameters / ExposedVariables blocks.

---

#### RemoveSequencerPatchOverlay { #removesequencerpatchoverlay }

```cpp
void RemoveSequencerPatchOverlay(UMovieSceneComposableCameraPatchSection * Section)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:250

Remove an overlay registration when the section leaves its range or when the TrackInstance shuts down. Destroys the cached evaluator actor. Idempotent. Safe to call on a section that wasn't registered.

---

#### RemoveSequencerPatchOverlay { #removesequencerpatchoverlay-1 }

```cpp
void RemoveSequencerPatchOverlay(const TWeakObjectPtr< UMovieSceneComposableCameraPatchSection > & SectionKey)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:251

---

#### RemoveStaleSequencerPatchOverlays { #removestalesequencerpatchoverlays }

```cpp
void RemoveStaleSequencerPatchOverlays()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:254

Prune any overlay entries whose section weak key has become stale/invalid.

---

#### BuildSequencerPatchSnapshot { #buildsequencerpatchsnapshot }

`const`

```cpp
void BuildSequencerPatchSnapshot(TArray< struct FComposableCameraPatchSnapshot > & OutPatches) const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:264

Capture this LS Component's currently-registered Sequencer patch overlays as Debug Panel snapshot rows. Called by the panel's `BuildPatchesLines` (it walks every LS Component in the world and merges results with the PatchManager-side snapshot). One snapshot row per overlay, sorted by the section's resolved LayerIndex (matches the per-tick apply order so the panel rows reflect actual composition order). Each entry has `Source = EComposableCameraPatchSource::Sequencer` and `HostActorName` populated so the renderer can prefix "[Seq]" / suffix "on Actor".

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| const [`FRegisteredComponentSet`](#fregisteredcomponentset) & | [`GetRegisteredComponents`](#getregisteredcomponents) `static` | Active registered LS components (game-thread only), avoiding GetObjectsOfClass scans in debug inspectors. |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-19) `static` | Walk UObject references inside the non-UPROPERTY-reflected `SequencerPatchOverlays` map and `InternalEvaluator`. |

---

#### GetRegisteredComponents { #getregisteredcomponents }

`static`

```cpp
static const FRegisteredComponentSet & GetRegisteredComponents()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:271

Active registered LS components (game-thread only), avoiding GetObjectsOfClass scans in debug inspectors.

---

#### AddReferencedObjects { #addreferencedobjects-19 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:408

Walk UObject references inside the non-UPROPERTY-reflected `SequencerPatchOverlays` map and `InternalEvaluator`.

### Public Types

| Name | Description |
|------|-------------|
| [`FRegisteredComponentSet`](#fregisteredcomponentset)  |  |

---

#### FRegisteredComponentSet { #fregisteredcomponentset }

```cpp
using FRegisteredComponentSet = TSet< TWeakObjectPtr< UComposableCameraLevelSequenceComponent >, TWeakObjectPtrSetKeyFuncs< TWeakObjectPtr< UComposableCameraLevelSequenceComponent > > >
```

Type: TSet< TWeakObjectPtr< [`UComposableCameraLevelSequenceComponent`](#ucomposablecameralevelsequencecomponent) >, TWeakObjectPtrSetKeyFuncs< TWeakObjectPtr< [`UComposableCameraLevelSequenceComponent`](#ucomposablecameralevelsequencecomponent) > > >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:266

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > | [`InternalEvaluator`](#internalevaluator)  | Clear all active patch overlays (used when stopping or tearing down). Pure non-Actor internal evaluator constructed lazily on first evaluation (zero SpawnActor). Tracked via [UComposableCameraLevelSequenceComponent::AddReferencedObjects](#addreferencedobjects-19). |
| [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`ReusableEvaluationBlock`](#reusableevaluationblock)  | Reused across EvaluateOnce ticks so per-frame bag sync does not allocate new TMap buckets. |
| [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`ReusableVariableEvaluationBlock`](#reusablevariableevaluationblock)  | Reused ExposedVariables block for EvaluateOnce (separate namespace from ReusableEvaluationBlock). |
| `uint32` | [`FreeStandingTypeRevision`](#freestandingtyperevision)  | TypeAsset EvaluationRevision latched when the free-standing InternalEvaluator was built. |
| [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`ReusableOverlayEvaluationBlock`](#reusableoverlayevaluationblock)  | Reused across ApplySequencerPatchOverlays ticks so persistent-variable filtering avoids per-frame TMap heap churn. |
| [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`LastAppliedVariablesSnapshot`](#lastappliedvariablessnapshot-1)  | Snapshot of last-applied Variables bag values so un-animated persistent ExposedVariables keep graph mutations across ticks. |
| `FInstancedPropertyBag` | [`LastAppliedInstanceVariables`](#lastappliedinstancevariables)  | Transient snapshot of last-applied Variables bag for bCameraInstanceDriven mode so persistent (!bResetEveryFrame) exposed variables preserve runtime SetVariable mutations. |
| [`FComposableCameraCompositionFramingNodeEvaluator`](../structs/FComposableCameraCompositionFramingNodeEvaluator.md#fcomposablecameracompositionframingnodeevaluator) * | [`CachedFramingEvaluator`](#cachedframingevaluator)  | Cached first CompositionFramingNodeEvaluator in InternalEvaluator's Arena (invalidated with InternalEvaluator). |
| TWeakObjectPtr< [`UComposableCameraCompositionFramingNode`](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode) > | [`CachedFramingNode`](#cachedframingnode)  | Legacy UObject fallback framing node cache. |
| `FTransform` | [`CameraInstanceInitialTransform`](#camerainstanceinitialtransform)  |  |
| `bool` | [`bHasCameraInstanceInitialTransform`](#bhascamerainstanceinitialtransform)  |  |
| `uint32` | [`CameraInstanceTypeRevision`](#camerainstancetyperevision)  |  |
| `bool` | [`bHasCameraInstanceResult`](#bhascamerainstanceresult)  |  |
| `bool` | [`bSequencerPatchOverlayDirty`](#bsequencerpatchoverlaydirty)  |  |
| `bool` | [`bEvaluationEnabled`](#bevaluationenabled)  | Local evaluation switch; see SetEvaluationEnabled. |
| `bool` | [`bEvaluateNextTickWithZeroDelta`](#bevaluatenexttickwithzerodelta)  | One-shot zero-delta evaluation consumed by TickComponent after enabling. |
| `FSequencerPatchOverlayMap` | [`SequencerPatchOverlays`](#sequencerpatchoverlays)  |  |
| `TWeakObjectPtr< UMovieSceneSequencePlayer >` | [`CachedOwningSequencePlayer`](#cachedowningsequenceplayer)  | Runtime player cache used for Sequencer-aware DeltaTime scaling. Weak because players can disappear during Sequencer rebuild / PIE teardown. |

---

#### InternalEvaluator { #internalevaluator }

```cpp
TSharedPtr< FComposableCameraEvaluator > InternalEvaluator
```

Type: TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:292

Clear all active patch overlays (used when stopping or tearing down). Pure non-Actor internal evaluator constructed lazily on first evaluation (zero SpawnActor). Tracked via [UComposableCameraLevelSequenceComponent::AddReferencedObjects](#addreferencedobjects-19).

---

#### ReusableEvaluationBlock { #reusableevaluationblock }

```cpp
FComposableCameraParameterBlock ReusableEvaluationBlock
```

Type: [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:296

Reused across EvaluateOnce ticks so per-frame bag sync does not allocate new TMap buckets.

---

#### ReusableVariableEvaluationBlock { #reusablevariableevaluationblock }

```cpp
FComposableCameraParameterBlock ReusableVariableEvaluationBlock
```

Type: [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:300

Reused ExposedVariables block for EvaluateOnce (separate namespace from ReusableEvaluationBlock).

---

#### FreeStandingTypeRevision { #freestandingtyperevision }

```cpp
uint32 FreeStandingTypeRevision = 0
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:303

TypeAsset EvaluationRevision latched when the free-standing InternalEvaluator was built.

---

#### ReusableOverlayEvaluationBlock { #reusableoverlayevaluationblock }

```cpp
FComposableCameraParameterBlock ReusableOverlayEvaluationBlock
```

Type: [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:307

Reused across ApplySequencerPatchOverlays ticks so persistent-variable filtering avoids per-frame TMap heap churn.

---

#### LastAppliedVariablesSnapshot { #lastappliedvariablessnapshot-1 }

```cpp
FComposableCameraParameterBlock LastAppliedVariablesSnapshot
```

Type: [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:311

Snapshot of last-applied Variables bag values so un-animated persistent ExposedVariables keep graph mutations across ticks.

---

#### LastAppliedInstanceVariables { #lastappliedinstancevariables }

```cpp
FInstancedPropertyBag LastAppliedInstanceVariables
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:316

Transient snapshot of last-applied Variables bag for bCameraInstanceDriven mode so persistent (!bResetEveryFrame) exposed variables preserve runtime SetVariable mutations.

---

#### CachedFramingEvaluator { #cachedframingevaluator }

```cpp
FComposableCameraCompositionFramingNodeEvaluator * CachedFramingEvaluator = nullptr
```

Type: [`FComposableCameraCompositionFramingNodeEvaluator`](../structs/FComposableCameraCompositionFramingNodeEvaluator.md#fcomposablecameracompositionframingnodeevaluator) *

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:319

Cached first CompositionFramingNodeEvaluator in InternalEvaluator's Arena (invalidated with InternalEvaluator).

---

#### CachedFramingNode { #cachedframingnode }

```cpp
TWeakObjectPtr< UComposableCameraCompositionFramingNode > CachedFramingNode
```

Type: TWeakObjectPtr< [`UComposableCameraCompositionFramingNode`](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:321

Legacy UObject fallback framing node cache.

---

#### CameraInstanceInitialTransform { #camerainstanceinitialtransform }

```cpp
FTransform CameraInstanceInitialTransform = FTransform::Identity
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:323

---

#### bHasCameraInstanceInitialTransform { #bhascamerainstanceinitialtransform }

```cpp
bool bHasCameraInstanceInitialTransform = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:324

---

#### CameraInstanceTypeRevision { #camerainstancetyperevision }

```cpp
uint32 CameraInstanceTypeRevision = 0
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:325

---

#### bHasCameraInstanceResult { #bhascamerainstanceresult }

```cpp
bool bHasCameraInstanceResult = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:326

---

#### bSequencerPatchOverlayDirty { #bsequencerpatchoverlaydirty }

```cpp
bool bSequencerPatchOverlayDirty = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:327

---

#### bEvaluationEnabled { #bevaluationenabled }

```cpp
bool bEvaluationEnabled = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:330

Local evaluation switch; see SetEvaluationEnabled.

---

#### bEvaluateNextTickWithZeroDelta { #bevaluatenexttickwithzerodelta }

```cpp
bool bEvaluateNextTickWithZeroDelta = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:333

One-shot zero-delta evaluation consumed by TickComponent after enabling.

---

#### SequencerPatchOverlays { #sequencerpatchoverlays }

```cpp
FSequencerPatchOverlayMap SequencerPatchOverlays
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:399

---

#### CachedOwningSequencePlayer { #cachedowningsequenceplayer }

```cpp
TWeakObjectPtr< UMovieSceneSequencePlayer > CachedOwningSequencePlayer
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:403

Runtime player cache used for Sequencer-aware DeltaTime scaling. Weak because players can disappear during Sequencer rebuild / PIE teardown.

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`EnsureInternalCamera`](#ensureinternalcamera)  | Spawn InternalCamera if it doesn't exist yet, then call ConstructCameraFromTypeAsset with the current bag values. Safe to call repeatedly; reuses an existing camera when the TypeAsset hasn't changed. |
| `void` | [`RebuildInternalCamera`](#rebuildinternalcamera)  | Destroy InternalCamera and spawn a fresh one. Called from PostEditChangeProperty when TypeAsset changes. |
| [`EComposableCameraTraceProjectionStatus`](../enumerations/Enumerations.md#ecomposablecameratraceprojectionstatus) | [`ProjectPoseToCineCamera`](#projectposetocinecamera)  | Project a pose into OutputCineCameraComponent. Position and rotation are written unconditionally unless framing failed; optics are projected for managed CameraInstance outputs or when an active Patch overlay forces FOV. |
| `void` | [`DestroyInternalCamera`](#destroyinternalcamera)  | Release the internal evaluator and all Sequencer patch/shot overlays. |
| `void` | [`ReleaseInternalEvaluatorOnly`](#releaseinternalevaluatoronly)  |  |
| `void` | [`ApplyOverlayParameterInputs`](#applyoverlayparameterinputs)  | Apply ExposedParameters, bResetEveryFrame ExposedVariables, and changed/initial persistent ExposedVariables from Overlay.LatestParameters onto Overlay.Evaluator's runtime data block. |
| `bool` | [`ApplySequencerPatchOverlays`](#applysequencerpatchoverlays)  | Apply every active patch overlay (sorted by the section's resolved LayerIndex) onto `InOutPose`. Returns true when at least one overlay with Alpha > 0 applied. |
| `float` | [`ResolveSequencerAwareDeltaTime`](#resolvesequencerawaredeltatime)  | Resolve a DeltaTime that follows the owning Level Sequence playback speed. Falls back to world DeltaTime when this component is not owned by a Sequencer-spawned actor or no player can be found. |
| `UMovieSceneSequencePlayer *` | [`ResolveOwningSequencePlayer`](#resolveowningsequenceplayer)  | Find the runtime sequence player whose spawn register owns this component's Actor. Editor preview resolves through EditorHooks instead. |
| `void` | [`EvaluateOnce`](#evaluateonce)  | Run one full evaluation pass (parameter block sync -> InternalEvaluator TickEvaluator -> patch overlays -> CineCamera projection). |

---

#### EnsureInternalCamera { #ensureinternalcamera }

```cpp
void EnsureInternalCamera(const UComposableCameraInstanceData * InstanceValues = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:338

Spawn InternalCamera if it doesn't exist yet, then call ConstructCameraFromTypeAsset with the current bag values. Safe to call repeatedly; reuses an existing camera when the TypeAsset hasn't changed.

---

#### RebuildInternalCamera { #rebuildinternalcamera }

```cpp
void RebuildInternalCamera()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:342

Destroy InternalCamera and spawn a fresh one. Called from PostEditChangeProperty when TypeAsset changes.

---

#### ProjectPoseToCineCamera { #projectposetocinecamera }

```cpp
EComposableCameraTraceProjectionStatus ProjectPoseToCineCamera(const FComposableCameraPose & Pose, bool bForceProjectOptics = false)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:347

Project a pose into OutputCineCameraComponent. Position and rotation are written unconditionally unless framing failed; optics are projected for managed CameraInstance outputs or when an active Patch overlay forces FOV.

---

#### DestroyInternalCamera { #destroyinternalcamera }

```cpp
void DestroyInternalCamera()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:357

Release the internal evaluator and all Sequencer patch/shot overlays.

---

#### ReleaseInternalEvaluatorOnly { #releaseinternalevaluatoronly }

```cpp
void ReleaseInternalEvaluatorOnly()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:358

---

#### ApplyOverlayParameterInputs { #applyoverlayparameterinputs }

```cpp
void ApplyOverlayParameterInputs(const class UComposableCameraPatchTypeAsset & Asset, FComposableCameraSequencerPatchOverlay & Overlay)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:362

Apply ExposedParameters, bResetEveryFrame ExposedVariables, and changed/initial persistent ExposedVariables from Overlay.LatestParameters onto Overlay.Evaluator's runtime data block.

---

#### ApplySequencerPatchOverlays { #applysequencerpatchoverlays }

```cpp
bool ApplySequencerPatchOverlays(FComposableCameraPose & InOutPose, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:368

Apply every active patch overlay (sorted by the section's resolved LayerIndex) onto `InOutPose`. Returns true when at least one overlay with Alpha > 0 applied.

---

#### ResolveSequencerAwareDeltaTime { #resolvesequencerawaredeltatime }

```cpp
float ResolveSequencerAwareDeltaTime(float WorldDeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:373

Resolve a DeltaTime that follows the owning Level Sequence playback speed. Falls back to world DeltaTime when this component is not owned by a Sequencer-spawned actor or no player can be found.

---

#### ResolveOwningSequencePlayer { #resolveowningsequenceplayer }

```cpp
UMovieSceneSequencePlayer * ResolveOwningSequencePlayer()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:377

Find the runtime sequence player whose spawn register owns this component's Actor. Editor preview resolves through EditorHooks instead.

---

#### EvaluateOnce { #evaluateonce }

```cpp
void EvaluateOnce(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:413

Run one full evaluation pass (parameter block sync -> InternalEvaluator TickEvaluator -> patch overlays -> CineCamera projection).
