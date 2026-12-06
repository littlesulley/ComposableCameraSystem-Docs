# Tutorial: Authoring a CCS Camera in Sequencer

Build a CCS camera that runs its node graph as you scrub Sequencer. You'll keyframe a dolly move and a FOV change on an `AComposableCameraLevelSequenceActor`. For playback of a sequence built with standard CineCameraActors, see [Level Sequence Integration](level-sequence-camera.md).

## 0. What we're actually building

Over three seconds, Sequencer animates `DollyDistance` (a vector) and `FovOverride` (a float). The **Camera Cut** track selects the camera, and **Play Cutscene Sequence** blends the shot into and out of gameplay.

## Prerequisites

- The [Follow Camera](follow-camera.md) tutorial done — you should be comfortable authoring a TypeAsset and wiring input parameters.
- The [Level Sequence Integration](level-sequence-camera.md) tutorial done — you need an `AComposableCameraPlayerCameraManager` wired up and a working **Play Cutscene Sequence** trigger.
- `showdebug camera` prints the expected overlay in PIE (or `CCS.Debug.Panel 1` for the always-on panel).

## 1. Author a TypeAsset with exposed variables { #1-author-a-typeasset-with-exposed-parameters }

Sequencer can animate both exposed parameters and exposed variables. This dolly example uses variables to match the graph and track menus in the screenshots.

### 1a. Create the TypeAsset

Content Browser → right-click → **Composable Camera System → Camera Type Asset**. Name it `CT_SequencerDolly`.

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

## 2. Add the actor as a Sequencer Spawnable

Open or create a Level Sequence in Sequencer. To add the CCS actor:

1. Search `ComposableCameraLevelSequenceActor` in the Actors panels and drag it in the Sequencer. This automatically creates a Spawnable binding.
	![[assets/images/Pasted image 20260421083449.png]]
	
2. In the Outliner, expand the new binding. You will see:
	![[assets/images/Pasted image 20260421083743.png]]

## 3. Assign the TypeAsset

Click the `LevelSequenceComponent` row in the Sequencer Outliner. In the **Details** panel:

- **Type Asset Reference → Type Asset** — set to `CT_SequencerDolly`.

![[assets/images/Pasted image 20260421084008.png]]

The component reads the asset and fills the **Variables** bag with `DollyDistance`, `FovOverride`, and `FollowTarget`.

## 4. Add a CameraCut section

Before adding parameter tracks, wire the CameraCut:

1. In the Sequencer Outliner, right-click → **Add Track → Camera Cut Track** (if no Camera Cut Track exists yet).
2. In the Camera Cut Track, click **+ Camera** and pick the `AComposableCameraLevelSequenceActor` binding.
3. Drag the section to cover the full sequence range (or just the portion you want this camera active).

![[assets/images/Pasted image 20260421084140.png]]

At the start of the cut, Sequencer calls `SetViewTarget` with this binding. During gameplay, the PCM creates a proxy that relays the actor's CineCamera pose into CCS.

### Key Spawn Tracks from Camera Cuts

For Spawnable CCS actors, use **Tools -> Composable Camera System -> Key Spawn Tracks From Camera Cuts** after the Camera Cut track is laid out. The tool reads the focused Level Sequence's Camera Cut sections, finds spawnable `AComposableCameraLevelSequenceActor` bindings, and rebuilds each actor's Spawn Track so the actor exists only across the cut ranges that target it.

The same action is available as the editor console command:

```text
CCS.Editor.KeySpawnTracksFromCameraCuts
```

This is now the preferred lifetime model for CCS Sequencer cameras. While the actor exists, its Level Sequence component evaluates; when the Spawn Track disables it, the component and its transient internal camera are torn down with the spawned actor.

## 5. Add and keyframe tracks { #5-add-and-keyframe-parameter-tracks }

Add the animation tracks and bind your subject.

1. Right click **+ Track** on the `ComposableCameraLevelSequenceActor` → `LevelSequenceComponent`.

	![[assets/images/Pasted image 20260421084311.png]]

2. In the Sequencer Outliner, expand the `LevelSequenceComponent` row.
3. Click the small **+** next to the component row, then select **Camera Variables → Dolly Distance**. Expand the vector track to see X, Y, and Z.

	![[assets/images/Pasted image 20260421084401.png]]
	
4. Under **Camera Variables**, add **Fov Override** and **Follow Target**.
5. In the **Follow Target** row, choose your character.

![[assets/images/Pasted image 20260421084451.png]]

With the tracks added, keyframe them:

