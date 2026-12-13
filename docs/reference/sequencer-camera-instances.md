# Sequencer Camera Instances

A [Camera Instance track](api/uobjects-other/UMovieSceneComposableCameraInstanceTrack.md) owns one configuration and a managed camera output. It can run a Camera Type graph or solve a composition Shot. An **Activation** section sets when it runs, sibling parameter tracks animate inputs, and a **Camera Cut** selects the view. Adding a second activation reuses the same configuration.

## Create and place a camera

- Drag a Camera Type Asset or Shot Asset from the Content Browser into an editable Level Sequence to create a five-second instance at the playhead. A Patch Type Asset uses a [Patch Track](../user-guide/camera-patches.md) instead.
- To preview before inserting, choose **+ Track → New Camera Shot...**. In the Shot Editor, use **Create Empty Shot**, start from a template, or select a **Camera Type** and choose **Create Draft**.
- In **Sequence**, check the destination and duration. Click **Add at Playhead**, or drag the button to a frame on the timeline. Shift-drop uses the playhead. The sequence needs a playback world and support for Spawnables.

!!! warning "Check the Camera Cuts track first"
    Insertion creates a camera output and replaces overlapping cuts within the new interval. A locked cut can block insertion. Place the draft in a free range if you need to preserve existing coverage.

## Bind subjects and animate inputs

Right-click the instance track and choose **Bind Subjects** to map each Actor input to a Sequencer binding. A Spawnable can be selected even while inactive. Use **Open in Shot Editor** to inspect the composition, check missing bindings or change the subjects.

On the output binding choose **+ Track → Camera Parameters** to add channels for exposed values. Larger menus group fields by node. **Make Section Infinite** on a parameter section retains its keys and removes the section bounds. The activation interval still limits camera evaluation.

Swapping **Camera → Type Asset** carries compatible overrides across and seeds new fields from the replacement asset. If you remove or change a field on the same asset, review the interface error and reconcile the affected values and keys before inserting the draft.

## Adjust timing and repair a cut

With one activation and a matching, unlocked managed cut, moving or trimming the activation can move its cut with it. Editing the cut separately releases automatic timing control. In **Sequence**, use **Set Camera Cut** to cover the displayed clip range again. **Duplicate At Playhead** creates an independent camera with copied settings, subjects and shifted animation.

If a pasted instance shares an output or the camera was removed, right-click the Activation track and choose **Repair Managed Output**, then set the cut again. **Key Spawn Tracks From Camera Cuts** skips instance-driven cameras.

## Reusing shot templates

Choose a **Composable Camera Shot Template Library** and a named Shot to start an independent draft. **Presets** can apply a composition to the current subjects or save a composition for reuse. An instance stores a local copy and can remember its source preset. Bind actors for this sequence even when the preset has preview meshes.

Closing or replacing a modified draft prompts for confirmation. Saving a standalone composition as a preset clears its pending changes until you edit or undo again. A sequence draft still needs insertion.

See [CCS Camera in Sequencer](../tutorials/level-sequence-authoring.md) for a keyed dolly and [Shot-Based Keyframing](../tutorials/shot-based-keyframing.md) for a two-shot and close-up.
