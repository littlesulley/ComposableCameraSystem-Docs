# Tutorial: Follow Camera

Build a third-person camera that follows a character, orbits with the right stick, and pulls in when a wall gets in the way. Keep the rig in one `UComposableCameraTypeAsset` and activate it from Blueprint.

Connect the white execution pins in this order.

```
Start
  → ControlRotateNode        right-stick yaw + pitch input
  → RotationConstraints      pitch clamp
  → ReceivePivotActorNode    reads FollowTarget, publishes PivotPosition
  → PivotOffsetNode          shoulder-height lift
  → PivotDampingNode         smooths pivot snaps (optional but recommended)
  → CameraOffsetNode         pushes the camera behind the pivot
  → CollisionPushNode        trace + self-collision pushback
  → FieldOfViewNode          author FOV
  → Output
```

Find the settings for each node in the [Node Catalog](../reference/nodes.md).

![[assets/images/Pasted image 20260419210534.png]]

Use this earlier graph for the wiring. Its **Default Preserve Camera Pose** is unchecked. Leave yours enabled for the [camera switch example](#try-a-sprint-camera).

## 1. Create the type asset

Content Browser → right-click → **Composable Camera System → Composable Camera Type**. Name it `CT_ThirdPersonFollow`. Double-click to open the graph editor.

![[assets/images/Pasted image 20260417092149.png]]

Use the green **Start** and red **Output** nodes for this chain. Leave **BeginPlay** unconnected.

![[assets/images/PixPin_2026-04-17_09-22-21.png]]

## 2. Declare a `FollowTarget` variable

Use an **exposed variable** to pass the target actor in when you activate the camera. For a pawn-only camera, you can set the actor-source fields on `ControlRotate`, `ReceivePivotActor` and `CollisionPush` to **Controller Controlled Pawn** instead.

1. Open the **Exposed Variables** panel (right side of the editor).
2. Click **+ Add**.
3. Set **Name** to `FollowTarget` and **Variable Type** to **Actor**. Leave **Reset Every Frame** off.

Right-click the canvas and choose **Variables → Get → Exposed → FollowTarget**. Add a getter wherever you need the actor. If an input is hidden, select its node and enable **As Pin** in Details.

![[assets/images/Pasted image 20260417092546.png]]

## 3. Stick-driven orbit

Connect **Start** to **Control Rotate**. Wire `FollowTarget` into **Rotation Input Actor**. This example assumes that the character owns the Enhanced Input component.

- `RotationInputActorSource` — leave at `ExplicitActor` for this tutorial, or switch to `ControllerControlledPawn` if the possessed pawn owns the Enhanced Input component.
- `RotateAction` — your `IA_Look` asset (or whatever you use for right-stick look input). This must be an `UInputAction` with `Axis2D` value type.
- `HorizontalSpeed` / `VerticalSpeed` — `1` / `1` are reasonable starting values.
- `HorizontalDamping` = `(0.05, 0.1)` — a short acceleration, slightly longer deceleration.
- `VerticalDamping` = `(0.05, 0.1)`.
- `bInvertPitch` — toggle to taste.

Make sure the player's active input mapping context maps the right stick to the same **Rotate Action**. Leave **Scale By Delta Time** on for stick input.

Now drop a **RotationConstraints** node after it. Set `PitchRange` to `(-40, 40)` so the player can't look straight up or down into the floor.

![[assets/images/Pasted image 20260419210641.png]]

## 4. The pivot chain

After **Rotation Constraints**, add three nodes. Connect their white execution pins and the yellow **Pivot Position** data pins.

1. **Receive Pivot Actor** — set **Pivot Actor Source** to **Explicit Actor** and wire `FollowTarget` into **Pivot Actor**.
2. **Pivot Offset** — keep **Pivot Offset Type** at **World Space** and set **Pivot Offset** to `(0, 0, 80)` for shoulder height. Connect **Pivot Position** from **Receive Pivot Actor**.
3. **Pivot Damping** — connect **Pivot Position** from **Pivot Offset**. Choose **IIR** for **Upward Interpolator** and **Downward Interpolator**. Try `Speed = 10` with **Use Fixed Step** on. Leave the other four directions empty to follow horizontal movement immediately. Set **State Key** to `Follow`.

![[assets/images/Pasted image 20260419210725.png]]

## 5. Camera offset

Add **Camera Offset** after **Pivot Damping** and connect **Pivot Position** between them. Set **Camera Offset** to `(-400, 50, 20)`. This puts the camera 4 m back, 50 cm right and 20 cm above the damped pivot in the frame set by the orbit controls.

![[assets/images/Pasted image 20260419210741.png]]

## 6. Collision

Add **Collision Push** and wire `FollowTarget` into **Pivot Actor**. Leave **Pivot Actor Source** at **Explicit Actor**. This node calculates its own trace origin from the actor and **Pivot Z Offset**. It uses the camera position from **Camera Offset** as the desired endpoint.

- Enable **Trace Use Sphere** and start with **Trace Sphere Radius** and **Self Sphere Radius** at `12` cm.
- Choose a **Trace Collision Channel** that walls block, such as **Camera**. Choose a **Self Collision Channel** for the check around the camera. The screenshot uses a project-specific `SelfCamera` channel.
- Choose **IIR** for **Push Interpolator** and **Pull Interpolator**. Try `Speed = 10` on both. Lower the pull speed for a slower return after the wall clears.

![[assets/images/Pasted image 20260417093402.png]]

## 7. Author FOV

Add **Field of View** and set `FieldOfView = 70`. Connect the last white execution pin to **Output**.

## 8. Save and build

Click **Build** and check **Build Messages**. Trace the white wire from **Start** through all eight nodes to **Output**, then check the yellow pivot wires. Save with `Ctrl+S`.

## 9. Activate from Blueprint

Open your character Blueprint. On `BeginPlay`:

1. Right-click → search **Activate Camera**. Place the node.
2. Set **Camera Type Asset** to `CT_ThirdPersonFollow`. Right-click the node and choose **Add Override Pin → FollowTarget**.
3. Wire the character's `Self` into `Follow Target`, and `Player Index` = `0`.
4. Connect the exec pin from `BeginPlay`.

![[assets/images/Pasted image 20260417103122.png]]

The screenshot shows the **Follow Target** connection on an earlier example asset. Leave **Transition Override** and **Activation Params** at their defaults.

Compile and play. Test the right stick, then walk near a wall to check that the camera pulls in.

## Try a sprint camera

Duplicate the asset as `CT_Sprint` and widen its field of view. Keep **State Key** set to `Follow` on both **Pivot Damping** nodes. Activate `CT_Sprint` with the same `FollowTarget` while walking up steps. The vertical lag should continue through the switch. Set the new node's key to `None` and repeat to see the difference. See [Preserving pivot motion](../user-guide/transitions-and-blending.md#preserving-pivot-motion) for the matching rules.

## Tuning notes

A few things to nudge once you see it running:

- **Camera keeps turning after stick release** — reduce `HorizontalDamping.Y` (deceleration time) on `ControlRotateNode`.
- **Camera clips through thin walls** — check that the wall blocks the selected trace channel and try increasing `SelfSphereRadius`.
- **Pitch stops too soon** — widen `PitchRange` on **Rotation Constraints**.
- **Camera bobs on steps** — lower the upward and downward IIR speeds for more smoothing. Increase them if the camera takes too long to catch up.

## Where next

- [Transitions & Blending](../user-guide/transitions-and-blending.md) — author an `EnterTransition` on `CT_ThirdPersonFollow` so activation blends in rather than snaps.
- [Modifiers](../user-guide/concepts/modifiers.md) — add a sprint-FOV-bump modifier that targets `FieldOfViewNode` on this camera's tag set.
- [Cutscene Context](cutscene-context.md) — the next tutorial, which pushes a cutscene over this camera and blends back to it cleanly.
