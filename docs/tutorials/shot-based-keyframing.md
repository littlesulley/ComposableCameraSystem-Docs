---
title: Shot-Based Keyframing in Sequencer
---

# Tutorial: Shot-Based Keyframing in Sequencer

A Shot tells the camera whom to frame, where to sit, where to aim, and how to
set the lens and focus. Sequencer decides when the Shot is active. The
Composition Solver updates the pose as the subjects move.

![[assets/images/Pasted image 20260613232702.png]]

Use Shots for close-ups, two-shots, or over-the-shoulder framing that should
hold as subjects move or change between sequences.

## What we're building

Create a wide two-shot and a close-up on one Composable Camera Shot Track.
Both Shots solve during the overlap, and the incoming section's
`EnterTransition` blends the poses. View the result through a standard
Camera Cut targeting the Shot Actor.

## Prerequisites

- A project with CCS enabled and `AComposableCameraPlayerCameraManager` in use.
- A Level Sequence with at least one animated subject.
- Familiarity with [Level Sequence Integration](level-sequence-camera.md) and
  [CCS Camera in Sequencer](level-sequence-authoring.md).

## 1. Add the Shot Actor

Open the Level Sequence and add **Composable Camera Level Sequence Shot
Actor** as either a Spawnable or a Possessable.

![[assets/images/Pasted image 20260512143709.png]]

The Shot Actor creates its own camera type with a `CompositionFramingNode`.
You can add Shot Sections as soon as the actor is in the sequence.

Set the Camera Cut section to the Shot Actor. The Shot Track supplies framing,
and the Camera Cut selects the CineCamera that shows it.

![[assets/images/Pasted image 20260512143820.png]]

For Spawnable Shot Actors, run **Tools -> Composable Camera System -> Key
Spawn Tracks From Camera Cuts** after editing Camera Cut timing. The command
keys the actor's Spawn Track from the Camera Cut ranges, so the Shot Actor is
alive only when the sequence cuts to it and its Level Sequence component is
evaluating.

![[assets/images/Pasted image 20260512143812.png]]

The binding, Camera Cut, and Spawn track should now look like this.

![[assets/images/Pasted image 20260512143845.png]]

## 2. Add a Shot Track

In Sequencer, click the **+ button** on the track to create a **Composable Camera Shot Track**. The track is binding-scoped, not root-level, so it only
appears under `AComposableCameraLevelSequenceActor` and subclasses.

![[assets/images/Pasted image 20260512144009.png]]

Click the track's **+ Section** button to create an inline Shot Section at the
playhead. Inline sections are best for one-off framing. If you want reusable
framing presets, create a `UComposableCameraShotAsset` and drag it onto the
Shot Actor binding; the new section uses `AssetReference` mode and points at
that asset.

![[assets/images/Pasted image 20260512144038.png]]

## 3. Open the Shot Editor

Right-click the Shot Section and choose **Edit Shot...**.

The Shot Editor edits the active Shot source:

| Section source | Edited object |
| --- | --- |
| `Inline` | the section's embedded `InlineShot` value |
| `AssetReference` | the section's local `ShotOverrides` copy, seeded from the referenced `UComposableCameraShotAsset` |

![[assets/images/Pasted image 20260512144114.png]]

Picking a Shot Asset copies its data into the section. Edits in Sequencer
stay in that local copy.

The screenshot below shows the older Shot Editor with **Drag**, **Free**,
**Lock**, and the **Quick** strip. The current editor calls the two working
modes **Compose** and **Inspect**.

![[assets/images/Pasted image 20260613232744.png]]

In the current editor, use **Compose** (`1`) to move framing handles and
**Inspect** (`2`) to navigate the preview camera. Use **Edit** for common
settings and **Advanced** for the full details. The **Shots** menu switches
between Shot Sections in the active Level Sequence.

In the floating **Tools** menu, **HUD** shows diagnostics and **Guides**
shows the framing overlays. In **Inspect**, **Reset** returns the preview
camera to the solved pose.

