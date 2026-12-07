
# FComposableCameraEvaluationTreeInnerNodeWrapper { #fcomposablecameraevaluationtreeinnernodewrapper }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTreeInnerNodeWrapper
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:132

Inner node wrapper: wraps a transition that blends between a source (left) and target (right) subtree. Owns its child nodes via shared pointers.

Per-frame memoization (same rationale as LeafNodeWrapper): a snapshot DAG can traverse the same Inner node twice in one frame, and `Transition->Evaluate` decrements `RemainingTime`. So a naive re-entry would make the transition run at 2x speed. Cache the blended pose on first access and return it verbatim on every subsequent access in the same frame.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`Transition`](#transition-4)  |  |
| TSharedPtr< [`FComposableCameraEvaluationTransitionLifetime`](FComposableCameraEvaluationTransitionLifetime.md#fcomposablecameraevaluationtransitionlifetime) > | [`TransitionLifetime`](#transitionlifetime)  |  |
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`LeftNode`](#leftnode)  |  |
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`RightNode`](#rightnode)  |  |
| `uint64` | [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter)  | GFrameCounter at the last time this node's Evaluate advanced the transition. |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`CachedBlendedPose`](#cachedblendedpose)  | Blended pose from the last Evaluate at [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter). |

---

#### Transition { #transition-4 }

```cpp
TObjectPtr< UComposableCameraTransitionBase > Transition { nullptr }
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:134

---

#### TransitionLifetime { #transitionlifetime }

```cpp
TSharedPtr< FComposableCameraEvaluationTransitionLifetime > TransitionLifetime
```

Type: TSharedPtr< [`FComposableCameraEvaluationTransitionLifetime`](FComposableCameraEvaluationTransitionLifetime.md#fcomposablecameraevaluationtransitionlifetime) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:135

---

#### LeftNode { #leftnode }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > LeftNode
```

Type: TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:136

---

#### RightNode { #rightnode }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > RightNode
```

Type: TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:137

---

#### LastEvaluatedFrameCounter { #lastevaluatedframecounter }

```cpp
uint64 LastEvaluatedFrameCounter { 0 }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:140

GFrameCounter at the last time this node's Evaluate advanced the transition.

---

#### CachedBlendedPose { #cachedblendedpose }

```cpp
FComposableCameraPose CachedBlendedPose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:143

Blended pose from the last Evaluate at [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-12)  |  |

---

#### Evaluate { #evaluate-12 }

```cpp
FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:145
