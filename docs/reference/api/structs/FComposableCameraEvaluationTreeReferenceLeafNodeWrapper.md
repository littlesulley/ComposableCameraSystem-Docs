
# FComposableCameraEvaluationTreeReferenceLeafNodeWrapper { #fcomposablecameraevaluationtreereferenceleafnodewrapper }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTreeReferenceLeafNodeWrapper
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:103

Reference leaf node wrapper: a lightweight leaf that re-evaluates a captured SUBTREE SNAPSHOT, not a live Director.

Semantics (snapshot, not live): The RefLeaf holds a `TSharedPtr` to the node that was the source director's tree root AT THE TIME THE REFLEAF WAS CREATED. Even if the source director's tree root is later swapped out (e.g. wrapped by a pop Inner), the RefLeaf keeps pointing at the original snapshot.

Why snapshot instead of live: A live reference produces self-recursion during a pop-while-push scenario: A.tree.root is now Inner(pop, RefLeaf A, OldA), B.tree.root is still Inner(push, RefLeaf B, CamB); evaluating A->B -> A loops. A snapshot captures exactly the subtree that should contribute to the blend (the original OldA leaf, not the new wrapped root), so the topology becomes a DAG with no cycles.

Ownership: Captured subtrees retain the same leaf lifetime tokens as the original tree. Releasing a director root never destroys cameras still reachable from a snapshot or another resumed leaf. The last token owner retires the actor. UObject references are separately tracked by the tree's ARO.

Debug-only Director pointer: [`DebugSourceDirector`](#debugsourcedirector) is kept purely for label display (e.g. "[RefLeaf] -> Director_Gameplay" in the debug panel). The runtime path never calls through it. Use only the SnapshotRoot.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`SnapshotRoot`](#snapshotroot)  | Captured subtree to re-evaluate. Non-owning in the UObject sense - `TSharedPtr` keeps the tree struct alive; UObject references inside the subtree are tracked via `AddTreeReferencedObjects`. |
| TSharedPtr< [`FComposableCameraSnapshotLifetime`](FComposableCameraSnapshotLifetime.md#fcomposablecamerasnapshotlifetime) > | [`SnapshotLifetime`](#snapshotlifetime-1)  | Shared by all references to this source, including COW copies. |
| TObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) > | [`SourcePatchManager`](#sourcepatchmanager)  | Source context's PatchManager captured alongside SnapshotRoot so active context-scoped patches blend out smoothly during inter-context transitions. |
| TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) > | [`DebugSourceDirector`](#debugsourcedirector)  | Debug-only: the director that provided the snapshot. Used for human-readable labels; never dereferenced on the evaluation path. |
| `bool` | [`bFrozen`](#bfrozen-2)  | When true, Evaluate returns the last cached pose from the snapshot without re-evaluating it. Structural pruning may still remove transitions completed through another live path; CachedPose remains unchanged. |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`CachedPose`](#cachedpose)  | Cached pose from the last live evaluation. Used both for the `bFrozen == true` path and as the cheap answer when the caller already retrieved it earlier this frame. |
| `uint64` | [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter-1)  | GFrameCounter at the last time the snapshot was evaluated. |

---

#### SnapshotRoot { #snapshotroot }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > SnapshotRoot
```

Type: TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:107

Captured subtree to re-evaluate. Non-owning in the UObject sense - `TSharedPtr` keeps the tree struct alive; UObject references inside the subtree are tracked via `AddTreeReferencedObjects`.

---

#### SnapshotLifetime { #snapshotlifetime-1 }

```cpp
TSharedPtr< FComposableCameraSnapshotLifetime > SnapshotLifetime
```

Type: TSharedPtr< [`FComposableCameraSnapshotLifetime`](FComposableCameraSnapshotLifetime.md#fcomposablecamerasnapshotlifetime) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:110

Shared by all references to this source, including COW copies.

---

#### SourcePatchManager { #sourcepatchmanager }

```cpp
TObjectPtr< UComposableCameraPatchManager > SourcePatchManager { nullptr }
```

Type: TObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:114

Source context's PatchManager captured alongside SnapshotRoot so active context-scoped patches blend out smoothly during inter-context transitions.

---

#### DebugSourceDirector { #debugsourcedirector }

```cpp
TWeakObjectPtr< UComposableCameraDirector > DebugSourceDirector
```

Type: TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:118

Debug-only: the director that provided the snapshot. Used for human-readable labels; never dereferenced on the evaluation path.

---

#### bFrozen { #bfrozen-2 }

```cpp
bool bFrozen { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:123

When true, Evaluate returns the last cached pose from the snapshot without re-evaluating it. Structural pruning may still remove transitions completed through another live path; CachedPose remains unchanged.

---

#### CachedPose { #cachedpose }

```cpp
FComposableCameraPose CachedPose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:128

Cached pose from the last live evaluation. Used both for the `bFrozen == true` path and as the cheap answer when the caller already retrieved it earlier this frame.

---

#### LastEvaluatedFrameCounter { #lastevaluatedframecounter-1 }

```cpp
uint64 LastEvaluatedFrameCounter { MAX_uint64 }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:131

GFrameCounter at the last time the snapshot was evaluated.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-17)  |  |
| `void` | [`EvaluateInto`](#evaluateinto-8)  |  |

---

#### Evaluate { #evaluate-17 }

```cpp
FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:133

---

#### EvaluateInto { #evaluateinto-8 }

```cpp
void EvaluateInto(float DeltaTime, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:134
