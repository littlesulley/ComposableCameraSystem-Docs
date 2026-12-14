---
title: User Guide
---

# User Guide

Use this guide to build a camera graph, drive it from Blueprint, and choose how it blends with other cameras.

Start with the page that fits what you're working on.

1. **[Concepts](concepts/index.md)** — if you haven't read it yet, start here. Everything below assumes you know what a context, director, evaluation tree, and modifier are.
2. **[Authoring Camera Types](authoring-camera-types.md)** — create graphs, expose parameters and [switch sub-graphs with a Bool](authoring-camera-types.md#choose-a-sub-graph-with-a-bool).
3. **[The Graph Editor](graph-editor.md)** — the UI tour. Palette, pin colors, exec chains, Details panel, build pane, undo/redo.
4. **[Blueprint API](blueprint-api.md)** — activate cameras, bind [transition events](blueprint-api.md#transition-events) and control modifiers.
5. **[Camera Auto-Director](auto-director.md)** — switch cameras from gameplay tags, movement and timed rules.
6. **[Transitions & Blending](transitions-and-blending.md)** — choose a blend, inspect the Routing Matrix and [preserve pivot motion](transitions-and-blending.md#preserving-pivot-motion).
7. **[Camera Patches](camera-patches.md)** — layer effects over a view and [stop a world shake](camera-patches.md#stopping-a-world-shake) for one or more players.
8. **[Sequencer Camera Instances](../reference/sequencer-camera-instances.md)** — create a shot draft, bind subjects and animate camera inputs.
9. **[Mesh Camera Layers](mesh-camera-layers.md)** — trigger cameras and effects on painted surfaces.
10. **[Debugging](debugging.md)** — inspect the live camera, rules, nodes and blends.

If you can wire nodes in Blueprint, you can author a camera. For C++ extensions, see [Custom Nodes](../extending/custom-nodes.md) and [Custom Transitions](../extending/custom-transitions.md).
