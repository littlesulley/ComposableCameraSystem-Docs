# Mesh Camera Layers

Paint floor regions to define where a camera effect applies. A narrow hallway can adjust the boom, for example, while a storefront can switch to an authored camera.

| Command | Location | Purpose |
|---|---|---|
| **Edit Mesh Camera Layers** | Level Editor **Tools -> Composable Camera System** | Opens the paint tool for the current Level. |
| **Show Mesh Camera Layers** | Level Editor **Tools -> Composable Camera System** | Toggles read-only overlay rendering for loaded mesh layers. |

## Runtime Model

Each layer points to a Mesh Profile. When a [driver component](#automatic-updates) or [Blueprint](#blueprint-query) sends a local player's ground hit, the subsystem checks which enabled layers cover that point at the same height. Entering a layer starts its effect and leaving it releases the effect it owns. Overlapping layers can remain active together.

## Create a Mesh Profile

In the Content Browser, choose **Add → Composable Camera System → Camera Mesh Profile**. Choose one **Type** and configure its settings. If a legacy profile contains both Camera and Modifier data, confirm the selected type in Details and save. The runtime skips the profile until you confirm it.

| Type | Use it to |
|---|---|
| Camera Type | Activate a camera in a temporary context. Leaving the layer pops that context. Use **Exit Transition Override** to choose the blend out. |
| Modifier | Apply one or more modifier assets. Each asset's `CameraTagQuery` and property priority still apply. |
| Action | Start a configured Camera Action on entry. |
| Patch | Start a [Camera Patch](camera-patches.md) on entry. By default the patch is global and can span camera changes. Enable **Context Scoped** to keep it with the gameplay or mesh camera underneath a cutscene. |

Reuse a profile across regions and set **Parameter Overrides** on each layer for values that differ, such as a Level actor to look at. For Camera Type, Action and Patch profiles, the layer's enabled overrides take precedence over the shared profile. Leave other fields unchecked to inherit them.

## Paint Layers

1. Make the Level you want to author current, visible and unlocked in the Levels window.
2. Choose **Tools -> Composable Camera System -> Edit Mesh Camera Layers**.
3. Add or select a Layer row.
4. Set the layer's name, profile, priority, channel, enabled state and debug color.
5. Choose **Draw** and paint the region. Use **Probe** to check its boundaries before starting PIE.
6. Click **Save** in the tool to apply the changes and write the affected packages to disk.

**Dup** creates an empty layer with the selected layer's settings, profile and overrides. **Clear** removes coverage while keeping the row. **Del** removes the entire layer.

### Draw and adjust a region

| Mode | Viewport controls |
|---|---|
| **Draw** (`1`) | Use **Brush** (`B`) for freehand strokes. Drag opposite corners for **Rectangle** (`R`) or center to edge for **Circle** (`O`). |
| **Draw → Polygon** (`G`) | Click floor points. Press Enter, double-click or click the first point to finish. Backspace removes the last point. Esc cancels. |
| **Select** (`2`) | Click a shape on any enabled layer to select its owner. Drag inside to move it, including between elevations. Drag handles to resize or press Delete to remove it. |
| **Erase** (`3`) | Drag over coverage on the selected layer. Holding Shift while brushing also erases. Use `[` and `]` to resize the brush. |
| **Probe** (`4`) | Hover a floor to inspect matches in priority order, height differences, profile effects or the reason a layer missed. |

With a polygon selected, drag a cyan edge midpoint to insert a vertex or `Ctrl+click` a vertex to remove it. **Shape Grid Size** snaps points to the Level's XY grid. Set it to zero for free placement. **Clear Shape Erasures** restores the selected shape's cutouts. Edit freehand strokes with Brush or Erase.

### Apply, save and discard

**Apply** finishes pending projections and updates the Level's hidden `AComposableCameraMeshSurfaceStorageActor`. Saving the Level, starting PIE, changing the current Level or leaving edit mode also applies valid edits to a writable target. Save the Level or use the tool's **Save** to persist them. If the Level is locked, unlock it before applying or saving.

If the Level becomes locked while you have unapplied edits, the tool keeps a temporary draft when you switch Levels or leave the mode. Return to the same Level, unlock it, apply the draft and save. A changed or replaced storage actor takes precedence over an old draft. Unloading the Level or closing the world clears temporary drafts.

**Discard** cancels unfinished drawing and restores the last saved state, or the opening state if you have not saved yet. Use `Ctrl+Z` to undo and `Ctrl+Y` to redo.

## Layer Priority

Higher **Priority** wins across overlapping layers, including layers in different sublevels. For equal priority, earlier rows win. Use **Up** and **Dn** to change this tie-breaker. The highest-ranked match appears on top in the overlay and first in query results.

Runtime updates apply all matching effects. When several Camera Type layers overlap, the highest-priority mesh camera takes precedence. An external context such as a cutscene stays above the mesh cameras. When it ends, the highest-priority remaining mesh camera can take over.

## Brush Projection

The brush projects onto floor collision using the layer's **Channel**. It can cross component seams, provided each sample hits within projection distance and passes the floor-normal threshold. **Trace Complex** is on by default. If movement uses a simple collision ramp on stairs, try turning it off and repainting that area. Changing the channel does not reproject existing geometry.

On a staircase, the tool keeps separately verified tread faces at their own heights instead of bridging them with a sloped triangle. A very thin supported side of a stair boundary can still be retained; ambiguous, missing, or unsupported samples remain partial coverage. Repaint older staircase regions after upgrading if their former projection omitted tread-edge coverage.

## Preview

Use **Show Mesh Camera Layers** to render loaded mesh surfaces read-only, including during PIE. Opening edit mode suspends this preview until you exit. In edit mode, **Show Other Loaded Levels** keeps neighboring sublevels visible as read-only overlays. Large regions fill in progressively around the viewport's floor focus.

To investigate a staircase or balcony, set Probe's **Ground Channel**, **Trace Complex Ground** and **Surface Tolerance** to match your gameplay floor test. Probe defaults to simple collision and 15 cm of vertical tolerance. Compare the reported height difference with your tolerance before changing the layer's priority.

## Data Boundaries

The Level stores editable geometry and stable layer IDs. The storage actor's transform keeps coverage attached to its Level or Level Instance. Saving bakes indexed triangles for runtime queries. The editor continues to use the original authoring data.

## Automatic updates

Add **Composable Camera Mesh Layer Driver** (`UComposableCameraMeshLayerComponent`) to the Character, Pawn or Player Controller to drive layers for the local player. Use one driver per player. With **Use Character Movement Floor** enabled, the driver prefers a valid blocking `CurrentFloor` hit. Otherwise it traces down from the pawn, by default 250 cm on Visibility using simple collision.

**Update Interval** is in seconds. Zero evaluates every tick after physics. Call **Evaluate Mesh Layers Now** for an immediate update. If you stop ticking the driver, call **Clear Active Mesh Layers** to release its effects.

The driver's **Query Params** default to a 15 cm **Surface Tolerance**, 35 cm **Exit Surface Tolerance** and 10 cm **XY Hysteresis Margin**. The latter two settings help keep an already active layer from flickering on steps or near a border. They do not expand the entry region.

## Blueprint Query

Pass a valid blocking `GroundHit` from your movement or floor-detection code. Queries use `ImpactPoint` and `SurfaceTolerance` to distinguish floors above or below the hit.

For Character Movement, make sure the hit's `ImpactPoint` is the actual underfoot contact before passing it on. In UE 5.6, a line-trace floor update can retain an earlier capsule-sweep impact point while replacing its normal and component; a walkable floor result alone can therefore be wrong at stair edges. Increasing `SurfaceTolerance` does not repair an XY coverage miss and can select a neighboring storey.

- **Query Mesh Layer** reads the top matching layer. **Query Mesh Layers** reads all matches. Both leave camera effects alone.
- **Update Mesh Layers** reconciles effects for the supplied local Player Controller. An invalid hit or one outside painted coverage releases the previous effects.
- **Clear Mesh Layers** releases the player's layer-owned effects when your integration stops sending updates.