After moving the camera in **Inspect**, switch to **Compose** to see
**Save**, **Discard**, or **Stay**. Save solves the current view back into
the relevant Shot fields. Discard returns to the authored pose, and Stay
keeps you in Inspect. If the editor can't solve the view, the status bar
explains what needs attention.

## 4. Author targets

Add one or more targets in the Shot's **Targets** array. Each target contains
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
and Sequencer playback ignore them; use Section target binding overrides for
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

## 8. Bind targets for Sequencer

If the Shot references actors that are not stable level actors, use the Shot
Section's right-click menu:

**Bind Target Actors -> Target N -> Sequencer binding**

![[assets/images/Pasted image 20260512144652.png]]

The section resolves the actor from its own binding at playback time.
Use this for Spawnables or to share the same Shot Asset across sequences
with different subjects.

## 9. Blend between Shots

Create a second Shot Section on another row and make the two sections overlap
in time. The overlap band is the transition window.

![[assets/images/Pasted image 20260512144730.png]]

On the incoming section, right-click and choose **Set Enter Transition**. Pick
a `UComposableCameraTransitionDataAsset`.

![[assets/images/Pasted image 20260512144742.png]]

The overlap duration controls the transition duration. The transition asset's
own `TransitionTime` is ignored in this path; the asset contributes the blend
curve and pose blend behavior. A null `EnterTransition` is a hard cut.

For the first section in a sequence, `EnterTransition` has no effect because
there is no previous Shot to blend from.

## 10. Preview and debug

Scrub the sequence with the Camera Cut viewing the Shot Actor. The Shot Editor
preview and the Sequencer viewport should agree on framing.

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

First, create two Shot Sections and make them overlap.

![[assets/images/Pasted image 20260512145628.png]]

Then, right click each, select **Source = Asset Reference** and **Shot Asset Ref = CameraShot_OTS_Close_R/CameraShot_OTS_Medium_L**. You can optionally override the parameters inside the asset.

![[assets/images/Pasted image 20260512145704.png]]

Next, right click each Shot Section and assign target actors to each binding.

![[assets/images/Pasted image 20260512145859.png]]

Right click the second shot and select a transition for it.

![[assets/images/Pasted image 20260512145944.png]]

Play the sequence to check the framing and the blend.

![[assets/images/shotsection 1.gif]]

## Common pitfalls

- **The Shot Track menu is missing.** Select the Shot Actor binding row. The
  track is not a root-level track.
- **The viewport stays at the default pose.** Make sure a Camera Cut section
  targets the Shot Actor and overlaps the Shot Section.
- **AssetReference edits do not update the source Shot Asset.** This is
  expected. Asset-backed sections snapshot the asset into `ShotOverrides` so
  Sequencer edits stay local to the section. Change the Shot Asset directly
  when you want future sections to inherit new defaults.
- **Spawnable targets resolve to null.** Bind them through **Bind Target
  Actors** on the Shot Section.
- **Overlap does not blend.** Set `EnterTransition` on the incoming section.
  Without a transition asset, the overlap behaves as a hard cut.
- **The camera jumps when a target leaves the frame.** Enable and tune dead
  and soft zones, or use `AnchorAtScreen` for Placement when the screen
  position itself is the invariant.

## Where next

- [Debugging](../reference/debugging/debug-panel.md#shot-zone-overlay-fcomposablecamerashotzoneoverlay) -
  Shot zone overlay details.
- [Node Catalog: CompositionFramingNode](../reference/nodes.md#compositionframingnode) -
  runtime node reference.
- [C++ API: FComposableCameraShot](../reference/api/structs/FComposableCameraShot.md) -
  Shot data model.
- [C++ API: UMovieSceneComposableCameraInstanceSection](../reference/api/uobjects-other/UMovieSceneComposableCameraInstanceSection.md) -
  Sequencer section behavior.
