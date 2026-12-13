---
title: Shot-Based Keyframing in Sequencer
---

# Tutorial: Shot-Based Keyframing in Sequencer

A Shot tells the camera whom to frame, where to sit, where to aim, and how to
set the lens and focus. Sequencer decides when the Shot is active. The
Composition Solver updates the pose as the subjects move.

Use Shots for close-ups, two-shots, or over-the-shoulder framing that should
hold as subjects move or change between sequences.

## What we're building

Create a wide two-shot, then cut to a close-up of one subject. Each shot has its own [Camera Instance](../reference/sequencer-camera-instances.md) and managed output. The Camera Cuts track selects the view. Older tutorials used a dedicated Shot Track and overlapping Shot Sections. Those controls have been retired.

## Prerequisites

- A project with CCS enabled and `AComposableCameraPlayerCameraManager` in use.
- A Level Sequence with at least one animated subject.
- Familiarity with [Level Sequence Integration](level-sequence-camera.md) and
  [CCS Camera in Sequencer](level-sequence-authoring.md).

## 1. Start a draft

Open the editable Level Sequence, move to the first frame of the intended shot and choose **+ Track → New Camera Shot...**. Check the destination in **Sequence**. In **Create**, choose **Create Empty Shot**.

## 2. Frame two subjects

Under **Edit → Subjects**, use **+ Add Subject** twice and pick the two actors, or use **Add Selected Actors**. Choose **Quick Frame...** and a two-shot. The command fits the framing and lens to the current subjects. Reorder the subjects to change roles. The Follow, Aim and Focus anchors follow the reordered entries.

## 3. Work in the Shot Editor

The screenshot below shows the older Shot Editor with **Drag**, **Free**,
**Lock**, and the **Quick** strip. The current editor calls the two working
modes **Compose** and **Inspect**.

![[assets/images/Pasted image 20260613232744.png]]

In the current editor, use **Compose** (`1`) to move framing handles and
**Inspect** (`2`) to navigate the preview camera. Use **Edit** for common
settings and **Advanced** for the full details. The **Shots** menu switches
between Camera Instances in the active Level Sequence.

In the floating **Tools** menu, **HUD** shows diagnostics and **Guides**
shows the framing overlays. In **Inspect**, **Reset** returns the preview
camera to the solved pose.

After moving the camera in **Inspect**, switch to **Compose** to see
**Save**, **Discard**, or **Stay**. Save solves the current view back into
the relevant Shot fields. Discard returns to the authored pose, and Stay
keeps you in Inspect. If the editor can't solve the view, the status bar
explains what needs attention.

## 4. Author targets

Review the two subjects you just added. In **Advanced**, these appear in the Shot's **Targets** array. Each target contains
an Actor reference plus optional bone, offset, and bounds data.

![[assets/images/Pasted image 20260512144305.png]]

Targets tell the Shot which subjects exist in world space. Placement, Aim,
and Focus choose targets from that list through their anchor settings.

For skeletal subjects, enable bone pivoting and pick a bone or socket from
the searchable combo. For bounds-fit lens solving, use component bounds or
explicit bounds that match the visible subject rather than attached cameras,
debug helpers, or other non-subject components.

For reusable Shot Assets that are not bound to live Sequencer actors yet, set
`Editor Preview Mesh` and `Editor Preview Transform` on each target. These
editor-only fields drive the Shot Editor preview proxy and bone/socket picker
when no Level Sequence binding or authored Actor resolves. Runtime evaluation
and Sequencer playback ignore them; use instance subject bindings for
real playback actor identity.

![[assets/images/Pasted image 20260512144342.png]]

## 5. Set Placement

Placement controls where the camera is.

| Mode | Use it for |
| --- | --- |
| `AnchorOrbit` | camera orbits around a placement anchor at a distance |
| `AnchorAtScreen` | keeps the placement anchor at an authored screen position |
| `FixedWorldPosition` | locks the camera to an explicit world location |

![[assets/images/Pasted image 20260512144512.png]]

`AnchorOrbit` is the usual starting point. Set the Placement Anchor to the
main target, tune `Distance`, then adjust `LocalCameraDirection`. Use
`AnchorAtScreen` for over-the-shoulder framing where the subject's position in
the frame matters more than the orbit angle.

Placement zones are only consumed by `AnchorAtScreen`. Enable them when you
want Cinemachine-style dead and soft zones: the camera holds while the anchor
stays inside the dead zone, eases back toward the edge when it leaves, and
hard-clamps to the soft zone.

## 6. Set Aim

Aim controls camera rotation.

| Mode | Use it for |
| --- | --- |
| `LookAtAnchor` | rotate so the Aim Anchor lands at `Aim.ScreenPosition` |
| `NoOp` | leave rotation as identity plus Shot roll |

