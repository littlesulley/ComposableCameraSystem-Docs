# Tutorial: Authoring a CCS Camera in Sequencer

Build a CCS camera that runs its node graph as you scrub Sequencer. You'll keyframe a dolly move and a FOV change on an `AComposableCameraLevelSequenceActor`. For playback of a sequence built with standard CineCameraActors, see [Level Sequence Integration](level-sequence-camera.md).

## 0. What we're actually building

Over three seconds, Sequencer animates `DollyDistance` (a vector) and `FovOverride` (a float). The **Camera Cut** track selects the camera, and **Play Cutscene Sequence** blends the shot into and out of gameplay.

## Prerequisites

- The [Follow Camera](follow-camera.md) tutorial done — you should be comfortable authoring a TypeAsset and wiring input parameters.
- The [Level Sequence Integration](level-sequence-camera.md) tutorial done — you need an `AComposableCameraPlayerCameraManager` wired up and a working **Play Cutscene Sequence** trigger.
- `showdebug camera` prints the expected overlay in PIE (or `CCS.Debug.Panel 1` for the always-on panel).

## 1. Author a TypeAsset with exposed variables { #1-author-a-typeasset-with-exposed-parameters }

Sequencer can animate both exposed parameters and exposed variables. This example exposes variables on the graph and keys them on a managed Camera Instance.

### 1a. Create the TypeAsset

Content Browser → right-click → **Composable Camera System → Composable Camera Type**. Name it `CT_SequencerDolly`.

Open the graph editor. Build the following chain (all shipped nodes):

```
ReceivePivotActorNode
  → CameraOffsetNode         (boom arm: reads DollyDistance)
  → FieldOfViewNode          (reads FovOverride)
```

![[assets/images/Pasted image 20260421082605.png]]

The component evaluates without a PlayerController, so bind `FollowTarget` explicitly to the cinematic subject.

### 1b. Expose the variables { #1b-expose-the-parameters }

In **Exposed Variables**, add these inputs and wire their **Get** nodes as shown below.

| Name            | Type            | Notes                                        |
| --------------- | --------------- | -------------------------------------------- |
| `DollyDistance` | Vector          | Wire to `CameraOffsetNode → CameraOffset`    |
| `FovOverride`   | Float           | Wire to `FieldOfViewNode → FieldOfView`      |
| `FollowTarget`  | Actor Reference | Wire to `ReceivePivotActorNode → PivotActor` |

![[assets/images/Pasted image 20260421082945.png]]

Animate `DollyDistance` and `FovOverride`. Set `FollowTarget` once as an actor reference. You can also expose input pins directly and find them under **Camera Parameters**.

Compile and save `CT_SequencerDolly`.

## 2. Create a Camera Instance

In an editable Level Sequence, move to the start of a free five-second interval. Drag `CT_SequencerDolly` from the Content Browser into Sequencer. This creates a [Camera Instance](../reference/sequencer-camera-instances.md) with an activation section, a managed output camera and a Camera Cut. Existing cuts in that interval are replaced.

## 3. Bind the subject

Right-click the instance track, choose **Bind Subjects** and set `FollowTarget` to your character's Sequencer binding. A Spawnable must be active when the graph reads it. Right-click **Open in Shot Editor** to inspect or change the subject.

## 4. Check Camera Cut coverage

Ensure the activation and Camera Cut cover the first three seconds and the last key. Leave the remaining interval as a hold or trim it after the final key. If you edited the cut separately, use **Sequence → Set Camera Cut** in the Shot Editor to realign it.

### Key Spawn Tracks from Camera Cuts

For a separately placed CCS Spawnable, **Tools → Composable Camera System → Key Spawn Tracks From Camera Cuts** rebuilds its Spawn track from the focused sequence's cuts. The console equivalent is `CCS.Editor.KeySpawnTracksFromCameraCuts`. The command skips instance-driven outputs and bindings with a locked Spawn section. The managed dolly needs no Spawn keys.

## 5. Add and keyframe tracks { #5-add-and-keyframe-parameter-tracks }

On the camera output binding choose **+ Track → Camera Parameters**. Add the X, Y and Z fields for `DollyDistance` and the float `FovOverride`. In a large graph look in the corresponding node group. Use **Bind Subjects** for Actor references.

With the tracks added, keyframe them:

| Time | DollyDistance | FovOverride |
| ---- | ------------- | ----------- |
| 0:00 | (-300, 0, 80) | 70          |
| 0:03 | (-150, 0, 80) | 55          |

At `0:00`, expand the tracks and add the starting keys. Move to `0:03`, enter the end values, and add the second set of keys. Use **Auto (cubic)** interpolation to ease into and out of the move.

