
# AComposableCameraCameraBase { #acomposablecameracamerabase }

```cpp
#include <ComposableCameraCameraBase.h>
```

> **Inherits:** `ACameraActor`
> **Subclassed by:** [`AComposableCameraGeneralThirdPersonCamera`](AComposableCameraGeneralThirdPersonCamera.md#acomposablecamerageneralthirdpersoncamera)

Base camera class.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGameplayTagContainer` | [`CameraTags`](#cameratags) | Tags describing this camera. Modifier assets evaluate `CameraTagQuery` against this container. |
| `FGameplayTag` | [`CameraTag`](#cameratag-1)  | Deprecated legacy single tag. Migrated into `CameraTags`. |
| `FString` | [`CameraTagsTraceName`](#cameratagstracename) | Cached `CameraTags.ToStringSimple()` populated once at Initialize and reused by per-tick Insights trace scopes. |
| `UComposableCameraTransitionBase *` | [`EnterTransition`](#entertransition-2)  | Enter transition. Usually used for returning back to this camera from a transient camera. |
| `bool` | [`bDefaultPreserveCameraPose`](#bdefaultpreservecamerapose-1)  | Whether to preserve last camera's pose when resuming this camera. |
| `TArray< UComposableCameraCameraNodeBase * >` | [`CameraNodes`](#cameranodes)  | Nodes for this camera. They're executed in the order they are placed in this array. Each node reads input pin values, applies its logic, and writes output pin values. Inter-node data flow is handled entirely through the pin-based RuntimeDataBlock system. |
| `TArray< TObjectPtr< UComposableCameraComputeNodeBase > >` | [`ComputeNodes`](#computenodes)  | One-shot compute nodes that run during BeginPlayCamera, after every node (both camera nodes and compute nodes) has had [Initialize()](#initialize) run. They are walked in array order and each has ExecuteBeginPlay() called exactly once. |
| `FOnPreTick` | [`OnPreTick`](#onpretick)  |  |
| `FOnPostTick` | [`OnPostTick`](#onposttick)  |  |
| `FOnActionPreTick` | [`OnActionPreTick`](#onactionpretick)  |  |
| `FOnActionPostTick` | [`OnActionPostTick`](#onactionposttick)  |  |
| `TArray< UComposableCameraActionBase * >` | [`PreNodeTickActions`](#prenodetickactions)  | Node-scoped actions fired around each node's TickNode. The PCM registers actions here when their ExecutionType is PreNodeTick / PostNodeTick (see [AComposableCameraPlayerCameraManager::AddCameraAction](AComposableCameraPlayerCameraManager.md#addcameraaction) / BindCameraActionsForNewCamera). Matching is by exact class (Node->GetClass() == Action->TargetNodeClass), same rule as the Modifier system. |
| `TArray< UComposableCameraActionBase * >` | [`PostNodeTickActions`](#postnodetickactions)  |  |
| `FComposableCameraPose` | [`CameraPose`](#camerapose)  |  |
| `FComposableCameraPose` | [`LastFrameCameraPose`](#lastframecamerapose)  |  |
| `bool` | [`bIsTransient`](#bistransient)  |  |
| `float` | [`LifeTime`](#lifetime)  |  |
| `float` | [`RemainingLifeTime`](#remaininglifetime)  |  |
| `uint64` | [`LastTickedFrameCounter`](#lasttickedframecounter)  | Per-frame tick memoization. |
| `bool` | [`bLastTickFramingFailed`](#blasttickframingfailed)  | Set by `[UComposableCameraCompositionFramingNode::OnTickNode](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode)` each tick — true when the primary `SolveShot` returned `bValid=false` (anchor unresolvable, all weights zero, target index out of range, etc.). |
| `TArray< FComposableCameraExecEntry >` | [`FullExecChain`](#fullexecchain-1)  | Full execution chain for the per-frame camera tick, including both camera-node steps and internal-variable Set operations. Copied from [UComposableCameraTypeAsset::FullExecChain](../data-assets/UComposableCameraTypeAsset.md#fullexecchain) during OnTypeAssetCameraConstructed. |
| `TArray< FComposableCameraExecEntry >` | [`ComputeFullExecChain`](#computefullexecchain-1)  | Full execution chain for the BeginPlay compute pass, including both compute-node steps and internal-variable Set operations. Copied from [UComposableCameraTypeAsset::ComputeFullExecChain](../data-assets/UComposableCameraTypeAsset.md#computefullexecchain) during OnTypeAssetCameraConstructed. |
| `int32` | [`TypeAssetNodeTemplateCount`](#typeassetnodetemplatecount)  | The number of entries in TypeAsset::NodeTemplates at construction time. Used as the base offset for compute-node pin keys in the RuntimeDataBlock (compute node i has pin key NodeIndex = TypeAssetNodeTemplateCount + i). |
| `TUniquePtr< FComposableCameraRuntimeDataBlock >` | [`OwnedRuntimeDataBlock`](#ownedruntimedatablock)  | Owned RuntimeDataBlock for type-asset-based cameras. Allocated during activation from a [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset). Nodes hold raw pointers into this block — they never outlive the camera. |
| `TObjectPtr< UComposableCameraModifierRuntimeState >` | [`ModifierRuntimeState`](#modifierruntimestate) | Per-camera baselines and value transitions for opt-in in-place Modifiers. |
| `TObjectPtr< UComposableCameraTypeAsset >` | [`SourceTypeAsset`](#sourcetypeasset)  | The type asset that was used to construct this camera. Stored so that ReactivateCurrentCamera (triggered by modifier changes) can fully reconstruct the camera from the same source asset instead of producing an empty shell. |
| `FComposableCameraParameterBlock` | [`SourceParameterBlock`](#sourceparameterblock)  | The parameter block that was applied when this camera was activated from a type asset. Stored alongside SourceTypeAsset so reactivation preserves the original caller-provided parameter values. |

---

#### CameraTags { #cameratags }

```cpp
FGameplayTagContainer CameraTags
```

Tags describing this camera. Modifier assets evaluate `CameraTagQuery` against this container.

---

#### CameraTag { #cameratag-1 }

```cpp
FGameplayTag CameraTag {}
```

Deprecated legacy single tag. Migrated into `CameraTags`.

---

#### CameraTagsTraceName { #cameratagstracename }

```cpp
FString CameraTagsTraceName
```

Cached `CameraTags.ToStringSimple()` populated once at Initialize and reused by per-tick `TRACE_CPUPROFILER_EVENT_SCOPE_STR` so the dynamic Insights scope name does not allocate a string per tick.

---

#### EnterTransition { #entertransition-2 }

```cpp
UComposableCameraTransitionBase * EnterTransition
```

Enter transition. Usually used for returning back to this camera from a transient camera.

---

#### bDefaultPreserveCameraPose { #bdefaultpreservecamerapose-1 }

```cpp
bool bDefaultPreserveCameraPose { true }
```

Whether to preserve last camera's pose when resuming this camera.

---

#### CameraNodes { #cameranodes }

```cpp
TArray< UComposableCameraCameraNodeBase * > CameraNodes
```

Nodes for this camera. They're executed in the order they are placed in this array. Each node reads input pin values, applies its logic, and writes output pin values. Inter-node data flow is handled entirely through the pin-based RuntimeDataBlock system.

@NOTE: This property is exposed as EditAnywhere, only for debug purposes at runtime. You should NEVER modify this for instances.

---

#### ComputeNodes { #computenodes }

```cpp
TArray< TObjectPtr< UComposableCameraComputeNodeBase > > ComputeNodes
```

One-shot compute nodes that run during BeginPlayCamera, after every node (both camera nodes and compute nodes) has had [Initialize()](#initialize) run. They are walked in array order and each has ExecuteBeginPlay() called exactly once.

Compute nodes are NOT per-frame-ticked. They exist to perform C++ math / data shaping at activation time and publish the result via internal variables or output pins. Downstream camera nodes then read those values in their own Initialize or TickNode bodies.

Populated during type-asset activation: AComposableCameraPlayerCameraManager::OnTypeAssetCameraConstructed duplicates every non-null entry of [UComposableCameraTypeAsset::ComputeNodeTemplates](../data-assets/UComposableCameraTypeAsset.md#computenodetemplates) into this array, then reorders by the type asset's ComputeExecutionOrder (built from the editor's BeginPlay compute chain rooted at UComposableCameraBeginPlayStartGraphNode — see EditorDesignDoc §8 "Dual exec chains: camera chain vs BeginPlay compute chain").

@NOTE: Like CameraNodes, this is EditAnywhere only for debug inspection. Do not mutate at runtime.

---

#### OnPreTick { #onpretick }

```cpp
FOnPreTick OnPreTick
```

---

#### OnPostTick { #onposttick }

```cpp
FOnPostTick OnPostTick
```

---

#### OnActionPreTick { #onactionpretick }

```cpp
FOnActionPreTick OnActionPreTick
```

---

#### OnActionPostTick { #onactionposttick }

```cpp
FOnActionPostTick OnActionPostTick
```

---

#### PreNodeTickActions { #prenodetickactions }

```cpp
TArray< UComposableCameraActionBase * > PreNodeTickActions
```

Node-scoped actions fired around each node's TickNode. The PCM registers actions here when their ExecutionType is PreNodeTick / PostNodeTick (see [AComposableCameraPlayerCameraManager::AddCameraAction](AComposableCameraPlayerCameraManager.md#addcameraaction) / BindCameraActionsForNewCamera). Matching is by exact class (Node->GetClass() == Action->TargetNodeClass), same rule as the Modifier system.

These are NOT UPROPERTY — ownership lives on the PCM's CameraActions UPROPERTY TSet, which is the GC root. This camera-local view is just a hot-path iteration cache; the PCM clears it via UnregisterNodeAction when an action expires, and EndPlay clears it defensively.

---

#### PostNodeTickActions { #postnodetickactions }

```cpp
TArray< UComposableCameraActionBase * > PostNodeTickActions
```

---

#### CameraPose { #camerapose }

```cpp
FComposableCameraPose CameraPose
```

---

#### LastFrameCameraPose { #lastframecamerapose }

```cpp
FComposableCameraPose LastFrameCameraPose
```

---

#### bIsTransient { #bistransient }

```cpp
bool bIsTransient { false }
```

---

#### LifeTime { #lifetime }

```cpp
float LifeTime { 0.f }
```

---

#### RemainingLifeTime { #remaininglifetime }

```cpp
float RemainingLifeTime { 0.f }
```

---

#### LastTickedFrameCounter { #lasttickedframecounter }

```cpp
uint64 LastTickedFrameCounter { 0 }
```

Per-frame tick memoization.

When the evaluation DAG (produced by snapshot-based RefLeaves) reaches the same camera via multiple paths in a single frame — e.g. the pop transition's target subtree AND the RefLeaf→B → push-source RefLeaf both bottom out at the same original A leaf — a second TickCamera would double-advance the camera's per-node state (damping, interpolator `bStartFrame`, spline progress, noise seeds, etc.). TickCamera compares GFrameCounter against this value: if it matches, the cached CameraPose is returned verbatim and the node chain is NOT walked again.

0 is a valid sentinel: GFrameCounter starts above 0 in any real engine session, so a freshly-constructed camera (counter = 0) will always take the full-tick path on its first evaluation. Not a UPROPERTY — purely transient evaluation-time scratch.

---

#### bLastTickFramingFailed { #blasttickframingfailed }

```cpp
bool bLastTickFramingFailed { false }
```

Set by `[UComposableCameraCompositionFramingNode::OnTickNode](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode)` each tick — true when the primary `SolveShot` returned `bValid=false` (anchor unresolvable, all weights zero, target index out of range, etc.).

Consumed by `UComposableCameraLevelSequenceComponent::ProjectPoseToCineCamera` to skip the CineCamera transform write on solver failure, so the CineCamera holds its last-valid transform instead of having a default-identity (or upstream-default) pose burned in. Critical for the early Sequencer evaluation path: if evaluation runs before the Shot TrackInstance has pushed its first override, the solver runs against the framing node's default empty Shot, fails, and would otherwise project an origin pose onto the CineCam just before the PCM ViewTarget switch reads it.

Cameras without a CompositionFramingNode keep this at the default `false` and project normally — the flag is only ever written by the framing node, so non-framing pipelines aren't affected.

Transient — not a UPROPERTY. Reset by spawn (default ctor → false) and by every framing node tick.

---

#### FullExecChain { #fullexecchain-1 }

```cpp
TArray< FComposableCameraExecEntry > FullExecChain
```

Full execution chain for the per-frame camera tick, including both camera-node steps and internal-variable Set operations. Copied from [UComposableCameraTypeAsset::FullExecChain](../data-assets/UComposableCameraTypeAsset.md#fullexecchain) during OnTypeAssetCameraConstructed.

CameraNodeIndex in each entry references the author-order index in CameraNodes (which is parallel to TypeAsset::NodeTemplates).

---

#### ComputeFullExecChain { #computefullexecchain-1 }

```cpp
TArray< FComposableCameraExecEntry > ComputeFullExecChain
```

Full execution chain for the BeginPlay compute pass, including both compute-node steps and internal-variable Set operations. Copied from [UComposableCameraTypeAsset::ComputeFullExecChain](../data-assets/UComposableCameraTypeAsset.md#computefullexecchain) during OnTypeAssetCameraConstructed.

CameraNodeIndex in each entry references the author-order index in ComputeNodes (which is parallel to TypeAsset::ComputeNodeTemplates when ComputeFullExecChain is non-empty — in that case OnTypeAssetCameraConstructed skips the legacy reorder to preserve index correspondence).

---

#### TypeAssetNodeTemplateCount { #typeassetnodetemplatecount }

```cpp
int32 TypeAssetNodeTemplateCount = 0
```

The number of entries in TypeAsset::NodeTemplates at construction time. Used as the base offset for compute-node pin keys in the RuntimeDataBlock (compute node i has pin key NodeIndex = TypeAssetNodeTemplateCount + i).

Stored explicitly because CameraNodes.Num() can differ from NodeTemplates.Num() if OnTypeAssetCameraConstructed skips null templates during duplication.

---

#### OwnedRuntimeDataBlock { #ownedruntimedatablock }

```cpp
TUniquePtr< FComposableCameraRuntimeDataBlock > OwnedRuntimeDataBlock
```

Owned RuntimeDataBlock for type-asset-based cameras. Allocated during activation from a [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset). Nodes hold raw pointers into this block — they never outlive the camera.

---

#### ModifierRuntimeState { #modifierruntimestate }

```cpp
TObjectPtr< UComposableCameraModifierRuntimeState > ModifierRuntimeState
```

Per-camera baselines and value transitions for opt-in in-place Modifiers.

---

#### SourceTypeAsset { #sourcetypeasset }

```cpp
TObjectPtr< UComposableCameraTypeAsset > SourceTypeAsset
```

The type asset that was used to construct this camera. Stored so that ReactivateCurrentCamera (triggered by modifier changes) can fully reconstruct the camera from the same source asset instead of producing an empty shell.

STRONG ref by design (not weak). Reactivation routes through `OnTypeAssetCameraConstructed`, which dereferences this to walk the type asset's NodeTemplates / ExposedParameters / FullExecChain. If the asset was originally loaded transiently — soft path resolved mid-frame, DataTable row asset, BP local that already went out of scope — the only remaining reference at activation time may be this one. A weak ref would let GC reclaim the asset between activation and a later modifier-triggered Reactivate, the `.Get()` would return null, and the new camera would be built as an empty shell with no nodes / no data block (silent regression, no crash). The strong ref's only cost is keeping the type asset alive for the camera's lifetime — acceptable because (a) type assets are small metadata, (b) the camera owns this anyway in spirit (it can't function without it), and (c) the field is `Transient` so save / load is unaffected.

---

#### SourceParameterBlock { #sourceparameterblock }

```cpp
FComposableCameraParameterBlock SourceParameterBlock
```

The parameter block that was applied when this camera was activated from a type asset. Stored alongside SourceTypeAsset so reactivation preserves the original caller-provided parameter values.

Empty for type-asset cameras activated without any parameter overrides.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`AComposableCameraCameraBase`](#acomposablecameracamerabase-1)  |  |
| `void` | [`RefreshCameraTags`](#refreshcameratags) | Migrates the legacy single tag, updates its compatibility value, and rebuilds the trace label. |
| `void` | [`BeginPlay`](#beginplay) `virtual` |  |
| `void` | [`EndPlay`](#endplay) `virtual` |  |
| `void` | [`Initialize`](#initialize)  |  |
| `void` | [`InitializeNodes`](#initializenodes)  | Per-node initialization loop. Walks CameraNodes and ComputeNodes, calls Node->Initialize on each, and wires OnPreTick/OnPostTick delegates for CameraNodes only. Compute nodes are initialized but NOT wired to the per-frame tick multicasts — they only run once, from BeginPlayCamera. |
| `void` | [`ApplyModifiers`](#applymodifiers) | Legacy one-entry-per-node compatibility path for applying effective PCM modifiers during construction/reactivation. |
| `void` | [`ApplyEffectiveModifiers`](#applyeffectivemodifiers) | Production per-property effective selection path for applying PCM modifiers during construction/reactivation. |
| `void` | [`ReconcileInPlaceEffectiveModifiersFromAssets`](#reconcileinplaceeffectivemodifiersfromassets) | Production path for reconciling opt-in in-place Modifier assets without camera reactivation. |
| `void` | [`ReconcileInPlaceModifiersFromAssets`](#reconcileinplacemodifiersfromassets) | Legacy one-entry-per-node compatibility path that resolves value transitions from assets. |
| `void` | [`ReconcileInPlaceModifiers`](#reconcileinplacemodifiers) | Compatibility/test path forcing one transition for every changed property. |
| `void` | [`BeginPlayCamera`](#beginplaycamera)  | Runs the BeginPlay compute chain: walks ComputeNodes in order and calls ExecuteBeginPlay on each. Called exactly once per activation from AActor::BeginPlay, after per-node Initialize has run for every node. |
| `FComposableCameraPose` | [`TickCamera`](#tickcamera)  |  |
| `void` | [`InvalidateTickCache`](#invalidatetickcache) `inline` | Force the next `TickCamera` (or `TickWithInputPose`) on this camera to walk the node chain even if it has already ticked this frame. |
| `FComposableCameraPose` | [`TickWithInputPose`](#tickwithinputpose)  | Per-frame entry point for evaluators driven by an upstream pose, used by the Camera Patch system. Sets `CameraPose = InputPose` so the first node in the chain reads the upstream pose as its starting state, then delegates to `TickCamera`. Returns the post-chain pose (TickCamera's normal return). |
| `void` | [`RegisterNodeAction`](#registernodeaction)  |  |
| `void` | [`UnregisterNodeAction`](#unregisternodeaction)  |  |
| `UComposableCameraCameraNodeBase *` | [`GetNodeByClass`](#getnodebyclass)  |  |
| `AComposableCameraPlayerCameraManager *` | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager) `inline` |  |
| `FComposableCameraPose` | [`GetCameraPose`](#getcamerapose) `const` `inline` |  |
| `FComposableCameraPose` | [`GetLastFrameCameraPose`](#getlastframecamerapose) `const` `inline` |  |
| `bool` | [`IsTransient`](#istransient) `const` `inline` |  |
| `void` | [`DrawCameraDebug`](#drawcameradebug) `const` | Draw world-space debug primitives for this camera through either the live world sink or an explicit debug draw sink. |
| `void` | [`DrawCameraDebug2D`](#drawcameradebug2d) `const` | 2D counterpart to DrawCameraDebug. Walks `CameraNodes` and invokes each node's `DrawNodeDebug2D` override. Called by the viewport debug service's "Game"-channel hook (HUD pass) — fires during PIE possessed play, not during F8 eject. Each node gates its own output on its per-node CVar, same pattern as the 3D path. |
| `float` | [`GetLifeTime`](#getlifetime) `const` `inline` |  |
| `float` | [`GetRemainingLifeTime`](#getremaininglifetime) `const` `inline` |  |
| `bool` | [`IsFinished`](#isfinished) `const` `inline` |  |
| `FComposableCameraDebugSnapshot` | [`SnapshotDebugState`](#snapshotdebugstate) `const` | Editor-only runtime graph inspector snapshot. |
| `void` | [`ClearNodeDebugFlags`](#clearnodedebugflags) | Editor-only per-frame node debug flag reset. |

---

#### AComposableCameraCameraBase { #acomposablecameracamerabase-1 }

```cpp
AComposableCameraCameraBase(const FObjectInitializer & ObjectInitializer)
```

---

#### BeginPlay { #beginplay }

`virtual`

```cpp
virtual void BeginPlay()
```

---

#### EndPlay { #endplay }

`virtual`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason)
```

---

#### RefreshCameraTags { #refreshcameratags }

```cpp
void RefreshCameraTags()
```

Migrates the legacy single tag, updates its compatibility value, and rebuilds the allocation-free Insights trace label.

---

#### Initialize { #initialize }

```cpp
void Initialize(AComposableCameraPlayerCameraManager * Manager)
```

---

#### InitializeNodes { #initializenodes }

```cpp
void InitializeNodes()
```

Per-node initialization loop. Walks CameraNodes and ComputeNodes, calls Node->Initialize on each, and wires OnPreTick/OnPostTick delegates for CameraNodes only. Compute nodes are initialized but NOT wired to the per-frame tick multicasts — they only run once, from BeginPlayCamera.

Called twice during type-asset activation: first from [Initialize()](#initialize) (where CameraNodes is still empty — a no-op), then again from OnTypeAssetCameraConstructed once templates have been duplicated and the RuntimeDataBlock wired, so every node's [Initialize()](#initialize) runs exactly once.

---

#### ApplyModifiers { #applymodifiers }

```cpp
void ApplyModifiers(
    const T_NodeModifier & Modifiers,
    bool bApplyNodeTemplateModifiers = true,
    bool bApplyLegacyBlueprintModifiers = true)
```

Legacy one-entry-per-node compatibility path for applying effective PCM modifiers. Type-asset construction invokes the node-template path before node initialization; legacy Blueprint modifiers remain applied after initialization through the default call path.

---

#### ApplyEffectiveModifiers { #applyeffectivemodifiers }

```cpp
void ApplyEffectiveModifiers(
    const T_EffectiveModifier & Modifiers,
    bool bApplyNodeTemplateModifiers = true,
    bool bApplyLegacyBlueprintModifiers = true)
```

Production per-property effective selection path for applying PCM modifiers.

---

#### ReconcileInPlaceEffectiveModifiersFromAssets { #reconcileinplaceeffectivemodifiersfromassets }

```cpp
void ReconcileInPlaceEffectiveModifiersFromAssets(
    const T_EffectiveModifier & Modifiers)
```

Reconcile opt-in in-place Modifier assets without camera reactivation. Production path resolves Enter / Replace / Exit timing per property from the old and new effective Modifier assets.

---

#### ReconcileInPlaceModifiersFromAssets { #reconcileinplacemodifiersfromassets }

```cpp
void ReconcileInPlaceModifiersFromAssets(
    const T_NodeModifier & Modifiers)
```

Legacy one-entry-per-node compatibility path that resolves value transitions from assets.

---

#### ReconcileInPlaceModifiers { #reconcileinplacemodifiers }

```cpp
void ReconcileInPlaceModifiers(
    const T_NodeModifier & Modifiers,
    UComposableCameraModifierTransitionBase * TransitionOverride)
```

Compatibility/test path forcing one transition for every changed property.

---

#### BeginPlayCamera { #beginplaycamera }

```cpp
void BeginPlayCamera()
```

Runs the BeginPlay compute chain: walks ComputeNodes in order and calls ExecuteBeginPlay on each. Called exactly once per activation from AActor::BeginPlay, after per-node Initialize has run for every node.

Compute nodes that need the outgoing camera pose read it from OwningPlayerCameraManager->GetCurrentCameraPose() — which is why this function no longer takes a pose parameter.

---

#### TickCamera { #tickcamera }

```cpp
FComposableCameraPose TickCamera(float DeltaTime)
```

---

#### InvalidateTickCache { #invalidatetickcache }

`inline`

```cpp
inline void InvalidateTickCache()
```

Force the next `TickCamera` (or `TickWithInputPose`) on this camera to walk the node chain even if it has already ticked this frame.

The default per-frame memoization (see `LastTickedFrameCounter`) is a correctness requirement for cameras inside the snapshot DAG (a single underlying leaf reachable via multiple RefLeaf paths must tick exactly once). Callers that own a camera OUTSIDE the DAG — most notably `[UComposableCameraLevelSequenceComponent](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent)`'s `InternalCamera` and the Patch-overlay evaluators — can use this hook to rerun the chain after pushing fresh inputs in the same frame (e.g. a Sequencer Shot / Patch override applied after an earlier same-frame tick has already cached a stale pose). Inside the DAG, calling this would re-introduce the double-advance bug the cache exists to prevent — DAG callers must not use it.

---

#### TickWithInputPose { #tickwithinputpose }

```cpp
FComposableCameraPose TickWithInputPose(float DeltaTime, const FComposableCameraPose & InputPose)
```

Per-frame entry point for evaluators driven by an upstream pose, used by the Camera Patch system. Sets `CameraPose = InputPose` so the first node in the chain reads the upstream pose as its starting state, then delegates to `TickCamera`. Returns the post-chain pose (TickCamera's normal return).

Side effects on the per-frame state are deliberate and identical to a normal tick afterward: `LastFrameCameraPose` will reflect this frame's upstream input on next tick (per PatchSystemProposal §16.7 — damping / spring nodes inside a Patch see "how much did upstream change between frames", which is the right input for smoothing the upstream's motion).

Memoization caveat (carried from TickCamera): if this is called twice in the same `GFrameCounter` on the same evaluator, the second call returns the cached `CameraPose` from the first call — node chain does NOT re-tick. Patches do not currently exercise this case (each evaluator is referenced by exactly one PatchInstance in exactly one Director's ActivePatches list).

---

#### RegisterNodeAction { #registernodeaction }

```cpp
void RegisterNodeAction(UComposableCameraActionBase * Action)
```

---

#### UnregisterNodeAction { #unregisternodeaction }

```cpp
void UnregisterNodeAction(UComposableCameraActionBase * Action)
```

---

#### GetNodeByClass { #getnodebyclass }

```cpp
UComposableCameraCameraNodeBase * GetNodeByClass(TSubclassOf< UComposableCameraCameraNodeBase > NodeClass)
```

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager }

`inline`

```cpp
inline AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager()
```

---

#### GetCameraPose { #getcamerapose }

`const` `inline`

```cpp
inline FComposableCameraPose GetCameraPose() const
```

---

#### GetLastFrameCameraPose { #getlastframecamerapose }

`const` `inline`

```cpp
inline FComposableCameraPose GetLastFrameCameraPose() const
```

---

#### IsTransient { #istransient }

`const` `inline`

```cpp
inline bool IsTransient() const
```

---

#### DrawCameraDebug { #drawcameradebug }

`const`

```cpp
void DrawCameraDebug(class UWorld * World, bool bDrawFrustum) const
void DrawCameraDebug(FComposableCameraDebugDrawSink & Draw, bool bDrawFrustum) const
```

Draw world-space debug primitives for this camera through either the live world sink or an explicit debug draw sink.

Invoked from the viewport debug ticker when `CCS.Debug.Viewport` is enabled. Two independently gated pieces:

* Frustum pyramid at the camera's current pose — drawn only when `bDrawFrustum` is true. The ticker passes true only while the player is NOT viewing through the camera (F8 eject / SIE / `CCS.Debug.Viewport.AlwaysShow`), because otherwise the pyramid just occludes the near plane.

* A walk over `CameraNodes` calling each node's `DrawNodeDebug`. Always invoked — each node's override checks its own per-node CVar (`CCS.Debug.Viewport.<NodeName>`) and early-outs when zero. Per-node gizmos are therefore visible in BOTH possessed play and ejected state, because they rarely occlude the viewpoint.

Reads `CameraPose` (the leaf-local evaluated pose), not the PCM's blended pose — for the running camera in a steady state these are the same; during a transition, this shows the pose this camera is contributing, not the blended result.

Compiled out in shipping builds.

---

#### DrawCameraDebug2D { #drawcameradebug2d }

`const`

```cpp
void DrawCameraDebug2D(class UCanvas * Canvas, class APlayerController * PC) const
```

2D counterpart to DrawCameraDebug. Walks `CameraNodes` and invokes each node's `DrawNodeDebug2D` override. Called by the viewport debug service's "Game"-channel hook (HUD pass) — fires during PIE possessed play, not during F8 eject. Each node gates its own output on its per-node CVar, same pattern as the 3D path.

---

#### GetLifeTime { #getlifetime }

`const` `inline`

```cpp
inline float GetLifeTime() const
```

---

#### GetRemainingLifeTime { #getremaininglifetime }

`const` `inline`

```cpp
inline float GetRemainingLifeTime() const
```

---

#### IsFinished { #isfinished }

`const` `inline`

```cpp
inline bool IsFinished() const
```

---

#### SnapshotDebugState { #snapshotdebugstate }

`const`

```cpp
FComposableCameraDebugSnapshot SnapshotDebugState() const
```

Captures the current runtime camera state for editor graph overlays and the Runtime Debug panel. Compiled only with editor support.

---

#### ClearNodeDebugFlags { #clearnodedebugflags }

```cpp
void ClearNodeDebugFlags()
```

Clears per-node debug flags at the start of a camera tick. Compiled only with editor support.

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

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< AComposableCameraPlayerCameraManager >` | [`CameraManager`](#cameramanager)  |  |

---

#### CameraManager { #cameramanager }

```cpp
TObjectPtr< AComposableCameraPlayerCameraManager > CameraManager
```
