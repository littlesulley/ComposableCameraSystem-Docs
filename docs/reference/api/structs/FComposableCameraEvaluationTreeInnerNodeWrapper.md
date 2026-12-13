
# FComposableCameraEvaluationTreeInnerNodeWrapper { #fcomposablecameraevaluationtreeinnernodewrapper }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTreeInnerNodeWrapper
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:148

Inner node wrapper: wraps a transition that blends between a source (left) and target (right) subtree. Owns its child nodes via shared pointers.

Per-frame memoization (same rationale as LeafNodeWrapper): a snapshot DAG can traverse the same Inner node twice in one frame, and `Transition->Evaluate` decrements `RemainingTime`. So a naive re-entry would make the transition run at 2x speed. Cache the blended pose on first access and return it verbatim on every subsequent access in the same frame.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) > | [`TransitionEvaluator`](#transitionevaluator)  | Primary zero-UObject runtime transition evaluator. |
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`Transition`](#transition-4)  | Optional legacy fallback slot retained only for low-level tests that populate Inner.Transition directly. |
| TSharedPtr< [`FComposableCameraEvaluationTransitionLifetime`](FComposableCameraEvaluationTransitionLifetime.md#fcomposablecameraevaluationtransitionlifetime) > | [`TransitionLifetime`](#transitionlifetime)  |  |
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`LeftNode`](#leftnode)  |  |
| TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`RightNode`](#rightnode)  |  |
| `uint64` | [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter)  | GFrameCounter at the last time this node's Evaluate advanced the transition. |
| `bool` | [`bFrozen`](#bfrozen-1)  | When true, Evaluate returns CachedBlendedPose without advancing Transition or collapsing. |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`CachedBlendedPose`](#cachedblendedpose)  | Blended pose from the last Evaluate at [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter). |

---

#### TransitionEvaluator { #transitionevaluator }

```cpp
TSharedPtr< FComposableCameraTransitionEvaluator > TransitionEvaluator
```

Type: TSharedPtr< [`FComposableCameraTransitionEvaluator`](FComposableCameraTransitionEvaluator.md#fcomposablecameratransitionevaluator-1) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:151

Primary zero-UObject runtime transition evaluator.

---

#### Transition { #transition-4 }

```cpp
TObjectPtr< UComposableCameraTransitionBase > Transition { nullptr }
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:154

Optional legacy fallback slot retained only for low-level tests that populate Inner.Transition directly.

---

#### TransitionLifetime { #transitionlifetime }

```cpp
TSharedPtr< FComposableCameraEvaluationTransitionLifetime > TransitionLifetime
```

Type: TSharedPtr< [`FComposableCameraEvaluationTransitionLifetime`](FComposableCameraEvaluationTransitionLifetime.md#fcomposablecameraevaluationtransitionlifetime) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:155

---

#### LeftNode { #leftnode }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > LeftNode
```

Type: TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:156

---

#### RightNode { #rightnode }

```cpp
TSharedPtr< FComposableCameraEvaluationTreeNode > RightNode
```

Type: TSharedPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:157

---

#### LastEvaluatedFrameCounter { #lastevaluatedframecounter }

```cpp
uint64 LastEvaluatedFrameCounter { MAX_uint64 }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:160

GFrameCounter at the last time this node's Evaluate advanced the transition.

---

#### bFrozen { #bfrozen-1 }

```cpp
bool bFrozen { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:163

When true, Evaluate returns CachedBlendedPose without advancing Transition or collapsing.

---

#### CachedBlendedPose { #cachedblendedpose }

```cpp
FComposableCameraPose CachedBlendedPose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:166

Blended pose from the last Evaluate at [`LastEvaluatedFrameCounter`](#lastevaluatedframecounter).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-14)  |  |
| `void` | [`EvaluateInto`](#evaluateinto-7)  |  |

---

#### Evaluate { #evaluate-14 }

```cpp
FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:168

---

#### EvaluateInto { #evaluateinto-7 }

```cpp
void EvaluateInto(float DeltaTime, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:169
