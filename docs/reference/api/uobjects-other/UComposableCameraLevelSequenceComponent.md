
# UComposableCameraLevelSequenceComponent { #ucomposablecameralevelsequencecomponent }

```cpp
#include <ComposableCameraLevelSequenceComponent.h>
```

```cpp
class UComposableCameraLevelSequenceComponent
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:98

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

---

#### FCCSReviewLegacyVariableTest { #fccsreviewlegacyvariabletest }

```cpp
friend class FCCSReviewLegacyVariableTest
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:101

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

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:113

The TypeAsset reference + its per-instance parameter and variable bags. Editing TypeAsset from the Details panel rebuilds the bags on PostEditChangeProperty; editing individual parameter values rebuilds the internal camera so the new values are reflected in the pose. Not BlueprintReadWrite: the nested FInstancedPropertyBag fields are not Blueprint-supported (see the struct comment).

---

#### bCameraInstanceDriven { #bcamerainstancedriven }

```cpp
bool bCameraInstanceDriven = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:117

Managed outputs are evaluated by MovieScene, including subframe render samples.

---

#### CameraInstanceOwner { #camerainstanceowner }

```cpp
TObjectPtr< UMovieSceneComposableCameraInstanceTrack > CameraInstanceOwner
```

Type: TObjectPtr< [`UMovieSceneComposableCameraInstanceTrack`](UMovieSceneComposableCameraInstanceTrack.md#umoviescenecomposablecamerainstancetrack) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:120

Persistent ownership also distinguishes a copied track from the original output.

---

#### OutputCineCameraComponent { #outputcinecameracomponent-1 }

```cpp
TObjectPtr< UCineCameraComponent > OutputCineCameraComponent
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:143

Reference to the Actor's UCineCameraComponent used as the viewport terminal. Assigned by the owning Actor's constructor (primary path) or resolved in OnRegister via FindComponentByClass (fallback for arbitrary Actor hosts). The component does not own lifetime of the CineCamera. The Actor does.

