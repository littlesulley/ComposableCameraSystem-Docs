# Authoring Camera Types

A **camera type asset** (`UComposableCameraTypeAsset`) holds the graph, exposed parameters, camera variables, and default transitions. At activation, a gameplay camera instance (`UComposableCameraInstance`) runs the graph with its own evaluator and runtime values.

## Creating the asset

In the Content Browser, choose **Add → Composable Camera System → Composable Camera Type**. The tutorials use names such as `CT_ThirdPersonFollow`. The [shipped presets](../reference/camera-presets.md) include `Camera_BasicThirdPerson`.

![[assets/images/Pasted image 20260416222549.png]]

Double-click the asset to open the camera type editor. Wire the per-frame chain from **Start** to **Output**. The amber **BeginPlay** below Start is for optional calculations that run once before the first tick. See [The two exec chains](graph-editor.md#the-two-exec-chains).

![[assets/images/Pasted image 20260416222625.png]]

The screenshots show an earlier editor with a single **Camera Tag**. Use **Camera Tags** in the current asset Details panel.

## Placing nodes

Right-click on the empty canvas to open the context menu. Under **Camera Nodes** you'll find every non-abstract `UComposableCameraCameraNodeBase` subclass the engine knows about — built-in nodes like `ReceivePivotActor`, `PivotOffset`, `CameraOffset`, `LookAt`, `FieldOfView`, plus any Blueprint-authored nodes in the project.

The node catalog in [Reference → Nodes](../reference/nodes.md) describes each one. For a first third-person rig, a reasonable composition is:

```
Start
  → ControlRotateNode          orbits the camera with player input
  → ReceivePivotActorNode      reads the follow target and publishes its position
  → PivotOffsetNode            lifts the pivot to shoulder height
  → CameraOffsetNode           offsets the camera behind and to the side
  → CollisionPushNode          pushes in on wall collisions
  → FieldOfViewNode            sets FOV in degrees
Output
```

Drop nodes in roughly the order above and drag the exec pin from Start → first node → next → … → Output. The exec wire is the per-frame execution chain; each node reads the pose produced by its predecessor and writes a modified pose forward.
![[assets/images/Pasted image 20260419205845.png]]

For pawn-centric gameplay cameras, actor inputs on nodes such as `ReceivePivotActor`, `ControlRotate`, `PivotOffset`, and `CollisionPush` can be sourced directly from the controller-controlled pawn. Use explicit actor pins or exposed variables when the camera should follow a non-possessed actor, run in Sequencer, or be reused outside a player-controller context. See [Actor Input Sources](../reference/actor-input-sources.md).

!!! tip "Exec order matters"
    Nodes run in strict exec-wire order. For example, a `LookAtNode` that runs before `CollisionPushNode` makes the camera face the target *before* being pushed by a wall; reversing the order makes the camera face the target *after* being pushed. Neither is wrong — they give different feels. If a node's behavior surprises you, the first thing to check is where it sits on the exec chain.

!!! tip "Orbit before damping"
    For an orbit camera, put Control Rotate before Pivot Damping so damping uses the current frame's camera axes.

## Data pins vs exec pins

Use exec pins for order and data pins for values.

**Exec pins** (the white triangles at top-left and top-right) define the execution order. Each node has at most one exec-in and one exec-out. The chain stays linear, even when a [Conditional Sub-Graph](#choose-a-sub-graph-with-a-bool) chooses which child to run.

**Data pins** (the coloured circles on the sides) are how nodes pass typed values to each other. An output data pin on one node can wire into an input data pin on another; the input reads whatever the source wrote this frame. Common patterns:

- `ReceivePivotActorNode` has an output pin `PivotPosition` (Vector3D). Wire it into the `PivotPosition` input on `PivotOffsetNode`, and the offset node acts on the pivot the receive node just published.
- `ControlRotateNode` publishes `CameraRotationInput` (Vector2D), the yaw and pitch changes applied this frame.

Data pins need compatible types. For Float and Double, insert a [Math conversion node](../reference/nodes.md#float-and-double-conversion). Struct pins must use the same USTRUCT, and Object pins follow inheritance rules. When a wire is rejected, hover for the reason.

## Exposing parameters

Expose inputs that vary by activation. For example, exposing **Pivot Actor** lets several characters reuse the same third-person rig.

1. Right-click an input pin on a camera-chain node.
2. Select **Expose as Camera Parameter**.

![[assets/images/Pasted image 20260416222938.png]]![[assets/images/Pasted image 20260416223028.png]]

The editor removes any existing wire, marks the pin grey with an `(Exposed)` suffix and adds an entry under **Exposed Parameters** in the asset's Details panel. Use **Unexpose Parameter** to wire that input again.

![[assets/images/Pasted image 20260419210156.png]]

The exposed parameter inherits its display name, tooltip and `bRequired` flag from the pin declaration on first exposure. You can edit all three in Details without changing the node.

!!! warning "Renaming a parameter changes its lookup key"
    For a label change, edit **Display Name** in Details. To change the key, right-click the exposed pin and choose **Rename Exposed Parameter...**. Check the resulting name because the editor adds a suffix to resolve collisions with variables or other parameters. Recheck Blueprint connections, DataTable overrides and any parent sub-graphs that used the old key.

For a normal camera activation, callers supply exposed parameters once. A [sub-graph](#reuse-a-sub-graph) can also receive values from its parent on each tick.

## Camera-level variables

Use variables to keep state across frames or share a value among nodes. Both kinds are available in the Details panel.

- **Internal Variables** start with the typed **Initial Value** in Details. Enable **Reset Every Frame** to restore the initial value each frame. Leave it off to carry state forward.
- **Exposed Variables** additionally let callers override that initial value at activation. Parameters and variables share a namespace, so give each a unique name.

Both read and write from the graph through dedicated **Get** and **Set** variable nodes. Right-click the canvas → **Variables → Get → Internal → {var}** (or Exposed / Set). Get nodes are pure data conduits — no exec pins; wire their output into a camera node's input. Set nodes have an exec pair — splice them into the Start→…→Output chain at the point where the write should happen, and wire a source value into the Set's input pin.

![[assets/images/Pasted image 20260416223311.png]]

The yellow highlights pair an exposed variable with its Get node. The blue highlights pair an internal variable with its Set node.

Use a wire when a downstream node needs a value computed earlier on the same chain. To read last frame's result, use a persistent variable and read it before the next Set.

!!! tip "When to expose vs keep internal"
    Keep local state internal. Expose a variable when a caller needs to supply its initial value. A [Sub-Graph (Camera Prefab)](#reuse-a-sub-graph) can also return an exposed variable to its parent.

## Reuse a sub-graph

Use **Sub-Graph (Camera Prefab)** to share a stretch of a rig across camera types. The child receives the current pose, evaluates its own chain and passes the result to the next parent node. Each placement keeps its own runtime state.

For example, to reuse a damped pivot in a follow camera and an aim camera, build it once.

1. Create a Camera Type Asset for the child. Wire **Start → Receive Pivot Actor → Pivot Damping → Output** and connect the two **Pivot Position** data pins. Set **Pivot Actor Source** to **Explicit Actor** and expose **Pivot Actor** for the parent to supply.
2. Right-click the damping node's **Pivot Position** output and choose **Promote to Exposed Variable**. Name the variable `DampedPivot` in Details. Insert the new **Set** node into the exec chain immediately after damping, before Output. Save the child.
3. In each parent, add **Camera Nodes → Composition → Sub-Graph (Camera Prefab)** to the Start chain. Assign the child in **Sub Graph Asset**. Exposed parameters and variables appear as typed inputs. A variable written by a **Set** on either child chain also appears as an output.
4. Supply the target, then wire the child's `DampedPivot` output to **Camera Offset → Pivot Position** downstream. Build the parent. Double-click the sub-graph node or choose **Open Sub-Graph Asset** to edit the child. Reopen the parent to refresh pins after changing the child's interface.

Static defaults seed persistent child variables on initialization or reset. A wire from a per-frame source can overwrite that value each tick, so leave the input unwired when the child owns the running value.

The node also accepts a Patch Type Asset. Child nodes still have to work in the parent's evaluation context, including any Patch or Sequencer restrictions. A child can appear in several places. Build rejects references back to an ancestor and nesting deeper than eight levels, including paths through Mixing Camera nodes.

## Choose a sub-graph with a Bool

Use **Conditional Sub-Graph** to switch part of a running camera. For example, tighten the field of view while a target exists and keep the original view when the target disappears.

1. Create a child Camera Type with **Start → Field Of View → Output**. Set the field of view to 60 degrees, build and save.
2. In the parent, add **Camera Nodes → Composition → Conditional Sub-Graph**. Wire **Start → Field Of View → Math: Is Valid Actor → Conditional Sub-Graph → Output**. Set the parent's field of view to 90 degrees.
3. [Expose](#exposing-parameters) **Actor** on **Math: Is Valid Actor** so the caller can supply a target at activation. Wire **Result** to **Condition**. For a fixed choice, leave **Condition** unwired and set its default (initially false).
4. Select the conditional node. In Details, assign the child to **True Sub-Graph**. Leave **False Sub-Graph** empty. Build the parent. With a valid target, the child sets the FOV to 60 degrees. When the target disappears, the empty branch passes the incoming pose through with its 90-degree FOV.

To give each branch its own settings, expose the child's FOV with `Zoom` as both the parameter key and display name. Save the child, reopen the parent and assign the same asset to both slots. Set **True - Zoom** (`True_Zoom`) and **False - Zoom** (`False_Zoom`) independently. Exposed parameters and variables use these prefixes. Each branch keeps its variable writes local, so only the selected pose continues down the parent chain.

Both assigned children initialize when the parent starts, including their BeginPlay calculations. Only the selected child ticks. Switching stops the outgoing child's evaluation and releases its reversible effects. Switching back resumes its saved state. The switch itself applies no blend.

## Typical compositions

Beyond the third-person rig above, a handful of common shapes:

**Top-down / strategy camera:**
```
ReceivePivotActor (player unit centroid)
  → PivotDamping    smooth pivot changes
  → CameraOffset    fixed offset above and behind
  → OrthographicNode  switches to orthographic, authors width
  → FieldOfView     (harmlessly no-op under ortho, but keeps pose consistent)
```

**Spline / rail camera:**
```
SplineNode        places the camera on a rail
  → LookAtNode (hard)  lock orientation to target
  → FieldOfView
```
This uses `SplineNode`'s built-in spline backend — see the [Node Catalog](../reference/nodes.md) for which spline types it supports (Hermite, Bezier, Catmull-Rom, or the engine's `USplineComponent`).

**Cinematic level sequence camera:**

For level-sequence-driven cinematics, use the [Play Cutscene Sequence](../tutorials/level-sequence-camera.md) Blueprint node instead of authoring a camera type asset. It handles context pushing, LS playback, CameraCut-driven camera switching, and cleanup in a single call — no manual camera composition needed.

**Aim / zoom camera** (typically activated on a context push during ADS):
```
ControlRotateNode (slower input rate — use a modifier on top)
  → ReceivePivotActor
  → PivotOffset (tighter shoulder)
  → CameraOffset (shorter boom)
  → FieldOfView (zoomed)
```

The aim camera is typically pushed onto a `Aim` context (see [Context Stack](concepts/context-stack.md)) so releasing ADS pops back to whatever gameplay camera was running. Add a short inertialized transition as its `EnterTransition` for a natural "snap in, snap out" feel.

## Setting the default transition

Click the empty canvas and find **Transition** in Details. Set **Enter Transition** for blends into this camera and **Exit Transition** for blends away from it. If neither a caller override nor a transition table rule supplies the blend, the source's exit takes precedence over the target's enter. See [Transitions & Blending](transitions-and-blending.md).
![[assets/images/Pasted image 20260416223540.png]]
## Runtime Previewer

When the asset is running in PIE, open **Window -> Runtime Previewer** from the Camera Type Asset editor to inspect the live pawn/camera relationship in a docked preview viewport. The tab uses the same toolbar **Debug** picker as graph debug overlays, so bind a matching runtime camera instance first.

The previewer keeps the controlled pawn near the origin and mirrors its skeletal pose when possible. It draws the runtime camera marker, frustum, movement arrow, FOV, context name and active-camera state relative to the pawn. Drag to move the observer camera independently of PIE. Click the magnifying glass (**Frame preview subject**) to recenter the view.

![[assets/images/Pasted image 20260603154513.png]]

## Tune a running camera with Live Edit

1. Start PIE, activate the camera and select it in **Debug**. Choose **Live Edit** on the asset toolbar.
2. Select a node in the **Node Chain** to adjust its **Runtime Parameters**. The chain follows the wired Start path. Use **Open Asset** to change the wiring.
3. Press `D` or click **Mute Node** to try bypassing a node without reactivating the camera. Unmuting resets its state, including any interpolation in progress.
4. Choose **Reset Trial** to restore the current graph and modifier inputs. To keep edited defaults and mute states, choose **Apply to Asset**, then save the asset. Applying leaves the trial active. Reset it to check the saved result with the usual drivers.

Apply or reset pending edits before changing cameras. If PIE ends first, the panel becomes read-only and pending defaults remain available to apply.

## Saving and building

Click **Build** to validate the graph and inspect **Build Messages**. Click a node-specific message to focus the problem. Use `Ctrl+S` to save. Resolve errors before using the asset at runtime.

Once the asset compiles cleanly, it's ready to be referenced from a K2 `Activate Camera` node, a DataTable row, or C++ — see [Blueprint API](blueprint-api.md) for the activation side.
