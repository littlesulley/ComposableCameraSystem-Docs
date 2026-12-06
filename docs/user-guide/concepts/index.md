---
title: Concepts
---

# Concepts

Start here to understand what happens when you activate a camera, enter a cutscene, or add a modifier. For a walkthrough, see [Authoring Camera Types](../authoring-camera-types.md). To look up a node or setting, open the [Reference](../../reference/index.md).

## Read these pages in order

1. **[Architecture Overview](overview.md)** — the full pipeline in one picture. Start here.
2. **[Context Stack](context-stack.md)** — Tier 1. Macro-level mode switching: gameplay vs cutscene vs UI.
3. **[Evaluation Tree](evaluation-tree.md)** — Tier 2. Per-context camera blending, frame by frame.
4. **[Transitions](transitions.md)** — pose-only blenders, and the five-tier resolution chain that decides which transition runs between any two cameras.
5. **[Modifiers](modifiers.md)** — post-evaluation tweaks and runtime re-tuning of nodes.
6. **[Actions](actions.md)** — lightweight, self-expiring per-frame behaviors that run alongside the node chain.
7. **[Camera Patches](patches.md)** — time-bounded, envelope-blended overlays that layer a full node graph on top of the running camera's output pose. The right tool for hit reactions, scope-zoom pushes, cinematic overlays, and any temporary effect that needs its own authored graph.

## The two ideas to internalize

**Cameras are built from nodes.** A third-person follow camera can use `ReceivePivotActorNode` to find the target, `CameraOffsetNode` to position the camera, and `CollisionPushNode` to clear walls. Combine nodes in a camera type asset to create a new behavior.

**Contexts choose the mode, trees blend the cameras.** The **Context Stack** suspends gameplay while a cutscene context is active. When the cutscene ends, the **Evaluation Tree** blends back to gameplay using the same transition types it uses within one context.
