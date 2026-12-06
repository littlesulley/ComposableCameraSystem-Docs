# Authoring Camera Types

A **camera type asset** (`UComposableCameraTypeAsset`) holds the graph, exposed parameters, camera variables, and default transitions. At runtime, the plugin creates an `AComposableCameraCameraBase` and configures it from the asset.

## Creating the asset

In the Content Browser, right-click → **Composable Camera System → Camera Type Asset** (or use **Add → Composable Camera System → Camera Type Asset**). Name it with a consistent prefix so assets are easy to find — the conventions in the shipped content use `CT_` for *Camera Type* (e.g. `CT_ThirdPersonFollow`, `CT_OrbitAim`, `CT_TopDown`).
![[assets/images/Pasted image 20260416222549.png]]

Double-click the new asset to open the camera type editor. You'll see an empty graph with two sentinel nodes pre-placed: a **Start** node and an **Output** node. The Start node has no inputs; the Output node has a single exec input and represents the pose handed back to the director at the end of the frame. Every camera's per-frame execution chain begins at Start and ends at Output.
![[assets/images/Pasted image 20260416222625.png]]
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

!!! warning "Control Rotation node always places first"
	 The Control Rotation should almost always be placed before any other position-altering nodes, e.g., the Pivot Damping node. 

## Data pins vs exec pins

Every node has two kinds of pins.

**Exec pins** (the white triangles at top-left and top-right) define the execution order. Each node has at most one exec-in and one exec-out, and the chain is strictly linear — no branching, no loops.

**Data pins** (the coloured circles on the sides) are how nodes pass typed values to each other. An output data pin on one node can wire into an input data pin on another; the input reads whatever the source wrote this frame. Common patterns:

- `ReceivePivotActorNode` has an output pin `PivotPosition` (Vector3D). Wire it into the `PivotPosition` input on `PivotOffsetNode`, and the offset node acts on the pivot the receive node just published.
- `ControlRotateNode` has outputs like `Yaw` and `Pitch` (Float). Wire them into other nodes that need to know the current orbit rotation.

Data pins need compatible types. For Float and Double, insert a [Math conversion node](../reference/nodes.md#float-and-double-conversion). Struct pins must use the same USTRUCT, and Object pins follow inheritance rules. When a wire is rejected, hover for the reason.

## Exposing parameters

Expose inputs that vary by activation. For example, exposing `FollowTarget` lets several characters reuse the same third-person rig.

To expose an input pin:

1. Right-click the pin.
2. Select **Expose as Camera Parameter**.
![[assets/images/Pasted image 20260416222938.png]]![[assets/images/Pasted image 20260416223028.png]]
Three things happen:

- Any existing wire to the pin is removed (exposing and wiring are mutually exclusive — a pin is either driven by a wire, exposed to callers, or left at its authored default).
- A new entry appears in the type asset's **Exposed Parameters** list (visible in the Details panel when no node is selected).
- The pin renders in grey with an `(Exposed)` suffix, marking it as no longer wireable.
![[assets/images/Pasted image 20260419210156.png]]
The exposed parameter inherits its display name, tooltip, and `bRequired` flag from the C++ pin declaration on first exposure — from that point on, per-asset values are the source of truth. You can edit display name, tooltip, and required-ness in the Details panel without touching the underlying node.
![[assets/images/Pasted image 20260416223311.png]]
!!! warning "Parameter names are identity"
    `ParameterName` is the lookup key every consumer uses: K2 node pins, DataTable rows, parameter blocks, the row editor's orphan detection. Renaming a parameter via the Details panel is deliberately forbidden — if you need a different name, unexpose the pin and re-expose under the new name. Every caller that referenced the old name will then surface as a broken pin or an orphan entry, which is exactly what you want (silent name drift is worse than a visible break).

Exposed parameters are **one-shot inputs**: the caller's value is applied once at camera activation and persists unchanged for the camera's lifetime.

## Camera-level variables

Use variables to keep state across frames or share a value among nodes. Both kinds are available in the Details panel.

- **Internal Variables** — the caller cannot touch them. Initial value comes from the `InitialValueString` you type in. Reset every frame by ticking `bResetEveryFrame`, or persist across frames by leaving it off.
- **Exposed Variables** — the caller *may* override the initial value at activation, through the same parameter-block keyspace as exposed parameters. If the caller omits the value, `InitialValueString` is still the fallback.

Both read and write from the graph through dedicated **Get** and **Set** variable nodes. Right-click the canvas → **Variables → Get → Internal → {var}** (or Exposed / Set). Get nodes are pure data conduits — no exec pins; wire their output into a camera node's input. Set nodes have an exec pair — splice them into the Start→…→Output chain at the point where the write should happen, and wire a source value into the Set's input pin.

The practical difference between "wire a pin" and "Set a variable" is **persistence**. A wired pin is evaluated fresh every frame and discarded; a variable persists until overwritten (or until the camera is destroyed). A damping node that wants to blend from "last frame's smoothed value" to "this frame's raw value" needs a variable — a wire can't carry frame-to-frame state.

!!! tip "When to expose vs keep internal"
    A variable should be **exposed** only if callers have a reason to seed different initial values on different activations. If a variable's initial value is a property of the camera type itself (e.g. an internal "smoothed yaw accumulator" that always starts at the character's yaw), keep it **internal** — exposing it pollutes the K2 node's parameter list for no benefit.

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
ReceivePivotActor
  → PivotOffset (tighter shoulder)
  → CameraOffset (shorter boom)
  → ControlRotateNode (slower input rate — use a modifier on top)
  → FieldOfView (zoomed)
```

The aim camera is typically pushed onto a `Aim` context (see [Context Stack](concepts/context-stack.md)) so releasing ADS pops back to whatever gameplay camera was running. Add a short inertialized transition as its `EnterTransition` for a natural "snap in, snap out" feel.

## Setting the default transition

Open the type asset, select the empty canvas (so the Details panel shows the type asset itself), and find the **Transition** section. Populate `EnterTransition` with an instanced transition object — `InertializedTransition` is a good default for most gameplay cameras, with `TransitionDuration` around 0.3–0.6 seconds. See [Transitions & Blending](transitions-and-blending.md) for how this interacts with the rest of the resolution chain.
![[assets/images/Pasted image 20260416223540.png]]
## Runtime Previewer

When the asset is running in PIE, open **Window -> Runtime Previewer** from the Camera Type Asset editor to inspect the live pawn/camera relationship in a docked preview viewport. The tab uses the same toolbar **Debug** picker as graph debug overlays, so bind a matching runtime camera instance first.

The previewer keeps the controlled pawn around the preview origin, mirrors skeletal pose when possible, and draws the runtime camera marker, frustum, movement arrow, FOV, context name, and active-camera state relative to that pawn. Dragging in the previewer only moves the editor observer camera; it does not move the PIE pawn or change the runtime camera result.

![[assets/images/Pasted image 20260603154513.png]]

## Saving and building

Press `Ctrl+S` to save and validate the graph. Check **Build Messages** for issues such as missing exec wires, incompatible data pins, and orphaned parameters. The asset still saves when validation reports errors, so fix them before using it at runtime.

Once the asset compiles cleanly, it's ready to be referenced from a K2 `Activate Camera` node, a DataTable row, or C++ — see [Blueprint API](blueprint-api.md) for the activation side.
