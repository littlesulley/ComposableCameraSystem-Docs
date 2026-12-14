# The Graph Editor

The Camera Type Asset editor uses Unreal's graph UI with CCS nodes and wiring rules.

## Layout

The default layout places **Runtime Debug** on the left, **Node Graph** in the center, **Details** on the right and **Build Messages** below. Use **Window** to open [Runtime Previewer](authoring-camera-types.md#runtime-previewer) or press `Ctrl+F` to open **Find Results**.

Click a node to see its properties in **Details**. Click the empty canvas to edit the asset's parameters, variables, tags and transitions.

![[assets/images/Pasted image 20260416222204.png]]

The example shows the graph and asset Details in an earlier layout. The current toolbar also provides **Build** and [Live Edit](authoring-camera-types.md#tune-a-running-camera-with-live-edit).

## The two exec chains

Every camera graph has **two** execution chains, each rooted at its own sentinel:

- **Camera chain** — rooted at the main `Start` sentinel, terminating at `Output`. Runs every frame, producing the pose for this camera.
- **BeginPlay compute chain** — starts at the amber `BeginPlay` node, with no terminator. Runs once at camera activation and publishes results that camera-chain nodes can consume each frame.

Start, Output and BeginPlay stay on the graph. Use camera nodes on Start and compute nodes on BeginPlay. Exec wires cannot cross between the two chains.

Variable Set nodes are the one exception — they classify themselves dynamically based on whichever exec chain they're wired into, and Variable Get nodes are pure data conduits without exec pins so they can be read from either chain.

## Node visuals

Each node on the canvas carries:

- **Title bar** — the display name and a tooltip. Muted nodes appear dimmed with a **MUTED** badge.
- **Exec pins** — white triangles on the top-left (in) and top-right (out). Each exec output connects to one successor.
- **Data pins** — coloured circles on the left (input) and right (output). One per pin declared by the node, coloured by type.
- **Exposed pins** — input pins that have been exposed as camera parameters. They render with a muted grey connector, ignore hover highlights, and refuse wire connections. Right-click and pick **Unexpose Parameter** to turn them back into wireable pins.
- **Error/warning badges** — if the most recent build produced validation issues for this node, a warning or error icon appears in the **top-right corner** of the node title bar. Hovering the node shows the aggregated build messages as a tooltip. Badges are updated automatically after every `SyncToTypeAsset` round-trip (including the silent tail pass that runs on each graph edit), so they stay current without requiring a manual toolbar Build click.

### Pin colour legend

The schema assigns a colour per pin type, roughly following UE's Blueprint conventions:

| Type | Colour |
|---|---|
| Bool | Dark red |
| Int32 | Teal |
| Float | Green |
| Double | Light green |
| Vector2D | Gold |
| Vector3D | Yellow |
| Vector4 | Orange |
| Rotator | Blue-violet |
| Transform | Orange-red |
| Actor | Blue |
| Object | Cyan |
| Struct | Dark magenta |

Float and Double pins connect through an explicit [Math conversion node](../reference/nodes.md#float-and-double-conversion).

## Palette and context menu

Right-click on the canvas to open the context menu. Entries are grouped:

- **Camera Nodes** — every non-abstract `UComposableCameraCameraNodeBase` subclass. Includes built-in nodes and any Blueprint-authored nodes in the project.
- **Compute Nodes** — the BeginPlay chain counterparts. Built-ins include `ComputeDistanceToActorNode`, `ComputePositionBetweenActorsNode`, and `BeginPlaySetRotationNode`.
- **Variables → Get → Internal / Exposed → {var}** — one entry per declared variable.
- **Variables → Set → Internal / Exposed → {var}** — one entry per declared variable, with the additional exec pins Set nodes carry.
- **Utilities** — comments and reroutes to organize the canvas.

![[assets/images/Pasted image 20260416222309.png]]

This earlier menu shows a variable named `ExposedPivotActor`. Your variable choices depend on the current asset. Drag a data pin onto empty canvas to filter the menu to compatible entries and wire the chosen node automatically.

Under **Camera Nodes → Composition**, choose [Sub-Graph (Camera Prefab)](authoring-camera-types.md#reuse-a-sub-graph) to reuse a chain or [Conditional Sub-Graph](authoring-camera-types.md#choose-a-sub-graph-with-a-bool) to choose a child with a Bool.

The conditional node title shows both assigned assets and labels empty slots **Pass Through**. Changing either asset in Details refreshes its inputs. For a child input labelled **Zoom**, look for **True - Zoom** or **False - Zoom**. Right-click the node and choose **Open True Sub-Graph** or **Open False Sub-Graph** to edit a specific child. Double-click opens the first assigned child, checking True first.

## Wiring rules

The schema's `CanCreateConnection` enforces, in order:

1. **Output → input only.** Output-to-output and input-to-input are rejected.
2. **Exec to exec, data to data.** No mixing.
3. **One exec chain per node.** A camera-chain exec wire cannot connect to a compute-chain node.
4. **One source per input pin.** Wiring a new output into an already-connected input breaks the old wire first.
5. **Many consumers per data output.** An exec output has only one successor.
6. **Type compatibility.** Structs and enums require matching types. An object output can feed an input of the same class or a base class.
7. **Exposed pins refuse wires.** An input pin that's exposed as a camera parameter cannot be wired until you unexpose it.
8. **Variable-to-variable wires are rejected.** Variable Get/Set nodes must connect to camera-node pins, not to each other.
9. **No cycles.** Reroutes preserve the type and restrictions of the original wire, including the checks for loops and variable-to-variable connections.

When a wire is rejected, the cursor shows a red circle and the reason appears in a tooltip.

## The Details panel

The Details panel has two modes, toggled by graph selection:

**Node selected.** Edit the node's properties. Use **As Pin** on a supported property to wire it in the graph. This also works for nested fields such as an interpolator's speed. For a Blueprint camera node, mark supported member variables **Instance Editable** and compile the Blueprint to refresh the pins in open graphs.

**Nothing selected.** Shows the type asset itself:

- **Exposed Parameters** — expose or unexpose inputs in the graph. Edit each entry's display name, tooltip and required flag here.
- **Internal Variables** — the array of internal variables. Add, rename, retype, or delete entries inline. Typed value editing uses a widget matching each variable's type (checkboxes for Bool, numeric spinners for Float/Double, multi-component editors for vectors, a structure view for USTRUCT types). Renaming or retyping propagates to every Get/Set node referencing the variable via the variable's stable `FGuid`.
- **Exposed Variables** — same as internal variables, but callers can override the initial value at activation.
- **Transition** — [enter and exit defaults](authoring-camera-types.md#setting-the-default-transition) for this camera type.

## Promote a pin to a variable

Right-click a supported data pin and choose **Promote to Internal Variable** for locally owned state or **Promote to Exposed Variable** for a caller-supplied initial value.

- On an input, the editor creates a matching **Get** and wires it to the input, replacing the previous source. Promoting an exposed input removes its parameter binding.
- On an output, the editor wires the value into a new **Set**. Connect the Set's exec pins on the appropriate chain so the write actually runs.

To change only the lookup key of an already exposed parameter, use [Rename Exposed Parameter...](authoring-camera-types.md#exposing-parameters) on the pin.

## Find and bypass nodes

Press `Ctrl+F` to open **Find Results**. Search the current graph for a node, pin, override, parameter, variable, comment or reroute. The search matches all words regardless of case. Click a match with a graph location or press Enter to jump there. Try `muted` to locate bypassed nodes or `error` to investigate a failed build.

Select a camera or compute node and press `D` to toggle **Mute / Bypass Node**. Its wires and parameter bindings stay intact. A muted camera node passes the incoming pose through unchanged. Check downstream nodes that depend on its data outputs because the muted node no longer computes them. This setting is saved with the asset. To test a temporary change during PIE, use [Live Edit](authoring-camera-types.md#tune-a-running-camera-with-live-edit).

## Keyboard and mouse

- **Select** — click a node. `Ctrl+A` selects all.
- **Move** — left-click drag.
- **Delete** — `Delete` key, or right-click → Delete. Start, BeginPlay and Output cannot be removed.
- **Wire** — click an output pin, drag onto an input pin. Drop on empty canvas to open the filtered context menu.
- **Break wire** — `Alt+click` the target end of a wire, or right-click the pin → Break All Pin Links.
- **Duplicate** — `Ctrl+D` copies the selection, including connections between selected nodes.
- **Comment** — press `C` to group the selection in a comment box.
- **Reroute** — double-click a wire to insert a knot. Use `Alt+left-click` on the knot to remove it.
- **Layout** — `Q` straightens connections. `Shift+W/A/S/D` aligns the selection to the top, left, bottom or right.
- **Expose / Unexpose pin** — right-click an input pin → Expose as Camera Parameter / Unexpose Parameter.

Use `Ctrl+Z` and `Ctrl+Shift+Z` to undo and redo graph edits.

### Canvas order and unwired graphs

Exec wires are the authoritative order when the camera chain is wired from `Start` to `Output`. In that mode, the graph follows the wire path, and any camera node left outside the chain is reported as a build warning.

Moving nodes on the canvas leaves their execution order unchanged. If a camera or patch has no authored chain, the runtime uses the saved execution order when present, then falls back to the stored node order. Wire the Start chain explicitly when order matters.

## Build pane

Click **Build** to validate the graph, compile the runtime layout and refresh **Build Messages**. Check for duplicate names, missing required inputs, recursive sub-graph references and nodes outside a wired chain. Click a node-specific diagnostic to focus that node.

Build checks both conditional children even with a constant **Condition**. If a prefixed input fails validation, give the child's exposed parameters and variables distinct, shorter names. Both children also count toward nesting limits and Patch and Sequencer compatibility checks.

For Camera Type and Patch assets, **Build Messages** and manual validation still report disconnected nodes and unwired inputs with fallback values. Saving skips those wiring warnings in Unreal's Message Log. It still reports other warnings and errors, including required inputs with no fallback.

## What gets saved

The asset stores the editor graph, including comments, reroutes and node positions. Stable IDs keep nodes paired with their templates across edits and reopening. Older assets without a saved graph rebuild it from their stored data.

Cooking strips the editor graph. Runtime evaluation uses the compiled node templates, connections, parameter bindings and execution chains. Reroutes add no runtime steps.
