# Architecture Overview

Each frame, ComposableCameraSystem sends a single pose to the viewport. That pose includes position, rotation, field of view, projection, and physical lens settings. The context stack chooses the active mode, and that mode's evaluation tree produces the pose.

## The layered picture

```mermaid
flowchart TB
    subgraph PCM["<b>AComposableCameraPlayerCameraManager</b> — replaces APlayerCameraManager"]
        direction TB
        MM[ModifierManager]
        CA["Camera Actions (TSet)"]
        subgraph CS["<b>Context Stack</b> — Tier 1 · macro mode switching"]
            direction LR
            Base["[ Base ]"] --- Cut["[ Cutscene ]"] --- Top["[ Active&nbsp;(top) ]<br/><i>evaluated</i>"]
        end
        subgraph DIR["<b>Director</b> — one per context · owns the running camera"]
            direction TB
            subgraph ET["<b>Evaluation Tree</b> — Tier 2 · per-context blending"]
                direction TB
                Inner(["Inner: Transition"])
                Inner --> LeafA["Leaf: CamA<br/>(source)"]
                Inner --> LeafB["Leaf: CamB<br/>(target / running)"]
            end
        end
        CS -.->|"each entry owns"| DIR
    end
    classDef pcm fill:#eef3ff,stroke:#4a69bb,stroke-width:1.5px;
    classDef stack fill:#fff4e6,stroke:#d97706;
    classDef tree fill:#e8f7ee,stroke:#0e9f6e;
    class PCM pcm;
    class CS stack;
    class ET tree;
```

Read it top-down:

- **Player Camera Manager (PCM)** sits where Unreal's `APlayerCameraManager` would — it's a subclass (`AComposableCameraPlayerCameraManager`) that every interested PlayerController points at via `PlayerCameraManagerClass` (see [Enabling the Plugin](../../getting-started/enabling-plugin.md)). It owns everything below it and drives the per-frame loop.
- **Context Stack** keeps named contexts such as `Gameplay`, `Cutscene` and `UI`. The top context drives the view. During a blend, a reference leaf can still evaluate a captured branch from another context. The first entry in `UComposableCameraProjectSettings::ContextNames` initializes the base context. See [Context Stack](context-stack.md).
- **Director** is per-context. It owns an Evaluation Tree, tracks the currently-running camera, and remembers the last two evaluated poses — which transitions use for velocity calculations. See [Evaluation Tree](evaluation-tree.md).
- **Evaluation Tree** is a binary tree of leaves (wrapping a Camera) and inner nodes (wrapping a Transition). Leaves produce poses; inner nodes blend two poses into one. See [Evaluation Tree](evaluation-tree.md).
- **Camera instance** (`UComposableCameraInstance`) owns an `FComposableCameraEvaluator`. The evaluator runs the [Camera Type Asset](../authoring-camera-types.md) graph with its own pose, pin values and node state. Standard activation does not spawn a camera actor.
- **[Auto-Director](../auto-director.md)** is an optional component on the Pawn or controller. It selects a gameplay camera by rule and lets the context's Director blend it.
- **Camera Node** is a single-responsibility operator. It reads the input pose, applies its logic, and writes an output pose. Nodes also talk to each other through a typed pin system routed by a flat `RuntimeDataBlock`. See [Node Catalog](../../reference/nodes.md).
- **Transition** is a pose-only blender. Each frame it receives two input poses (source and target) and outputs one blended pose. It never references the source/target cameras directly. See [Transitions](transitions.md).
- **Modifier** targets a specific *node class* and overrides its parameters at runtime. Priority resolves per property for Node Type modifiers. The asset chooses reactivation or in-place changes. See [Modifiers](modifiers.md).
- **Action** runs before or after the camera or a chosen node. It uses its own expiration rule and can stay bound to one camera or follow switches. See [Camera Actions](../camera-actions.md).

## What happens on one frame

Once per frame, `AComposableCameraPlayerCameraManager::DoUpdateCamera(DeltaTime)` drives this sequence:

```mermaid
flowchart TB
    Start(["<b>DoUpdateCamera</b>(DeltaTime)"])
    Start --> CSE["ContextStack · Evaluate"]
    CSE --> AP{"Transient&nbsp;&amp;&nbsp;finished?"}
    AP -- yes --> Pop["Auto-pop active context"]
    AP -- no  --> DE
    Pop --> DE["ActiveDirector · Evaluate"]
    DE --> ETE["EvaluationTree · Evaluate"]
    ETE --> Walk{"Recursive walk"}
    Walk --> Leaf["<b>Leaf</b><br/>Camera.TickCamera() → pose"]
    Walk --> Ref["<b>RefLeaf</b><br/>Captured tree + source patches → pose"]
    Walk --> In["<b>Inner</b><br/>blend(left, right) → pose"]
    Leaf --> Col["CollapseFinishedTransitions"]
    Ref  --> Col
    In   --> Col
    Col --> Upd["Update Last / Previous EvaluatedPose"]
    Upd --> Post["Update actions, running camera, current context"]
    Post --> Final["Apply patches → FMinimalViewInfo → viewport"]
```

A camera leaf ticks its ordered node list. A reference leaf evaluates a captured tree or reuses its frozen pose during a cross-context blend. Inner nodes blend those poses. After evaluation, `CollapseFinishedTransitions` removes completed blends. The manager then delivers queued [transition events](../blueprint-api.md#transition-events) at the end of its outermost update.

## Where each subsystem is explained

- The LIFO, push/pop semantics, auto-pop for transient cameras, and inter-context resume → [Context Stack](context-stack.md).
- Tree shape, activation rewrites, reference leaves, the collapse rule → [Evaluation Tree](evaluation-tree.md).
- Lifecycle (`TransitionEnabled → OnBeginPlay → OnEvaluate → OnFinished`), velocity-aware inertialization, the five-tier resolution chain → [Transitions](transitions.md).
- Per-property priority, camera reactivation, and in-place value blends → [Modifiers](modifiers.md).
- [Camera Patches](patches.md) layer context and global effects over the evaluated view.
- Temporary per-frame behaviors with built-in expiration, camera-scoped vs. persistent → [Actions](actions.md).