![[assets/images/Pasted image 20260512144545.png]]

Most cinematic shots use `LookAtAnchor`. Pick the target to look at, then
drag the cyan Aim handle to compose the subject on screen. Aim zones work like
Placement zones but affect rotation rather than camera translation.

Use Shot `Roll` for a tilted composition. The solver keeps the authored
screen positions, and the Shot Editor can save roll from Inspect (called
Free in older screenshots).

![[assets/images/Pasted image 20260512144556.png]]

## 7. Set Lens and Focus

Lens decides field of view.

| FOV mode | Use it for |
| --- | --- |
| Manual | fixed FOV authored on the Shot |
| Bounds fit | solve FOV from target bounds and viewport fill |

Bounds-fit mode is useful for close-ups and two-shots where the target size
should stay readable as actors move. Keep the target bounds tight enough to
describe the visible subject.

![[assets/images/Pasted image 20260512144621.png]]

Focus can be manual, follow the Placement Anchor, follow the Aim Anchor, or
follow a custom anchor. Focus distance is camera-space depth, matching what
the CineCamera depth-of-field pipeline expects.

![[assets/images/Pasted image 20260512144629.png]]

## 8. Insert the wide shot

In **Sequence**, set the duration to three seconds. Check the playhead and click **Add at Playhead**. This replaces any Camera Cuts in that interval. You can also drag the button to the timeline. Confirm the new activation and its cut line up.

Right-click the instance track and choose **Bind Subjects**. Verify that both subjects refer to their sequence bindings. Use **Open in Shot Editor** to return to this clip.

## 9. Cut to a close-up

Move to the first frame after the wide shot. From the wide clip's **Sequence** page choose **Duplicate At Playhead**. Open the copy, choose **Edit → Subjects → Quick Frame...** and select a close-up. Check the primary subject and adjust the Aim anchor. Verify that the cut now switches to the new output. Use **Set Camera Cut** if you need to restore coverage for the displayed range.

Each instance has its own framing. Overlapping activations alone do not create a blend. To animate a push-in within one shot, add a **Camera Parameters** track for the distance and key it on the same instance.

## 10. Preview and debug

Lock the viewport to Camera Cuts and scrub across the edit. Check that the wide shot follows both actors and that the close-up keeps its subject framed.

Inside the Shot Editor, enable HUD from the viewport **Tools** control when you
need to inspect the preview camera pose, aspect ratio, or focus readout. Enable
Guides when you need to compare authoring handles and screen zones against the
solved image. These toggles affect the editor preview viewport; the runtime /
Sequencer overlay below is still controlled by console variables.

Useful debug tools:

```text
CCS.Debug.Viewport.ShotZones 1
CCS.Debug.Panel 1
showdebug camera
```

`CCS.Debug.Viewport.ShotZones 1` draws the active Shot's dead and soft zones
in PIE, Game, and Sequencer-scrub viewports. It is independent from the 3D
viewport debug master switch.

![[assets/images/Pasted image 20260512145241.png]]

## 11. Use Preset Shots

The plugin's content folder `/Content/ComposableCameraSystem/CameraPresets/Preset_Shots` contains several two-person dialogue shots such as `CameraShot_OTS_Close_R` and `CameraShot_OTS_MediumClose_L`. Each type of shot has two versions, viewing from the left and right shoulder indicated by the postfix `_L` or `_R`.

Drag `CameraShot_OTS_Medium_L` onto the sequence at the playhead, bind both subjects, then insert `CameraShot_OTS_Close_R` at the next cut. Check the shoulder and focus target in each view. To try another framing while keeping the actors, apply a preset in **Presets**.

## Common pitfalls

- **The camera never appears.** Verify that the draft was inserted and the Camera Cut points at its managed output during the activation. Use **Repair Managed Output** if the output was deleted.
- **The subject is missing.** Inspect **Bind Subjects** and confirm the selected Spawnable is active at the current frame. A preset's preview mesh only appears in the editor.
- **The original asset did not change.** Shots are copied into instances. Save the new composition as a preset to reuse it.
- **The camera jumps when a subject moves.** Tune the dead and soft zones or try `AnchorAtScreen` to hold a screen position.

## Where next

- [Debugging](../reference/debugging/debug-panel.md#shot-zone-overlay-fcomposablecamerashotzoneoverlay) -
  Shot zone overlay details.
- [Node Catalog: CompositionFramingNode](../reference/nodes.md#compositionframingnode) -
  runtime node reference.
- [C++ API: FComposableCameraShot](../reference/api/structs/FComposableCameraShot.md) -
  Shot data model.
- [C++ API: UMovieSceneComposableCameraInstanceSection](../reference/api/uobjects-other/UMovieSceneComposableCameraInstanceSection.md) -
  Sequencer section behavior.