No edit/visible specifier on purpose: [`AComposableCameraLevelSequenceActor`](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) exposes the same `UCineCameraComponent` via its own [`OutputCineCameraComponent`](#outputcinecameracomponent-1) UPROPERTY (the surface designers actually use to author optics). Adding Visible/EditAnywhere here would create TWO UPROPERTY paths reaching the same component instance. When the Details panel walks the actor's property map, `UpdateSinglePropertyMapRecursive` follows both paths, hits the component on the second path, and recurses without cycle detection (StackOverflow inside SDetailsView::SetObjects on Track / actor selection). Plain `UPROPERTY()` keeps GC tracking + retains the value through serialization but skips Details panel walking.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraLevelSequenceComponent`](#ucomposablecameralevelsequencecomponent-1)  |  |
| `void` | [`EvaluateCameraInstance`](#evaluatecamerainstance)  |  |
| `void` | [`ReleaseCameraInstance`](#releasecamerainstance)  |  |
| `bool` | [`HasCameraInstanceResult`](#hascamerainstanceresult) `const` `inline` |  |
| `void` | [`InvalidateCameraInstanceResult`](#invalidatecamerainstanceresult) `inline` |  |
| `void` | [`OnRegister`](#onregister) `virtual` `override` |  |
| `void` | [`OnUnregister`](#onunregister) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-2) `virtual` `override` |  |
| `void` | [`TickComponent`](#tickcomponent) `virtual` `override` |  |
| `void` | [`SetEvaluationEnabled`](#setevaluationenabled)  | Enable or disable component-driven evaluation. |
| [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`GetInternalEvaluator`](#getinternalevaluator) `const` `inline` | Access the internal non-Actor evaluator for editor-side inspection / testing. |
| `void` | [`NotifyTypeAssetExternallyChanged`](#notifytypeassetexternallychanged)  | External "TypeAsset was just swapped" entry for non-Details-panel paths (e.g. the Sequencer track editor's "Camera Type Asset" picker). Performs the same chain `PostEditChangeProperty` does on a TypeAsset edit: rebuild parameter / variable bag layouts from the new asset, then destroy + respawn the InternalCamera so the next tick reflects the new TypeAsset. Caller is responsible for setting `TypeAssetReference.TypeAsset` before calling this. Marks the component dirty for transaction tracking. |
| `void` | [`SetSequencerPatchOverlay`](#setsequencerpatchoverlay)  | Push (or refresh) an overlay registration for `Section`. Called every frame the section is in-range. The pre-computed `EnvelopeAlpha` (from the section's playhead position via `PatchEnvelope::ComputeStatelessAlpha`) drives the BlendBy. The component caches a transient evaluator actor per section (lazy-spawned on first use, destroyed on Remove or component teardown). Intentionally accepts the parameter block by value. Caller builds it per-frame from the section's channel curves. |
| `void` | [`RemoveSequencerPatchOverlay`](#removesequencerpatchoverlay)  | Remove an overlay registration when the section leaves its range or when the TrackInstance shuts down. Destroys the cached evaluator actor. Idempotent. Safe to call on a section that wasn't registered. |
| `void` | [`BuildSequencerPatchSnapshot`](#buildsequencerpatchsnapshot) `const` | Capture this LS Component's currently-registered Sequencer patch overlays as Debug Panel snapshot rows. Called by the panel's `BuildPatchesLines` (it walks every LS Component in the world and merges results with the PatchManager-side snapshot). One snapshot row per overlay, sorted by the section's resolved LayerIndex (matches the per-tick apply order so the panel rows reflect actual composition order). Each entry has `Source = EComposableCameraPatchSource::Sequencer` and `HostActorName` populated so the renderer can prefix "[Seq]" / suffix "on Actor". |

---

#### UComposableCameraLevelSequenceComponent { #ucomposablecameralevelsequencecomponent-1 }

```cpp
UComposableCameraLevelSequenceComponent()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:104

---

#### EvaluateCameraInstance { #evaluatecamerainstance }

```cpp
void EvaluateCameraInstance(const UComposableCameraInstanceData & Values, float DeltaTime, bool bReset)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:121

---

#### ReleaseCameraInstance { #releasecamerainstance }

```cpp
void ReleaseCameraInstance()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:122

---

#### HasCameraInstanceResult { #hascamerainstanceresult }

`const` `inline`

```cpp
inline bool HasCameraInstanceResult() const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:123

---

#### InvalidateCameraInstanceResult { #invalidatecamerainstanceresult }

`inline`

```cpp
inline void InvalidateCameraInstanceResult()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:124

---

#### OnRegister { #onregister }

`virtual` `override`

```cpp
virtual void OnRegister() override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:146

---

#### OnUnregister { #onunregister }

`virtual` `override`

```cpp
virtual void OnUnregister() override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:147

---

#### EndPlay { #endplay-2 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:148

---

#### TickComponent { #tickcomponent }

`virtual` `override`

```cpp
virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction * ThisTickFunction) override
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:149

---

#### SetEvaluationEnabled { #setevaluationenabled }

```cpp
void SetEvaluationEnabled(bool bEnabled)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:164

Enable or disable component-driven evaluation.

Level Sequence Spawn Tracks own actor lifetime. This flag is a local component switch used by teardown / external hosts; disabling destroys the transient internal camera, and enabling evaluates lazily on the next tick.

---

#### GetInternalEvaluator { #getinternalevaluator }

`const` `inline`

```cpp
inline FComposableCameraEvaluator * GetInternalEvaluator() const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:167

Access the internal non-Actor evaluator for editor-side inspection / testing.

---

#### NotifyTypeAssetExternallyChanged { #notifytypeassetexternallychanged }

```cpp
void NotifyTypeAssetExternallyChanged()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:176

External "TypeAsset was just swapped" entry for non-Details-panel paths (e.g. the Sequencer track editor's "Camera Type Asset" picker). Performs the same chain `PostEditChangeProperty` does on a TypeAsset edit: rebuild parameter / variable bag layouts from the new asset, then destroy + respawn the InternalCamera so the next tick reflects the new TypeAsset. Caller is responsible for setting `TypeAssetReference.TypeAsset` before calling this. Marks the component dirty for transaction tracking.

---

#### SetSequencerPatchOverlay { #setsequencerpatchoverlay }

```cpp
void SetSequencerPatchOverlay(UMovieSceneComposableCameraPatchSection * Section, const FComposableCameraParameterBlock & Parameters, float EnvelopeAlpha)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:209

Push (or refresh) an overlay registration for `Section`. Called every frame the section is in-range. The pre-computed `EnvelopeAlpha` (from the section's playhead position via `PatchEnvelope::ComputeStatelessAlpha`) drives the BlendBy. The component caches a transient evaluator actor per section (lazy-spawned on first use, destroyed on Remove or component teardown). Intentionally accepts the parameter block by value. Caller builds it per-frame from the section's channel curves.

---

#### RemoveSequencerPatchOverlay { #removesequencerpatchoverlay }

```cpp
void RemoveSequencerPatchOverlay(UMovieSceneComposableCameraPatchSection * Section)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:217

Remove an overlay registration when the section leaves its range or when the TrackInstance shuts down. Destroys the cached evaluator actor. Idempotent. Safe to call on a section that wasn't registered.

---

#### BuildSequencerPatchSnapshot { #buildsequencerpatchsnapshot }

`const`

```cpp
void BuildSequencerPatchSnapshot(TArray< struct FComposableCameraPatchSnapshot > & OutPatches) const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:227

Capture this LS Component's currently-registered Sequencer patch overlays as Debug Panel snapshot rows. Called by the panel's `BuildPatchesLines` (it walks every LS Component in the world and merges results with the PatchManager-side snapshot). One snapshot row per overlay, sorted by the section's resolved LayerIndex (matches the per-tick apply order so the panel rows reflect actual composition order). Each entry has `Source = EComposableCameraPatchSource::Sequencer` and `HostActorName` populated so the renderer can prefix "[Seq]" / suffix "on Actor".

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-14) `static` | Walk UObject references inside the non-UPROPERTY-reflected `SequencerPatchOverlays` map and `InternalEvaluator`. |

---

#### AddReferencedObjects { #addreferencedobjects-14 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:331

Walk UObject references inside the non-UPROPERTY-reflected `SequencerPatchOverlays` map and `InternalEvaluator`.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) > | [`InternalEvaluator`](#internalevaluator)  | Clear all active patch overlays (used when stopping or tearing down). Pure non-Actor internal evaluator constructed lazily on first evaluation (zero SpawnActor). Tracked via [UComposableCameraLevelSequenceComponent::AddReferencedObjects](#addreferencedobjects-14). |
| [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`ReusableEvaluationBlock`](#reusableevaluationblock)  | Reused across EvaluateOnce ticks so per-frame bag sync does not allocate new TMap buckets. |
| TWeakObjectPtr< [`UComposableCameraCompositionFramingNode`](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode) > | [`CachedFramingNode`](#cachedframingnode)  | Cached first CompositionFramingNode on InternalEvaluator->CameraNodes (invalidated with InternalEvaluator). |
| `FTransform` | [`CameraInstanceInitialTransform`](#camerainstanceinitialtransform)  |  |
| `bool` | [`bHasCameraInstanceInitialTransform`](#bhascamerainstanceinitialtransform)  |  |
| `uint32` | [`CameraInstanceTypeRevision`](#camerainstancetyperevision)  |  |
| `bool` | [`bHasCameraInstanceResult`](#bhascamerainstanceresult)  |  |
| `bool` | [`bEvaluationEnabled`](#bevaluationenabled)  | Local evaluation switch; see SetEvaluationEnabled. |
| `bool` | [`bEvaluateNextTickWithZeroDelta`](#bevaluatenexttickwithzerodelta)  | One-shot zero-delta evaluation consumed by TickComponent after enabling. |
| TMap< TWeakObjectPtr< [`UMovieSceneComposableCameraPatchSection`](UMovieSceneComposableCameraPatchSection.md#umoviescenecomposablecamerapatchsection) >, [`FComposableCameraSequencerPatchOverlay`](../structs/FComposableCameraSequencerPatchOverlay.md#fcomposablecamerasequencerpatchoverlay) > | [`SequencerPatchOverlays`](#sequencerpatchoverlays)  | Active overlays keyed by section. Key is `TWeakObjectPtr` (NOT `TObjectPtr`) so a stale section that's been GC'd can actually go stale. A strong-ref key would keep every Sequencer-side patch section alive forever, defeating the prune-on-tick path in `ApplySequencerPatchOverlays` that exists precisely to clean up overlays whose source section has been destroyed (Sequencer rebuild, asset reimport, undo across the section creation, etc.). TMap with TWeakObjectPtr keys cannot be UPROPERTY-reflected, so the inner `Evaluator` / `LatestParameters` UObject references are walked manually in [`AddReferencedObjects`](#addreferencedobjects-14) below. Without that override, the inner Evaluator actor would be GC-blind. The section pointer itself stays alive via Sequencer's own TrackInstance / SectionInterface ownership while it's a live edit target. |
| `TWeakObjectPtr< UMovieSceneSequencePlayer >` | [`CachedOwningSequencePlayer`](#cachedowningsequenceplayer)  | Runtime player cache used for Sequencer-aware DeltaTime scaling. Weak because players can disappear during Sequencer rebuild / PIE teardown. |

---

#### InternalEvaluator { #internalevaluator }

```cpp
TSharedPtr< FComposableCameraEvaluator > InternalEvaluator
```

Type: TSharedPtr< [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:248

Clear all active patch overlays (used when stopping or tearing down). Pure non-Actor internal evaluator constructed lazily on first evaluation (zero SpawnActor). Tracked via [UComposableCameraLevelSequenceComponent::AddReferencedObjects](#addreferencedobjects-14).

---

#### ReusableEvaluationBlock { #reusableevaluationblock }

```cpp
FComposableCameraParameterBlock ReusableEvaluationBlock
```

Type: [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:252

Reused across EvaluateOnce ticks so per-frame bag sync does not allocate new TMap buckets.

---

#### CachedFramingNode { #cachedframingnode }

```cpp
TWeakObjectPtr< UComposableCameraCompositionFramingNode > CachedFramingNode
```

Type: TWeakObjectPtr< [`UComposableCameraCompositionFramingNode`](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:255

Cached first CompositionFramingNode on InternalEvaluator->CameraNodes (invalidated with InternalEvaluator).

---

#### CameraInstanceInitialTransform { #camerainstanceinitialtransform }

```cpp
FTransform CameraInstanceInitialTransform = FTransform::Identity
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:257

---

#### bHasCameraInstanceInitialTransform { #bhascamerainstanceinitialtransform }

```cpp
bool bHasCameraInstanceInitialTransform = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:258

---

#### CameraInstanceTypeRevision { #camerainstancetyperevision }

```cpp
uint32 CameraInstanceTypeRevision = 0
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:259

---

#### bHasCameraInstanceResult { #bhascamerainstanceresult }

```cpp
bool bHasCameraInstanceResult = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:260

---

#### bEvaluationEnabled { #bevaluationenabled }

```cpp
bool bEvaluationEnabled = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:263

Local evaluation switch; see SetEvaluationEnabled.

---

#### bEvaluateNextTickWithZeroDelta { #bevaluatenexttickwithzerodelta }

```cpp
bool bEvaluateNextTickWithZeroDelta = false
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:266

One-shot zero-delta evaluation consumed by TickComponent after enabling.

---

#### SequencerPatchOverlays { #sequencerpatchoverlays }

```cpp
TMap< TWeakObjectPtr< UMovieSceneComposableCameraPatchSection >, FComposableCameraSequencerPatchOverlay > SequencerPatchOverlays
```

Type: TMap< TWeakObjectPtr< [`UMovieSceneComposableCameraPatchSection`](UMovieSceneComposableCameraPatchSection.md#umoviescenecomposablecamerapatchsection) >, [`FComposableCameraSequencerPatchOverlay`](../structs/FComposableCameraSequencerPatchOverlay.md#fcomposablecamerasequencerpatchoverlay) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:322

Active overlays keyed by section. Key is `TWeakObjectPtr` (NOT `TObjectPtr`) so a stale section that's been GC'd can actually go stale. A strong-ref key would keep every Sequencer-side patch section alive forever, defeating the prune-on-tick path in `ApplySequencerPatchOverlays` that exists precisely to clean up overlays whose source section has been destroyed (Sequencer rebuild, asset reimport, undo across the section creation, etc.). TMap with TWeakObjectPtr keys cannot be UPROPERTY-reflected, so the inner `Evaluator` / `LatestParameters` UObject references are walked manually in [`AddReferencedObjects`](#addreferencedobjects-14) below. Without that override, the inner Evaluator actor would be GC-blind. The section pointer itself stays alive via Sequencer's own TrackInstance / SectionInterface ownership while it's a live edit target.

---

#### CachedOwningSequencePlayer { #cachedowningsequenceplayer }

```cpp
TWeakObjectPtr< UMovieSceneSequencePlayer > CachedOwningSequencePlayer
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:326

Runtime player cache used for Sequencer-aware DeltaTime scaling. Weak because players can disappear during Sequencer rebuild / PIE teardown.

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`EnsureInternalCamera`](#ensureinternalcamera)  | Spawn InternalCamera if it doesn't exist yet, then call ConstructCameraFromTypeAsset with the current bag values. Safe to call repeatedly; reuses an existing camera when the TypeAsset hasn't changed. |
| `void` | [`RebuildInternalCamera`](#rebuildinternalcamera)  | Destroy InternalCamera and spawn a fresh one. Called from PostEditChangeProperty when TypeAsset changes. |
| [`EComposableCameraTraceProjectionStatus`](../enumerations/Enumerations.md#ecomposablecameratraceprojectionstatus) | [`ProjectPoseToCineCamera`](#projectposetocinecamera)  | Project a pose into OutputCineCameraComponent. Position and rotation are the only fields written; physical optics stay on the CineCamera (designer or Sequencer property tracks drive them). |
| `void` | [`DestroyInternalCamera`](#destroyinternalcamera)  | Release the internal evaluator and all Sequencer patch/shot overlays. |
| `void` | [`ReleaseInternalEvaluatorOnly`](#releaseinternalevaluatoronly)  |  |
| `void` | [`ApplySequencerPatchOverlays`](#applysequencerpatchoverlays)  | Apply every active editor-preview patch overlay (sorted by the section's resolved LayerIndex) onto `InOutPose`. Called from TickComponent in editor world only, between InternalCamera->TickCamera and ProjectPoseToCineCamera. Lazy-spawns evaluator actors as needed and prunes stale entries (section GC'd) from the overlay map. |
| `float` | [`ResolveSequencerAwareDeltaTime`](#resolvesequencerawaredeltatime)  | Resolve a DeltaTime that follows the owning Level Sequence playback speed. Falls back to world DeltaTime when this component is not owned by a Sequencer-spawned actor or no player can be found. |
| `UMovieSceneSequencePlayer *` | [`ResolveOwningSequencePlayer`](#resolveowningsequenceplayer)  | Find the runtime sequence player whose spawn register owns this component's Actor. Editor preview resolves through EditorHooks instead. |
| `void` | [`EvaluateOnce`](#evaluateonce)  | Run one full evaluation pass (parameter block sync -> InternalEvaluator TickEvaluator -> patch overlays -> CineCamera projection). |

---

#### EnsureInternalCamera { #ensureinternalcamera }

```cpp
void EnsureInternalCamera()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:271

Spawn InternalCamera if it doesn't exist yet, then call ConstructCameraFromTypeAsset with the current bag values. Safe to call repeatedly; reuses an existing camera when the TypeAsset hasn't changed.

---

#### RebuildInternalCamera { #rebuildinternalcamera }

```cpp
void RebuildInternalCamera()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:275

Destroy InternalCamera and spawn a fresh one. Called from PostEditChangeProperty when TypeAsset changes.

---

#### ProjectPoseToCineCamera { #projectposetocinecamera }

```cpp
EComposableCameraTraceProjectionStatus ProjectPoseToCineCamera(const FComposableCameraPose & Pose)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:280

Project a pose into OutputCineCameraComponent. Position and rotation are the only fields written; physical optics stay on the CineCamera (designer or Sequencer property tracks drive them).

---

#### DestroyInternalCamera { #destroyinternalcamera }

```cpp
void DestroyInternalCamera()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:290

Release the internal evaluator and all Sequencer patch/shot overlays.

---

#### ReleaseInternalEvaluatorOnly { #releaseinternalevaluatoronly }

```cpp
void ReleaseInternalEvaluatorOnly()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:291

---

#### ApplySequencerPatchOverlays { #applysequencerpatchoverlays }

```cpp
void ApplySequencerPatchOverlays(FComposableCameraPose & InOutPose, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:298

Apply every active editor-preview patch overlay (sorted by the section's resolved LayerIndex) onto `InOutPose`. Called from TickComponent in editor world only, between InternalCamera->TickCamera and ProjectPoseToCineCamera. Lazy-spawns evaluator actors as needed and prunes stale entries (section GC'd) from the overlay map.

---

#### ResolveSequencerAwareDeltaTime { #resolvesequencerawaredeltatime }

```cpp
float ResolveSequencerAwareDeltaTime(float WorldDeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:303

Resolve a DeltaTime that follows the owning Level Sequence playback speed. Falls back to world DeltaTime when this component is not owned by a Sequencer-spawned actor or no player can be found.

---

#### ResolveOwningSequencePlayer { #resolveowningsequenceplayer }

```cpp
UMovieSceneSequencePlayer * ResolveOwningSequencePlayer()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:307

Find the runtime sequence player whose spawn register owns this component's Actor. Editor preview resolves through EditorHooks instead.

---

#### EvaluateOnce { #evaluateonce }

```cpp
void EvaluateOnce(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:336

Run one full evaluation pass (parameter block sync -> InternalEvaluator TickEvaluator -> patch overlays -> CineCamera projection).
