
# FComposableCameraTreeNodeSnapshot { #fcomposablecameratreenodesnapshot }

```cpp
#include <ComposableCameraDebugPanelData.h>
```

```cpp
struct FComposableCameraTreeNodeSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:40

One node in an evaluation tree, flattened. Produced by [UComposableCameraEvaluationTree::BuildDebugSnapshot](../core/UComposableCameraEvaluationTree.md#builddebugsnapshot-3).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraTreeNodeKind`](../enumerations/Enumerations.md#ecomposablecameratreenodekind) | [`Kind`](#kind-2)  | Node kind. |
| `int32` | [`Depth`](#depth-1)  | Depth in the tree (root of this director's tree is 0). |
| `FString` | [`DisplayLabel`](#displaylabel)  | Primary display label (camera name / director name / transition class name). |
| `bool` | [`bDestroyed`](#bdestroyed)  | True if the underlying pointer was IsValid-false at snapshot time. |
| `bool` | [`bIsDominantLeaf`](#bisdominantleaf)  | True for the single "dominant" leaf in this tree. The one that would remain if every transition collapsed immediately. Computed by walking root->Right ->Right ->... ->leaf. Leaves that are part of an active transition's source (Left) side will have this as false. |
| `bool` | [`bIsLastSibling`](#bislastsibling)  | True if this node is the last child of its parent. For an InnerTransition parent, the Left (source) child has this false and the Right (target) child has this true. Trivially true for tree roots. Drives whether the connector glyph is drawn as ` (last) or ` (middle). |
| `uint32` | [`AncestorLastFlagsBitmask`](#ancestorlastflagsbitmask) | Branch guides for the debug tree. |
| `bool` | [`bIsTransient`](#bistransient-2) | Whether the leaf camera is transient. |
| `float` | [`LifeElapsed`](#lifeelapsed)  | Lifetime elapsed in seconds (only meaningful when bIsTransient). |
| `float` | [`LifeTotal`](#lifetotal)  | Total lifetime in seconds (only meaningful when bIsTransient). |
| `float` | [`TransitionProgress`](#transitionprogress)  | Transition progress in [0..1]. -1 if transition is null. |
| `float` | [`TransitionElapsed`](#transitionelapsed)  | Elapsed transition time in seconds. |
| `float` | [`TransitionTotal`](#transitiontotal)  | Total transition time in seconds. |
| `bool` | [`bInReferencedSubtree`](#binreferencedsubtree)  | True if this node was flattened from a ReferenceLeaf's `SnapshotRoot`, i.e. it belongs to the referenced *source* director's tree that has been inlined under a ReferenceLeaf during the snapshot build. Panel renderer uses this to pick a dimmer color (the referenced tree is a frozen source snapshot, not the active target tree). |
| `bool` | [`bIsReferencedRoot`](#bisreferencedroot)  | True only on the single node that is the direct child of a ReferenceLeaf (the referenced subtree's root). Suppresses the `[from]/[to]` role prefix at that seam. The usual "Depth > 0 means transition parent" invariant does not hold across the RefLeaf boundary (a RefLeaf is a leaf in the outer tree with a synthetic 1-child visual expansion; it is not a transition). |
| `TArray< float >` | [`BlendCurveSamples`](#blendcurvesamples)  | Blend-weight curve sampled at N+1 evenly spaced points in [0, 1], produced by calling `GetBlendWeightAt(i/N)` on the live transition at snapshot-build time. Drives the debug panel's in-row sparkline: amber "area-under-curve" filled up to [`TransitionProgress`](#transitionprogress) shows how far the blend has gone along its timing curve, and a thin outline shows the entire curve shape. |

---

#### Kind { #kind-2 }

```cpp
EComposableCameraTreeNodeKind Kind = EComposableCameraTreeNodeKind::Leaf
```

Type: [`EComposableCameraTreeNodeKind`](../enumerations/Enumerations.md#ecomposablecameratreenodekind)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:43

Node kind.

---

#### Depth { #depth-1 }

```cpp
int32 Depth = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:46

Depth in the tree (root of this director's tree is 0).

---

#### DisplayLabel { #displaylabel }

```cpp
FString DisplayLabel
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:49

Primary display label (camera name / director name / transition class name).

---

#### bDestroyed { #bdestroyed }

```cpp
bool bDestroyed = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:52

True if the underlying pointer was IsValid-false at snapshot time.

---

#### bIsDominantLeaf { #bisdominantleaf }

```cpp
bool bIsDominantLeaf = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:58

True for the single "dominant" leaf in this tree. The one that would remain if every transition collapsed immediately. Computed by walking root->Right ->Right ->... ->leaf. Leaves that are part of an active transition's source (Left) side will have this as false.

---

#### bIsLastSibling { #bislastsibling }

```cpp
bool bIsLastSibling = true
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:64

True if this node is the last child of its parent. For an InnerTransition parent, the Left (source) child has this false and the Right (target) child has this true. Trivially true for tree roots. Drives whether the connector glyph is drawn as ` (last) or ` (middle).

---

#### AncestorLastFlagsBitmask { #ancestorlastflagsbitmask }

```cpp
uint32 AncestorLastFlagsBitmask = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:73

Each set bit marks an ancestor that was the last child at its depth.

---

#### bIsTransient { #bistransient-2 }

```cpp
bool bIsTransient = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:77

True if the leaf's camera is marked transient.

---

#### LifeElapsed { #lifeelapsed }

```cpp
float LifeElapsed = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:79

Lifetime elapsed in seconds (only meaningful when bIsTransient).

---

#### LifeTotal { #lifetotal }

```cpp
float LifeTotal = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:81

Total lifetime in seconds (only meaningful when bIsTransient).

---

#### TransitionProgress { #transitionprogress }

```cpp
float TransitionProgress = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:85

Transition progress in [0..1]. -1 if transition is null.

---

#### TransitionElapsed { #transitionelapsed }

```cpp
float TransitionElapsed = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:87

Elapsed transition time in seconds.

---

#### TransitionTotal { #transitiontotal }

```cpp
float TransitionTotal = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:89

Total transition time in seconds.

---

#### bInReferencedSubtree { #binreferencedsubtree }

```cpp
bool bInReferencedSubtree = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:96

True if this node was flattened from a ReferenceLeaf's `SnapshotRoot`, i.e. it belongs to the referenced *source* director's tree that has been inlined under a ReferenceLeaf during the snapshot build. Panel renderer uses this to pick a dimmer color (the referenced tree is a frozen source snapshot, not the active target tree).

---

#### bIsReferencedRoot { #bisreferencedroot }

```cpp
bool bIsReferencedRoot = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:104

True only on the single node that is the direct child of a ReferenceLeaf (the referenced subtree's root). Suppresses the `[from]/[to]` role prefix at that seam. The usual "Depth > 0 means transition parent" invariant does not hold across the RefLeaf boundary (a RefLeaf is a leaf in the outer tree with a synthetic 1-child visual expansion; it is not a transition).

---

#### BlendCurveSamples { #blendcurvesamples }

```cpp
TArray< float > BlendCurveSamples
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:118

Blend-weight curve sampled at N+1 evenly spaced points in [0, 1], produced by calling `GetBlendWeightAt(i/N)` on the live transition at snapshot-build time. Drives the debug panel's in-row sparkline: amber "area-under-curve" filled up to [`TransitionProgress`](#transitionprogress) shows how far the blend has gone along its timing curve, and a thin outline shows the entire curve shape.

Empty for non-transition nodes and for transitions whose pointer was null at snapshot time. 24 samples (25 values) is the convention used by `BuildNodeDebugSnapshot`. Enough for Ease / Cubic / Smoother shoulders to read distinctly at typical panel widths, while staying a trivial allocation cost.