!!! tip "No keyframe button visible?"
    Check that the input uses a type Sequencer can animate, such as Float or Vector. Assign actors through **Bind Subjects**.

## Camera Instance tracks and Shot templates

For a sequence-bound draft, use **+ Track → New Camera Shot** in Sequencer or the Shot Editor's authoring panel. A binding has one Camera Instance track. Its sections control activation, and sibling parameter tracks hold the keys.

A **Composable Camera Shot Template Library** offers named starting points. Picking one copies its Shot into the new draft, where you can edit it independently. See [Sequencer Camera Instances](../reference/sequencer-camera-instances.md).

## 6. Play through the sequence from Blueprint

If you want this sequence to play as a proper CCS cutscene (with enter/exit transitions, context push, and gameplay camera live underneath), wire it into the same **Play Cutscene Sequence** node from the Level Sequence Integration tutorial:

```
On Trigger Overlap Begin
  └─> Play Cutscene Sequence
        Level Sequence:      LS_DollyIntro
        Context Name:        Cutscene
        Enter Transition:    InertializedTransition (0.5s)
```

The component applies the keyed values and runs the node chain each frame. The PCM's proxy relays the resulting pose until the sequence ends and the gameplay camera blends back in.

![[assets/images/Cutscene.gif]]

### Piloting in the editor (no Blueprint required)

During authoring you can preview directly in Sequencer without wiring Blueprint:

1. Open the sequence in Sequencer.
2. In the Sequencer toolbar, enable **Camera Lock** (the camera icon) and select the `AComposableCameraLevelSequenceActor` binding.
3. Scrub the timeline. The viewport updates in real time — the CCS node chain runs, the TypeAsset parameters animate, and you see the final CCS pose, including any collision response or screen-space constraints baked into the TypeAsset.

![[assets/images/Cutscene_preview.gif]]

### Keying from the active viewport

Two Level Editor shortcuts help block out CCS Sequencer camera transforms:

| Shortcut | Menu command | Result |
| --- | --- | --- |
| `Ctrl+Alt+C` | **Tools -> Composable Camera System -> Copy Viewport Camera Transform** | Copies the active Level Editor viewport camera as pasteable `FTransform` text. |
| `Ctrl+Alt+K` | **Tools -> Composable Camera System -> Key Viewport Camera Transform** | Keys the active viewport camera transform onto selected CCS Level Sequence Transform tracks at the current Sequencer frame. |

For keying, select the CCS actor binding, its Transform track, a transform section, or a transform key area in Sequencer. A locked destination section at that frame is skipped. Other writable selections can still receive keys.

## 7. Variables vs Parameters

The instance's **Camera Parameters** menu exposes numeric, integer and boolean fields from both parameters and variables. An exposed parameter supplies an input. A variable can also be written by a graph step. For a persistent variable, the evaluator can retain the graph's value until its Sequencer input changes. Use **Reset Every Frame** if the value should be seeded again each frame.

## Common pitfalls

- **No tracks appear.** Select the camera's output binding, check the graph's exposed inputs and resolve any type interface errors.
- **The dolly does not move.** Check the activation, parameter sections and Camera Cut at the same frame. Instance evaluation runs during Sequencer finalization, after transforms and animation update.
- **The camera stays at the origin.** Check that `FollowTarget` resolves at that frame. If the camera output is missing, use **Repair Managed Output** and set the cut again.
- **The FOV key has no effect.** Confirm you are looking through the managed output. A managed camera projects the graph's FOV or focal length, aperture and manual focus distance when set. A free-standing CCS actor keeps its CineCamera optics unless a Patch forces FOV.

## Where next

- [Level Sequence Integration](level-sequence-camera.md) — the complementary tutorial: playing a standard LS with `CineCameraActors` through the CCS cutscene system.
- [Shot-Based Keyframing in Sequencer](shot-based-keyframing.md) — use composition Shots to solve framing from subjects.
- [Node Catalog → PostProcessNode](../reference/nodes.md#postprocessnode) — add a `PostProcessNode` to the TypeAsset to keyframe bloom, depth-of-field, or color grading through the same parameter track mechanism.
- [Concepts → Context Stack](../user-guide/concepts/context-stack.md) — the full model for how the cutscene context and inter-context transitions work.
- [C++ API → AComposableCameraLevelSequenceActor](../reference/api/actors/AComposableCameraLevelSequenceActor.md) — class reference for the Spawnable actor.
- [C++ API → UComposableCameraLevelSequenceComponent](../reference/api/uobjects-other/UComposableCameraLevelSequenceComponent.md) — component reference, including `SetEvaluationEnabled`
