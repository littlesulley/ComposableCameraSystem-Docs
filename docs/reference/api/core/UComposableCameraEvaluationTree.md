
# UComposableCameraEvaluationTree { #ucomposablecameraevaluationtree }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
class UComposableCameraEvaluationTree
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:245

> **Inherits:** `UObject`

Evaluation tree for composable cameras. Manages the blending tree of active cameras and transitions.

The tree is structured as follows:

* Leaf nodes wrap a single active camera.
* Inner nodes wrap a transition that blends between a source (left child) and target (right child) subtree.

When a new camera is activated:

* With a transition: the current tree becomes the left (source) subtree, the new camera becomes a new right (target) leaf, and an inner node wrapping the transition becomes the new root.
* Without a transition (camera cut): the tree is replaced with a single leaf node for the new camera.

When a transition finishes, the tree is collapsed: the inner node is replaced by its right (target) subtree.

You should be very careful about *transient* cameras, because they may break the camera chain you'd expect.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraEvaluationTree`](#ucomposablecameraevaluationtree-1)  |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-5) `nodiscard` | Evaluate the full tree for this frame and return the final blended camera pose. |
| `void` | [`EvaluateInto`](#evaluateinto-2)  |  |
| `void` | [`OnActivateNewCamera`](#onactivatenewcamera)  | Called when a new camera is activated, optionally with a transition from the current state. |
| `void` | [`OnActivateNewCamera`](#onactivatenewcamera-1)  |  |
| `void` | [`OnActivateNewCameraWithReferenceSource`](#onactivatenewcamerawithreferencesource)  | Activate a new camera with a snapshot of another context's tree as the transition source. Used for inter-context PUSH transitions. |
| `void` | [`OnActivateNewCameraWithReferenceSource`](#onactivatenewcamerawithreferencesource-1)  |  |
| `void` | [`OnResumeCurrentTreeWithReferenceSource`](#onresumecurrenttreewithreferencesource)  | Wrap the current tree's `RootNode` (the resuming camera, intact with all its accumulated per-node state) as the TARGET of a new pop transition, with a reference leaf capturing `SourceDirector`'s tree root as a snapshot on the SOURCE side. Used by context-stack pops so the resumed camera is the ORIGINAL instance that was running before the push. Not a fresh instance spawned at pop time with zeroed damping / interpolator / spline-progress / etc. state. |
| `void` | [`OnResumeCurrentTreeWithReferenceSource`](#onresumecurrenttreewithreferencesource-1)  |  |
| `bool` | [`HasActiveCamera`](#hasactivecamera) `const` | Returns true if the tree has at least one active camera. |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetRunningCamera`](#getrunningcamera-2) `const` `inline` | Get the current running camera (set when a camera is activated, updated on tree rebuild). |
| const TSharedPtr< [`FComposableCameraEvaluationTreeNode`](../structs/FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > & | [`GetRootNode`](#getrootnode) `const` `inline` | Read-only access to the current root node. Used by director-to-director inter-context APIs to capture a `TSharedPtr` snapshot of this tree's current shape when creating a reference leaf in another tree. The returned pointer is shared (not copied), so the snapshot keeps the captured subtree alive even if THIS tree later swaps its root. Returns null if no camera has been activated yet. |
| `bool` | [`HasCapturedSnapshots`](#hascapturedsnapshots) `const` `inline` | An active snapshot can still use patches after its original root collapses. |
| `void` | [`DestroyAll`](#destroyall-1)  | Release this tree. Cameras retire when their final leaf owner is released. |
| `void` | [`PruneFinishedTransitions`](#prunefinishedtransitions)  | Release completed source paths, including captured snapshots, without evaluating cameras or advancing time. |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot-3) `const` | Build a flat DFS pre-order snapshot of the tree for every debug consumer (2D panel, `showdebug camera`, dump commands. All render from the snapshot through [`ComposableCameraDebug::AppendTreeNodeLine`](../helpers/ComposableCameraDebug.md#appendtreenodeline)). Appends to OutNodes (caller is responsible for Reset if starting fresh). Computes bIsDominantLeaf as part of the walk (root->Right* ->leaf). |
| `void` | [`DrawTransitionsDebug`](#drawtransitionsdebug) `const` | Walk every Inner (transition) node reachable from the tree's root and invoke [`UComposableCameraTransitionBase::DrawTransitionDebug`](../transitions/UComposableCameraTransitionBase.md#drawtransitiondebug-1) on each. Each transition self-gates on its own `CCS.Debug.Viewport.Transitions.<Name>` CVar. If none are enabled, this call is effectively free. |
| `void` | [`DrawTransitionsDebug`](#drawtransitionsdebug-1) `const` |  |

---

#### UComposableCameraEvaluationTree { #ucomposablecameraevaluationtree-1 }

```cpp
UComposableCameraEvaluationTree(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:251

---

#### Evaluate { #evaluate-5 }

`nodiscard`

```cpp
[[nodiscard]] FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:254

Evaluate the full tree for this frame and return the final blended camera pose.

---

#### EvaluateInto { #evaluateinto-2 }

```cpp
void EvaluateInto(float DeltaTime, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:255

---

#### OnActivateNewCamera { #onactivatenewcamera }

```cpp
void OnActivateNewCamera(UComposableCameraInstance * NewCamera, UComposableCameraTransitionBase * Transition, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:274

Called when a new camera is activated, optionally with a transition from the current state.

When the root is an inter-context transition (left child is a reference leaf), the activation nests under the right (target) subtree instead of wrapping the entire tree. This preserves the inter-context blend at the root while allowing intra-context camera switches to happen underneath:

Before: After (nested): [InterCtx Transition] [InterCtx Transition] / \ / \ [RefLeaf] [CamB1] [RefLeaf] [IntraCtx Transition] / \ [CamB1] [CamB2]

When the inter-context transition finishes (the reference leaf side collapses), only the right subtree survives. Which is the intra-context blend, exactly as expected.

---

#### OnActivateNewCamera { #onactivatenewcamera-1 }

```cpp
void OnActivateNewCamera(UComposableCameraInstance * NewCamera, TSharedPtr< FComposableCameraTransitionEvaluator > TransitionEvaluator, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:275

---

#### OnActivateNewCameraWithReferenceSource { #onactivatenewcamerawithreferencesource }

```cpp
void OnActivateNewCameraWithReferenceSource(UComposableCameraInstance * NewCamera, UComposableCameraTransitionBase * Transition, UComposableCameraDirector * SourceDirector, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:298

Activate a new camera with a snapshot of another context's tree as the transition source. Used for inter-context PUSH transitions.

The reference leaf built here captures `SourceDirector->GetEvaluationTree()->GetRootNode()` by `TSharedPtr` at call time. Subsequent mutations to the source director's root (e.g. the source later being popped and wrapped by its own pop Inner) do NOT follow into this RefLeaf. It keeps evaluating the captured subtree verbatim. That is what prevents cycles during pop-while-push-still- active (see DesignDoc Section "Inter-Context Transitions").

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `NewCamera` | [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | The new camera to activate in this context. |
| `Transition` | [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | The transition to blend from the captured subtree's output to NewCamera. |
| `SourceDirector` | [`UComposableCameraDirector`](UComposableCameraDirector.md#ucomposablecameradirector) * | The source director whose tree is being snapshotted RIGHT NOW. |
| `bFreezeSourceCamera` | `bool` | When true, the snapshot holds its last pose instead of re-evaluating each frame. Purely a semantic option for authors who want freeze-on-push behaviour; NOT required for correctness. |

---

#### OnActivateNewCameraWithReferenceSource { #onactivatenewcamerawithreferencesource-1 }

```cpp
void OnActivateNewCameraWithReferenceSource(UComposableCameraInstance * NewCamera, TSharedPtr< FComposableCameraTransitionEvaluator > TransitionEvaluator, UComposableCameraDirector * SourceDirector, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:303

---

#### OnResumeCurrentTreeWithReferenceSource { #onresumecurrenttreewithreferencesource }

```cpp
void OnResumeCurrentTreeWithReferenceSource(UComposableCameraTransitionBase * Transition, UComposableCameraDirector * SourceDirector, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:334

Wrap the current tree's `RootNode` (the resuming camera, intact with all its accumulated per-node state) as the TARGET of a new pop transition, with a reference leaf capturing `SourceDirector`'s tree root as a snapshot on the SOURCE side. Used by context-stack pops so the resumed camera is the ORIGINAL instance that was running before the push. Not a fresh instance spawned at pop time with zeroed damping / interpolator / spline-progress / etc. state.

The snapshot-based RefLeaf (see comments on the RefLeaf wrapper and [`OnActivateNewCameraWithReferenceSource`](#onactivatenewcamerawithreferencesource)) is the reason this is safe even when the source director's tree still holds a push-side RefLeaf pointing back to us: snapshots don't follow root mutations, so the resulting reachable graph is a DAG, not a cycle.

Preserves the invariant "every camera is an instance; same-type
cameras don't share lifecycle": the pre-push camera keeps ticking through the push period (via the pushed context's reference leaf snapshot) and at pop it is re-wrapped. Never destroyed, never replaced by a sibling instance.

Precondition: `RootNode` is non-null (there IS a camera to resume). Callers that don't have a pre-existing camera should use [`OnActivateNewCameraWithReferenceSource`](#onactivatenewcamerawithreferencesource) instead.

---

#### OnResumeCurrentTreeWithReferenceSource { #onresumecurrenttreewithreferencesource-1 }

```cpp
void OnResumeCurrentTreeWithReferenceSource(TSharedPtr< FComposableCameraTransitionEvaluator > TransitionEvaluator, UComposableCameraDirector * SourceDirector, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:338

---

#### HasActiveCamera { #hasactivecamera }

`const`

```cpp
bool HasActiveCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:344

Returns true if the tree has at least one active camera.

---

#### GetRunningCamera { #getrunningcamera-2 }

`const` `inline`

```cpp
inline UComposableCameraInstance * GetRunningCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:347

Get the current running camera (set when a camera is activated, updated on tree rebuild).

---

#### GetRootNode { #getrootnode }

`const` `inline`

```cpp
inline const TSharedPtr< FComposableCameraEvaluationTreeNode > & GetRootNode() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:355

Read-only access to the current root node. Used by director-to-director inter-context APIs to capture a `TSharedPtr` snapshot of this tree's current shape when creating a reference leaf in another tree. The returned pointer is shared (not copied), so the snapshot keeps the captured subtree alive even if THIS tree later swaps its root. Returns null if no camera has been activated yet.

---

#### HasCapturedSnapshots { #hascapturedsnapshots }

`const` `inline`

```cpp
inline bool HasCapturedSnapshots() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:358

An active snapshot can still use patches after its original root collapses.

---

#### DestroyAll { #destroyall-1 }

```cpp
void DestroyAll()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:361

Release this tree. Cameras retire when their final leaf owner is released.

---

#### PruneFinishedTransitions { #prunefinishedtransitions }

```cpp
void PruneFinishedTransitions()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:364

Release completed source paths, including captured snapshots, without evaluating cameras or advancing time.

---

#### BuildDebugSnapshot { #builddebugsnapshot-3 }

`const`

```cpp
void BuildDebugSnapshot(TArray< FComposableCameraTreeNodeSnapshot > & OutNodes) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:371

Build a flat DFS pre-order snapshot of the tree for every debug consumer (2D panel, `showdebug camera`, dump commands. All render from the snapshot through [`ComposableCameraDebug::AppendTreeNodeLine`](../helpers/ComposableCameraDebug.md#appendtreenodeline)). Appends to OutNodes (caller is responsible for Reset if starting fresh). Computes bIsDominantLeaf as part of the walk (root->Right* ->leaf).

---

#### DrawTransitionsDebug { #drawtransitionsdebug }

`const`

```cpp
void DrawTransitionsDebug(class UWorld * World, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:399

Walk every Inner (transition) node reachable from the tree's root and invoke [`UComposableCameraTransitionBase::DrawTransitionDebug`](../transitions/UComposableCameraTransitionBase.md#drawtransitiondebug-1) on each. Each transition self-gates on its own `CCS.Debug.Viewport.Transitions.<Name>` CVar. If none are enabled, this call is effectively free.

When the walk hits a reference leaf, it recurses into the captured `SnapshotRoot` so any intra-context transition still in flight inside the snapshot is also drawn. Since snapshot RefLeaves form a DAG (multiple RefLeaves can share a SnapshotRoot; one Inner inside a snapshot can be reached via two paths), visited-node deduplication inside the recursive helper ensures each transition draws once per frame.

Compiled out in shipping builds.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `World` | `class UWorld *` | World to draw into (routed through the LineBatcher -> visible in every viewport). |
| `bViewerIsOutsideCamera` | `bool` | Same convention as node debug: true while the player is NOT looking through the blended camera. Passed through to each transition's override so it can gate frustum pieces. |

---

#### DrawTransitionsDebug { #drawtransitionsdebug-1 }

`const`

```cpp
void DrawTransitionsDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:400

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-8) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-8 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:404

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](../structs/FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`RootNode`](#rootnode)  | Root of the evaluation tree. Null if no camera has been activated yet. |
| TWeakPtr< [`FComposableCameraSnapshotLifetime`](../structs/FComposableCameraSnapshotLifetime.md#fcomposablecamerasnapshotlifetime) > | [`SnapshotLifetime`](#snapshotlifetime)  |  |
| TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`RunningCamera`](#runningcamera-1)  | Currently running (target) camera. |

---

#### RootNode { #rootnode }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > RootNode
```

Type: TSharedPtr< [`FComposableCameraEvaluationTreeNode`](../structs/FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:408

Root of the evaluation tree. Null if no camera has been activated yet.

---

#### SnapshotLifetime { #snapshotlifetime }

```cpp
TWeakPtr< FComposableCameraSnapshotLifetime > SnapshotLifetime
```

Type: TWeakPtr< [`FComposableCameraSnapshotLifetime`](../structs/FComposableCameraSnapshotLifetime.md#fcomposablecamerasnapshotlifetime) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:410

---

#### RunningCamera { #runningcamera-1 }

```cpp
TObjectPtr< UComposableCameraInstance > RunningCamera
```

Type: TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:415

Currently running (target) camera.

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`CaptureSnapshot`](#capturesnapshot)  |  |
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](../structs/FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`CollapseFinishedTransitions`](#collapsefinishedtransitions)  | Collapse finished transitions in the tree. |

---

#### CaptureSnapshot { #capturesnapshot }

```cpp
void CaptureSnapshot(FComposableCameraEvaluationTreeReferenceLeafNodeWrapper & OutReference)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:411

---

#### CollapseFinishedTransitions { #collapsefinishedtransitions }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > CollapseFinishedTransitions(const TSharedPtr< FComposableCameraEvaluationTreeNode > & InNode, uint64 PruneOperation, bool bCallerPinsOneExtraRef = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:430

Collapse finished transitions in the tree.

When an inner node's transition is finished (or its source is destroyed), the node is replaced by its right (target) subtree and the left (source) subtree ownership is released. Captured reference subtrees are traversed without evaluating them or following their source Director's current root.

Transient cameras are not managed here. They live in separate contexts and their lifecycle is handled by the context stack's auto-pop mechanism.

**Returns**

The node that should replace the input node in the tree.

### Private Static Methods

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](../structs/FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`CloneFrozenSubtree`](#clonefrozensubtree) `static` | Recursively set bFrozen on all leaf and reference-leaf nodes in a subtree, Copy-On-Write cloning any node shared with external SnapshotRoot references. |
| `void` | [`BuildNodeDebugSnapshot`](#buildnodedebugsnapshot) `static` | Flatten the tree for debugging. |
| `void` | [`AddTreeReferencedObjects`](#addtreereferencedobjects) `static` | Register object references for garbage collection. |
| `void` | [`DrawTransitionsNodeDebug`](#drawtransitionsnodedebug) `static` | Recursive companion to [`DrawTransitionsDebug`](#drawtransitionsdebug). Inner nodes invoke the transition's override and recurse into both children. ReferenceLeaf nodes recurse into the captured SnapshotRoot so intra-blend transitions inside the snapshot still draw. Leaf nodes terminate. |

---

#### CloneFrozenSubtree { #clonefrozensubtree }

`static`

```cpp
static TSharedPtr< FComposableCameraEvaluationTreeNode > CloneFrozenSubtree(const TSharedPtr< FComposableCameraEvaluationTreeNode > & Node, bool bFrozen)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:439

Recursively set bFrozen on all leaf and reference-leaf nodes in a subtree, Copy-On-Write cloning any node shared with external SnapshotRoot references.

---

#### BuildNodeDebugSnapshot { #buildnodedebugsnapshot }

`static`

```cpp
static void BuildNodeDebugSnapshot( const TSharedPtr<FComposableCameraEvaluationTreeNode>& Node, int32 Depth, bool bIsLastSibling, uint32 AncestorLastFlagsBitmask, TSet<const FComposableCameraEvaluationTreeNode*>& VisitedNodes, bool bOnTargetPath, TArray<FComposableCameraTreeNodeSnapshot>& OutNodes, bool bInReferencedSubtree = false);
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:459

Flatten each shared node once. The target path is reserved first so the active camera remains visible when a source snapshot shares the same leaf.

---

#### AddTreeReferencedObjects { #addtreereferencedobjects }

`static`

```cpp
static void AddTreeReferencedObjects(const TSharedPtr< FComposableCameraEvaluationTreeNode > & Node, FReferenceCollector & Collector, TSet< const FComposableCameraEvaluationTreeNode * > & VisitedNodes)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:472

Recursively register UObject references in the tree for garbage collection.

---

#### DrawTransitionsNodeDebug { #drawtransitionsnodedebug }

`static`

```cpp
static void DrawTransitionsNodeDebug(const TSharedPtr< FComposableCameraEvaluationTreeNode > & Node, FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera, TSet< const FComposableCameraEvaluationTreeNode * > & VisitedNodes)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:487

Recursive companion to [`DrawTransitionsDebug`](#drawtransitionsdebug). Inner nodes invoke the transition's override and recurse into both children. ReferenceLeaf nodes recurse into the captured SnapshotRoot so intra-blend transitions inside the snapshot still draw. Leaf nodes terminate.

`VisitedNodes` is a DAG-deduplication set: two RefLeaves can share the same SnapshotRoot (or an Inner inside a snapshot can be reached via two paths). Skipping already-visited nodes prevents a transition from drawing its gizmos twice per frame.