| Time | DollyDistance | FovOverride |
| ---- | ------------- | ----------- |
| 0:00 | (-300, 0, 80) | 70          |
| 0:03 | (-150, 0, 80) | 55          |

At `0:00`, expand the tracks and add the starting keys. Move to `0:03`, enter the end values, and add the second set of keys. Use **Auto (cubic)** interpolation to ease into and out of the move.

![[assets/images/Pasted image 20260421085443.png]]

!!! tip "No keyframe button visible?"
    Check that the input uses a type Sequencer can animate, such as Float or Vector. The actor-reference row shows a binding picker.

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

For keying, select the CCS actor binding, its Transform track, a transform section, or a transform key area in Sequencer. The command only writes to transform tracks that belong to a `AComposableCameraLevelSequenceActor`, its component binding, or descendants.

## 7. Variables vs Parameters

The TypeAsset can expose both *Parameters* and *Variables*. In the Sequencer path they show up as separate track groups:

- **Camera Parameters** tracks drive `TypeAssetReference.Parameters` — these match the TypeAsset's **Exposed Parameters** list.
- **Camera Variables** tracks drive `TypeAssetReference.Variables` — these match the TypeAsset's **Exposed Variables** list.

Mechanically the distinction is the same as in the runtime activation path: parameters are injected before `Initialize()` and can't be modified by nodes; variables are read-write throughout the frame and nodes can publish to them. For Sequencer use, prefer **Parameters** for authoring-time inputs (distances, angles, FOVs) and reserve **Variables** for values you want to both keyframe and read back out of the camera during evaluation.

![[assets/images/Pasted image 20260424005409.png]]

## Common pitfalls

- **Actor doesn't appear in the class picker.** Search for "Composable Camera Level Sequence Actor" — the display name. The actor is placeable and can also be used as a Sequencer Spawnable or Possessable; if it is missing, confirm the plugin's editor module is loaded and the sequence is not filtering the class picker.
- **No tracks show up under the component.** Check that the component points to the TypeAsset, then save the asset and confirm the inputs appear in **Exposed Variables** or **Exposed Parameters**.
- **Camera Cut Track doesn't see the actor.** Make sure the CameraCut section references the Spawnable binding (not a level-placed actor). Right-click the CameraCut section → **Set Camera** and confirm the binding name matches.
- **Parameter keyframes have no effect at runtime.** The per-frame parameter application is done in `TickComponent` via `ApplyParameterBlock`. The component evaluates while its owning Spawnable exists. Confirm the Spawn Track keeps the actor spawned across the keyframed range, or run **Key Spawn Tracks From Camera Cuts** after changing Camera Cut timing.
- **Camera snaps at CameraCut boundary instead of blending.** Supply an `Enter Transition` to **Play Cutscene Sequence**, or set a default Enter Transition on the `CT_SequencerDolly` TypeAsset. The CCS proxy-camera activation goes through the same transition resolution chain as any other camera activation.
- **`FollowTarget` resolves to null at runtime.** The actor reference set in the Details panel binds to a level actor. If the sequence is played in a level that doesn't contain that actor (e.g. a streaming sub-level that hasn't loaded), the reference will be null and `ReceivePivotActorNode` will output the unmodified input pose. Use Sequencer's **Object Reference Binding** system or set the parameter from Blueprint with a live actor reference instead.
- **Physical optics (focal length, aperture) aren't affected by the TypeAsset.** The component writes position and rotation only — physical optics stay on the CineCamera and are controlled by Sequencer's standard camera component property tracks (`Camera Component → Current Focal Length`, etc.). Wire those tracks alongside your CCS parameter tracks.

## Where next

- [Level Sequence Integration](level-sequence-camera.md) — the complementary tutorial: playing a standard LS with `CineCameraActors` through the CCS cutscene system.
- [Shot-Based Keyframing in Sequencer](shot-based-keyframing.md) — author Shot Sections that solve framing from targets instead of keyframing camera parameters directly.
- [Node Catalog → PostProcessNode](../reference/nodes.md#postprocessnode) — add a `PostProcessNode` to the TypeAsset to keyframe bloom, depth-of-field, or color grading through the same parameter track mechanism.
- [Concepts → Context Stack](../user-guide/concepts/context-stack.md) — the full model for how the cutscene context and inter-context transitions work.
- [C++ API → AComposableCameraLevelSequenceActor](../reference/api/actors/AComposableCameraLevelSequenceActor.md) — class reference for the Spawnable actor.
- [C++ API → UComposableCameraLevelSequenceComponent](../reference/api/uobjects-other/UComposableCameraLevelSequenceComponent.md) — component reference, including `SetEvaluationEnabled`
