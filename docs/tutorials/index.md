---
title: Tutorials
---

# Tutorials

Build a follow camera, blend into a cutscene, or frame a shot in Sequencer. Each walkthrough shows the graph and Blueprint wiring for a working camera. Look up unfamiliar terms in [Concepts](../user-guide/concepts/index.md) or [Reference](../reference/index.md).

## Prerequisites

All six tutorials assume you've finished [Getting Started](../getting-started/index.md) — that is:

- The plugin is installed and compiled into a C++ project.
- `AComposableCameraPlayerCameraManager` is your `GameMode`'s PCM class (or your `PlayerController`'s override).
- `showdebug camera` prints the in-game overlay during PIE. `CCS.Debug.Panel 1` enables a richer always-on overlay — either works for the verification steps in the tutorials.

## The six walkthroughs

### [Follow Camera](follow-camera.md)

Build a classic third-person follow camera — pivot on the player, camera offset behind, stick-driven orbit, soft collision pushback. The output is a single camera type asset that you can drop onto any character and activate from Blueprint.

*Concepts covered:* pivot vs camera, reflection-driven parameters, `ControlRotateNode` input binding, `CollisionPushNode` tuning, activation from a K2 node.

*Time to complete:* 15–25 minutes.

### [Cutscene Context](cutscene-context.md)

Push a cutscene context during a scripted sequence, hand control to a cinematic camera, and blend cleanly back to gameplay on pop — with the gameplay camera *live* under the cutscene the whole time, so the blend back is seamless.

*Concepts covered:* [Context Stack](../user-guide/concepts/context-stack.md), [reference-based inter-context blending](../user-guide/concepts/evaluation-tree.md), transition resolution across a context pop, `Activate Camera` with a Context Name (implicit push), `TerminateCurrentCamera` / `PopCameraContext`.

*Time to complete:* 20–30 minutes.

### [ADS / Aim Camera](ads-aim-camera.md)

Push an aim-down-sights context on right-click, blend into a tighter camera with lower FOV and slower sensitivity, pop back to the gameplay camera on release. A practical use of context pushing driven by held input rather than a trigger overlap.

*Concepts covered:* [Context Stack](../user-guide/concepts/context-stack.md), context push via held input, inertialized transition tuning, per-weapon modifier layering via camera tags.

*Time to complete:* 15–25 minutes.

### [Level Sequence Integration](level-sequence-camera.md)

Play a ULevelSequence as a CCS-managed cutscene using the **Play Cutscene Sequence** node. The plugin handles context pushing, camera cuts, proxy camera creation, and cleanup automatically — one Blueprint node is all it takes.

*Concepts covered:* [Context Stack](../user-guide/concepts/context-stack.md), `Play Cutscene Sequence` async action, inter-context transitions, CameraCut track integration, `StopCutsceneSequence` for early termination.

*Time to complete:* 20–30 minutes.

### [CCS Camera in Sequencer](level-sequence-authoring.md)

Drag a Camera Type Asset into Sequencer, bind the subject, and key a dolly move and FOV change on the Camera Instance. The managed output projects the graph's pose and optics through Camera Cuts.

*Concepts covered:* `AComposableCameraLevelSequenceActor`, `FComposableCameraTypeAssetReference`, Sequencer Spawnable bindings, keyframeable parameter tracks, PCM-independent evaluation.

*Prerequisites:* [Follow Camera](follow-camera.md) and [Level Sequence Integration](level-sequence-camera.md) completed.

*Time to complete:* 20–30 minutes.

### [Shot-Based Keyframing in Sequencer](shot-based-keyframing.md)

Compose a two-shot and a close-up, bind the subjects and switch between the outputs on the Camera Cuts track.

*Concepts covered:* Camera Instances, Shot Editor drafts, Quick Frame, subject bindings, placement, aim, lens, focus and shot-zone debugging.

*Prerequisites:* [Level Sequence Integration](level-sequence-camera.md) and [CCS Camera in Sequencer](level-sequence-authoring.md) completed.

*Time to complete:* 25–35 minutes.

---

## Related guides { #whats-not-a-tutorial }

- Write custom nodes, transitions, modifiers, and actions in [Extending](../extending/index.md).
- Find editor controls in [The Graph Editor](../user-guide/graph-editor.md).
- Look up nodes and parameters in the [Node Catalog](../reference/nodes.md) and [C++ API Reference](../reference/api/index.md).
- Read how camera contexts work in [Context Stack](../user-guide/concepts/context-stack.md).
