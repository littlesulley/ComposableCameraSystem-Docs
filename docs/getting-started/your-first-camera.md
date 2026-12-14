# Your First Camera

Build a follow camera in a **Camera Type Asset**, then activate it from Blueprint. Before you start, finish [Enabling the Plugin](enabling-plugin.md) and check that `showdebug camera` shows an overlay in PIE.

!!! info "Heads up"
    The screenshots show the **dev-v1** editor. Your version may use slightly different labels or layouts.

## 1. Create a Camera Type Asset

In the Content Browser:

1. Right-click an empty area → **Composable Camera System → Composable Camera Type**.
2. Name it `CT_ThirdPersonFollow`.
3. Double-click the asset to open the **Graph Editor**.

You'll see an empty graph canvas with a single output node on the right labeled **Camera Output**. This is where the camera's final pose comes from each frame.

## 2. Add a target pivot actor

Add an **Exposed Variable** to pass a target actor in from Blueprint. An explicit actor works for players, AI, cutscenes, and unpossessed actors. For a player-only setup, you can instead set the relevant actor source fields to **Controller Controlled Pawn**.

1. In the **Exposed Variables** panel (usually on the right), click **+ Add**.
2. Set its **Name** to `ExposedPivotActor`.
3. Set its **Type** to `Actor`.

![[assets/images/Pasted image 20260416132203.png]]

Right-click the graph and add the variable from **Variables → Get/Set → Exposed**.

![[assets/images/Pasted image 20260416132231.png]]

## 3. Wire up the minimal node chain

These four nodes determine what the camera follows, where it sits, how it rotates, and how wide it sees.

| Node                  | Role                                                                 |
| --------------------- | -------------------------------------------------------------------- |
| **ReceivePivotActor** | Publishes `ExposedPivotActor`'s world position as the pivot.       |
| **CameraOffset**      | Moves the camera to a fixed offset from the pivot.                   |
| **ControlRotate**     | Rotates the camera according to player input.                        |
| **FieldOfView**       | Authors the final lens FOV.                                          |

1. Drag a **ControlRotate** node onto the canvas. Wire the `ExposedPivotActor` variable into its **Rotation Input Actor** input pin. Also set up the **Rotate Action** node parameter to the one that reads mouse input.
	![[assets/images/Pasted image 20260416132656.png]]
2. Drag a **FieldOfView** node and set its **Field Of View** value.
3. Add **Receive Pivot Actor** and wire `ExposedPivotActor` into **Pivot Actor**.
	![[assets/images/Pasted image 20260416132843.png]]
4. Add **Camera Offset**. In Details, set **Camera Offset** to `(-500, 0, 50)` to put the camera 5 m behind the pivot and slightly above it. Connect **Pivot Position** from **Receive Pivot Actor** to **Camera Offset**.
5. Connect the white execution pins from **Start** through **Control Rotate**, **Field of View**, **Receive Pivot Actor**, and **Camera Offset** to **Output**.
	![[assets/images/Pasted image 20260416133133.png]]

Save with `Ctrl+S`, then check **Build Messages** for the green **Build Succeeded** message or any errors.

!!! tip "This is the bare minimum — real cameras do more"
    Once this camera works, add pivot damping, stick input, pitch limits, and collision pushback in the [Follow Camera tutorial](../tutorials/follow-camera.md).

## 4. Activate the camera from a Blueprint

Open your player character or player controller Blueprint and find `BeginPlay`.

1. Right-click the graph, search for **Activate Camera**, and place the node.
2. Set these pins:
    - **Camera Type Asset** — set this to your new `CT_ThirdPersonFollow`.
    - **Player Index** — `0` for single-player.
3. Once you've chosen the asset, right-click the node and choose **Add Override Pin → ExposedPivotActor**. Wire your character actor or `Get Player Pawn` into **Exposed Pivot Actor**.
4. Connect the execution pin from `BeginPlay` into the node.
	![[assets/images/Pasted image 20260416133732.png]]

The example uses a different camera asset name. Look for the **Exposed Pivot Actor** connection on the right.

!!! note "Custom K2 node"
    **Activate Camera** (`UK2Node_ActivateComposableCamera`) reads the asset's exposed variables. If you edit them, right-click the Blueprint node and choose **Refresh Node**.

## 5. Play

Press **Play**. Your camera should snap to the configured offset behind the target and track it as it moves. If `showdebug camera` is still active from the previous page (or `CCS.Debug.Panel 1` if you used that instead), the overlay will show:

- Context Stack: `Gameplay`
- Active Camera: `CT_ThirdPersonFollow` (or whatever you named the instance)
- Evaluation Tree: a single leaf
![[assets/images/YourFirstCamera.gif]]
## Common issues

- **"No camera is active" in the debug overlay** — the Activate node never ran. Common causes: `BeginPlay` fires before your follow target spawns (wire the node to a later event), or the PlayerController class in the GameMode doesn't use `AComposableCameraPlayerCameraManager` (revisit [Enabling the Plugin](enabling-plugin.md)).
- **Camera is at the world origin** — check the **Pivot Actor** input on **Receive Pivot Actor** and the **Pivot Position** wire into **Camera Offset**. Print the target before activation to confirm it resolves to a valid actor.
- **Controller Controlled Pawn resolves no actor** — the camera is not owned by a `AComposableCameraPlayerCameraManager`, the owning controller has no pawn yet, or the asset is being evaluated from Sequencer/editor preview. Use the explicit actor path in those cases.
- **Camera pops to the new position with no blend** — that's expected for a first activation. Blending is driven by **transitions**, which are covered in [Transitions & Blending](../user-guide/transitions-and-blending.md) in the User Guide.

## Where next

- **[Concepts](../user-guide/concepts/index.md)** — understand what the Context Stack, Director, and Evaluation Tree are actually doing during that `BeginPlay` call.
- **[Authoring Camera Types](../user-guide/authoring-camera-types.md)** — the full tour of the graph editor, parameters, variables, and subgraphs.
- **[Reference → Nodes](../reference/nodes.md)** — catalog of every shipped node
