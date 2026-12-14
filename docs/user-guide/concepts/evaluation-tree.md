# Evaluation Tree

The Evaluation Tree is **Tier 2**: it produces a single pose per frame for one context by composing and blending cameras. Every active [Context](context-stack.md) has its own Director, and every Director owns exactly one Evaluation Tree.

## The Director

A Director tracks three things for its context.

- the **running camera** (the current rightmost leaf — the one the player is ultimately being handed off to),
- the **last evaluated pose** (what the player just saw), and
- the **previous evaluated pose** (what the player saw the frame before).

The last two are important because transitions use `(Last - Previous) / DeltaTime` to recover an initial velocity when they start — which is what makes inertialized transitions feel physically plausible (see [Transitions](transitions.md)).

## Three node types

Each kind of tree node produces a pose.

- **Leaf** holds a `UComposableCameraInstance`. Its evaluator runs the compiled camera graph and returns a pose.
- **Reference leaf** holds the captured root of another tree and its source patch manager. The captured branch can keep moving or supply a frozen pose during a [context switch](context-stack.md#inter-context-transitions-why-the-old-context-keeps-evaluating).
- **Inner node** owns a transition evaluator. It blends the left child's source pose and the right child's target pose.

A Director can start empty. The first camera becomes the running leaf. Snapshots can share branches, so a node reached by several paths evaluates at most once per frame.

## How the tree grows when you activate a camera

When you call `Activate Camera` on an already-active context, the tree is rewritten in place. The exact rewrite depends on whether a transition is resolved for the pair (see [Transitions](transitions.md#the-five-tier-resolution-chain)).

**With a transition** (the common case):

```mermaid
flowchart LR
    subgraph Before
        direction TB
        A1["Leaf: CamA"]
    end
    subgraph After
        direction TB
        Inner(["Inner: Transition"])
        Inner --> A2["Leaf: CamA<br/>(source)"]
        Inner --> B1["Leaf: CamB<br/>(target)"]
    end
    Before ~~~ After
```

The old tree becomes the left subtree. A new leaf wrapping the target camera becomes the right subtree. A new inner node (holding the resolved transition) becomes the root. Future activations during an in-progress transition keep grafting onto the left — the old tree slides further left as new cameras arrive on the right.

**Without a transition** (hard cut):

```mermaid
flowchart LR
    subgraph Before
        direction TB
        X["anything"]
    end
    subgraph After
        direction TB
        B["Leaf: CamB"]
    end
    Before ~~~ After
```

The new camera normally becomes the root. A snapshot that still needs the old tree keeps it alive. If a cross-context blend is already in progress, a cut inside the destination replaces only its right branch. A new local blend also goes on that branch. The outer blend keeps its original [transition ID and endpoints](../transitions-and-blending.md#tracking-overlapping-blends).

**With a reference source** (the inter-context case):

```mermaid
flowchart TB
    Inner(["Inner: Transition"])
    Inner --> Ref["RefLeaf: Captured root"]
    Inner --> B["Leaf: CamB"]
```

The reference leaf supplies the outgoing context's pose. The right branch supplies the new camera on push or the preserved tree on resume.

## The collapse rule — why trees stay small

After evaluation, `CollapseFinishedTransitions` promotes the target when a blend finishes or its live source disappears. When two snapshots share a branch, changing one can copy it so the other keeps its original state.

Suppose C is blending from the live result of A → B. If A retires, the inner blend can fall back to B and C still has a source. If B retires, that live branch loses its destination. The outer blend cuts to C and reports an interruption if already running. A frozen branch with a cached pose remains usable. The same checks apply when the source comes through a reference leaf.

## Node-inside-camera evaluation

The Camera Type Asset supplies immutable templates and a compiled execution order. Each instance has its own runtime data block. For built-in C++ nodes the evaluator allocates node and interpolator state together in an arena. This keeps a damper's history independent across two instances of the same asset.

1. At activation, bind typed inputs and outputs, initialize node state and run the BeginPlay chain. Before replacing the old leaf, the Director can [copy pivot history](../transitions-and-blending.md#preserving-pivot-motion) from the running camera. Even during an unfinished blend, the history comes from that camera's last evaluation, independently of the blended pose.
2. Each frame, reset variables marked for per-frame reset and run pre-tick callbacks. Walk the Start chain in order. Each node receives the previous pose, writes a new pose and can publish values for later steps.
3. Run post-tick callbacks and return the pose. A [muted node](../graph-editor.md#find-and-bypass-nodes) skips evaluation.

## GC and ownership

Shared lifetime tokens keep a camera and source patches alive until the last snapshot releases them. The tree and evaluators report referenced UObjects to garbage collection. [Custom nodes](../../extending/custom-nodes.md) and [transitions](../../extending/custom-transitions.md) can use UObject callbacks through adapters or supply native evaluators.

## In summary

Leaves provide poses and inner nodes blend them. While a blend is active, the target is the rightmost camera and the source may include earlier blends or another context.

Next: [what transitions actually do between those two input poses](transitions.md).
