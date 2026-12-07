# Mesh Camera Layers

Paint floor regions to define where a camera effect applies. A narrow hallway can adjust the boom, for example, while a storefront can switch to an authored camera.

| Command | Location | Purpose |
|---|---|---|
| **Edit Mesh Camera Layers** | Level Editor **Tools -> Composable Camera System** | Opens the paint tool for the current Level. |
| **Show Mesh Camera Layers** | Level Editor **Tools -> Composable Camera System** | Toggles read-only overlay rendering for loaded mesh layers. |

## Runtime Model

Each layer points to a Mesh Profile. When gameplay updates a local player with a ground hit, the subsystem checks which enabled layers cover that point at the same height. Entering a layer starts its effect and leaving it releases the effect it owns. Overlapping layers can remain active together.

## Create a Mesh Profile

Create a `ComposableCameraMeshProfile` data asset, choose one **Type**, and configure its settings.

| Type | Use it to |
|---|---|
| Camera Type | Activate a camera in a temporary context. Leaving the layer pops that context. |
| Modifier | Apply one or more modifier assets. Each asset's `CameraTagQuery` and property priority still apply. |
| Action | Start a configured Camera Action on entry. |
| Patch | Start a Camera Patch on entry and let it fade out on exit. |

## Paint Layers

1. Open the Level you want to author.
2. Choose **Tools -> Composable Camera System -> Edit Mesh Camera Layers**.
3. Add or select a Layer row.
4. Set the layer's name, profile, channel, enabled state, and debug color.
5. Drag with **Brush** to paint, or use **Rectangle**, **Circle**, or **Polygon** to mark a region. Hold **Shift + left mouse** in Brush mode to erase.
6. Click **Save** in the tool when the Level-local document is ready.

The tool saves coverage in a hidden `AComposableCameraMeshSurfaceStorageActor`. Its transform keeps the region attached to its Level or Level Instance. Edit the region through the tool.

## Layer Priority

Use **Up** and **Down** to reorder the list. The highest enabled row at a point appears on top in the overlay and is the first query result. Runtime updates still apply every matching layer's effect.

## Brush Projection

The brush projects onto floor collision using the layer's **Channel**. It can cross component seams, provided each sample hits within projection distance and passes the floor-normal threshold.

On a staircase, the tool keeps separately verified tread faces at their own heights instead of bridging them with a sloped triangle. A very thin supported side of a stair boundary can still be retained; ambiguous, missing, or unsupported samples remain partial coverage. Repaint older staircase regions after upgrading if their former projection omitted tread-edge coverage.

## Preview

Use **Show Mesh Camera Layers** to render all loaded mesh surfaces without opening the edit tool. If the edit mode is active, the command closes it first and then enables preview. Closing the edit-mode tab also exits the mode and clears the overlay.

## Data Boundaries

The level stores editable geometry and stable layer IDs. Saving bakes indexed triangles for runtime queries. The editor continues to use the original authoring data.

## Blueprint Query

Pass a valid blocking `GroundHit` from your movement or floor-detection code. Queries use `ImpactPoint` and `SurfaceTolerance` to distinguish floors above or below the hit.

For Character Movement, make sure the hit's `ImpactPoint` is the actual underfoot contact before passing it on. In UE 5.6, a line-trace floor update can retain an earlier capsule-sweep impact point while replacing its normal and component; a walkable floor result alone can therefore be wrong at stair edges. Increasing `SurfaceTolerance` does not repair an XY coverage miss and can select a neighboring storey.

- **Query Mesh Layer** reads the top matching layer. **Query Mesh Layers** reads all matches. Both leave camera effects alone.
- **Update Mesh Layers** reconciles effects for the supplied local Player Controller. An invalid hit or one outside painted coverage releases the previous effects.
- **Clear Mesh Layers** releases the player's layer-owned effects when your integration stops sending updates.
