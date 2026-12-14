# Debugging

Choose a tool based on what you need to inspect, from a live camera pose to a frame in a recorded session.

| Tool | How to activate | Best for |
|---|---|---|
| [ShowDebug](../reference/debugging/showdebug.md) | `showdebug camera` | Quick pose and camera check |
| [Debug Panel](#debug-panel-ccsdebugpanel) | `CCS.Debug.Panel 1` | Live pose, blend tree, node outputs and modifier ownership |
| [Viewport Debug](#viewport-debug-ccsdebugviewport) | `CCS.Debug.Viewport 1` | Frustum, trajectory and node gizmos after F8 eject |
| [Rewind Debugger](#rewind-debugger) | Record PIE, then scrub **Composable Camera** | Compare the computed camera with the rendered view on a specific frame |
| [Dump Commands](#dump-commands-ccsdump) | `CCS.Dump.All` | Copy a diagnostic snapshot to the clipboard and Output Log |
| [Runtime Previewer](#runtime-previewer) | Camera Type Asset editor → **Window → Runtime Previewer** | Inspect the camera relative to the pawn |
| [Runtime Graph Inspector](#runtime-graph-inspector) | Camera Type Asset editor → **Window → Runtime Debug** | Inspect node values and the pose after a node |

In the Level Editor, open **Tools → Composable Camera System → Composable Camera System Edit Window → Debugging**. Search by name or help text, enable **Camera HUD**, or select a dump command and click **Run**. Switches affect all PIE worlds in this editor process. If multiple worlds are available, the world picker selects the target for runtime inspection commands. Check **Output Log** for the result.

The HUD, viewport debug tools and dump commands are available in non-Shipping builds. Runtime Previewer, graph inspection and Rewind recording require the editor.

## Runtime Previewer

The Runtime Previewer is a dock tab inside the Camera Type Asset editor. Open it from **Window -> Runtime Previewer** while editing a camera type asset, start PIE, then use the editor toolbar's **Debug** picker to bind a matching runtime camera instance.

The previewer keeps the controlled pawn fixed around the preview origin and draws the live game camera as a pawn-relative marker with a frustum, movement arrow, FOV, context name, and status text. It is meant for debugging camera-to-character spatial relationships: whether the boom is drifting, whether a lock-on camera sits where you expect relative to the pawn, and whether the runtime view matches the graph debug data.

Mouse input inside the Runtime Previewer controls only the tab's observer viewport. It never moves the PIE pawn, never drives the runtime camera, and does not change the camera evaluation result. When a skeletal pawn is available, the preview scene mirrors the live skeletal pose into an editor-only proxy; otherwise it falls back to a simple pawn marker and still draws camera relation data when possible.

## Runtime Graph Inspector

The Camera Type Asset editor can inspect a live runtime instance of the asset while PIE is running. Use the editor toolbar's **Debug** picker to bind a runtime camera, then open **Window -> Runtime Debug** or hover a node in the graph.

The graph overlay marks active and idle camera nodes, shows the pose captured immediately after each node tick, and exposes current runtime parameter values. Compute nodes have separate indices and do not get these per-frame camera snapshots. Check a variable's Get or Set node for its runtime value. An active modifier can override a wired or exposed value.

The Runtime Debug panel focuses the selected live node and can be opened from the node hover card. Pinned cards stay open after the cursor leaves the node, so you can compare node values while scrubbing or changing gameplay state.

## Debug Panel (`CCS.Debug.Panel`)

```
CCS.Debug.Panel 1      ← enable
CCS.Debug.Panel 0      ← disable
```

Open the HUD during PIE and switch cameras. Read the cards from the top left down. On a short viewport the cards can flow into a second column. If a **Page 1/2** badge appears, enter `CCS.Debug.Panel.Page 1` for the second page and `CCS.Debug.Panel.Page 0` to return.

- Check **Pos**, **Rot**, **FOV** or **Ortho**, and the optional **Lens** row for the final pose.
- In **Context Stack & Blend Tree**, follow the `from` and `to` branches of a `BLEND`. The curve shows how weight changes during the transition. If an Auto-Director is running, check the `AutoDir` row for the active rule, pending candidate and tags.
- In **Running Camera · Nodes**, follow execution order, including variable writes. Check output values, camera tags, parameters and variables. Run `CCS.Dump.Camera` to see input sources and pose changes per node.
- In **Modifiers · By Target Node**, find the property and the asset that owns it. A `PARTIAL` modifier can still drive some properties while another asset wins the others.
- In **Actions · Patches · Logs**, check recent warnings and active effects. Look for `CTX` on the active context, `GLOBAL` on the player and `SEQ` on Sequencer overlays. For a [world shake](camera-patches.md#world-shakes), `Attn 0.00` with positive alpha means the envelope is still running but distance has reduced the effect to zero. Use `CCS.Debug.Panel.Patches 0` to hide Patch rows.

The modifier and overlay cards disappear when empty. See the [panel reference](../reference/debugging/debug-panel.md) for all switches and status labels.

### Catch a one-frame pop

1. Run `CCS.Debug.Panel.PoseHistory 1` to open the independent **Pose History** card on the right. It plots position and rotation for up to 120 frames. Vertical lines mark context changes.
2. Reproduce the pop, then run `CCS.Debug.Panel.PoseHistory.Freeze 1` to stop recording samples while gameplay continues.
3. Release the cursor with **Shift+F1** in PIE. Hover over a spike to read the six axes, time relative to the latest sample, FOV and context. To inspect the same movement in 3D, enable viewport debug and the trail below.
4. Resume capture with `CCS.Debug.Panel.PoseHistory.Freeze 0`. Hide the card with `CCS.Debug.Panel.PoseHistory 0`. Turning off the main HUD leaves this card alone.

## Viewport Debug (`CCS.Debug.Viewport`)

```
CCS.Debug.Viewport 1                      ← master switch
CCS.Debug.Viewport 0                      ← off
CCS.Debug.Viewport.AlwaysShow 1           ← force frustum even while possessing
CCS.Debug.Viewport.Trail 1                ← draw recent camera positions
CCS.Debug.Viewport.Nodes.All 1            ← enable all node gizmos
CCS.Debug.Viewport.Transitions.All 1      ← enable all transition gizmos
```

Press **F8** to eject in PIE and look back at the camera. The frustum normally appears while ejected or simulating in the editor. Use `AlwaysShow` if you are still possessing the pawn and watching from a second viewport.

The trail uses the same 120 samples as Pose History. Brighter segments are newer, yellow lines indicate facing direction, and amber spheres mark changes of context. Freezing Pose History also freezes the trail.

![[assets/images/Pasted image 20260423100734.png]]

*The colored markers on the right show the camera and its targets. This older capture predates the Slate cards and trajectory trail.*

Try these individual node switches.

| CVar | Node | What it draws |
|---|---|---|
| `CCS.Debug.Viewport.PivotOffset 1` | `PivotOffsetNode` | Pivot point and offset arm from pivot to camera |
| `CCS.Debug.Viewport.LookAt 1` | `LookAtNode` | Look-at target position and direction ray |
| `CCS.Debug.Viewport.CollisionPush 1` | `CollisionPushNode` | Trace rays and the pushed camera position |
| `CCS.Debug.Viewport.Spline 1` | `SplineNode` | The resolved spline path drawn in world space |
| `CCS.Debug.Viewport.PivotDamping 1` | `PivotDampingNode` | Raw (undamped) and damped pivot positions side by side |
| `CCS.Debug.Viewport.PivotLookAhead 1` | `PivotLookAheadNode` | Predicted pivot after velocity look-ahead |
| `CCS.Debug.Viewport.LockOnAimPoint 1` | `LockOnAimPointNode` | Stable virtual aim point for lock-on target framing |

Per-transition gizmos are controlled separately:

| CVar | Transition | What it draws |
|---|---|---|
| `CCS.Debug.Viewport.Transitions.CompositionPreserving 1` | `CompositionPreservingTransition` | Standard source/target/progress markers plus a line from the source endpoint to the tracked subject |

The legend lists enabled gizmos for the current camera and active transitions. To isolate a single gizmo, turn off the corresponding `Nodes.All` or `Transitions.All` switch first. Otherwise the group switch keeps it visible even if its individual switch is off.

See [Viewport Debug](../reference/debugging/debug-panel.md#viewport-debug-fcomposablecameraviewportdebug) for the full list of gizmos and how to add one to a custom evaluator.

## Rewind Debugger

In editor builds, CCS integrates with Unreal's Rewind Debugger so recorded PIE sessions can replay camera debug state while you scrub time. Start a Rewind recording, exercise a gameplay or Level Sequence CCS camera, stop recording, then select the controlled character or relevant actor in Rewind Debugger.

![[assets/images/Pasted image 20260618232630.png]]

*Recorded pivot and collision gizmos above the Rewind timeline. This earlier recording predates the context bars and blend curves.*

Select the **Composable Camera** track. Colored segments identify the context and camera type. A badge such as `[S2]` means a stack depth of two. Scrub across the overlaid blend-weight curve and inspect **Composable Camera Frame State**. Compare **CCS Pose** with **Rendered View**. If only the rendered view is wrong, check the source and projection status, especially for a failed framing solve or missing output component.

During recording, the editor extension enables the `ComposableCameraSystemChannel` trace channel. CCS writes an active-camera frame for the rendered camera pose and a CCS evaluation frame for the camera type asset, context name, internal CCS pose, and captured node/transition primitives. Gameplay cameras emit from the player camera manager path; Level Sequence cameras emit from the `UComposableCameraLevelSequenceComponent` path.

During playback, the Rewind extension matches the selected actor's active-camera frame with the nearest compatible CCS evaluation frame. The historical view draws the compact camera frustum plus captured CCS gizmos and short sphere labels, even if the live viewport gizmo CVars were off during recording. Capture intentionally forces all 3D node and transition gizmos through the trace draw sink; live viewport drawing still obeys `CCS.Debug.Viewport.*` CVars.

Use Rewind Debugger when a camera pop, bad transition marker, or Sequencer projection problem only appears for a few frames and is hard to inspect live. Use Viewport Debug when you only need the current frame and want direct CVar control.

## Dump Commands (`CCS.Dump`)

Dump commands write a plain-text snapshot to the clipboard and the Output Log (`LogComposableCameraSystem`, `Display`). Paste the result into a bug report or compare two snapshots in a diff tool.

| Command | When to use it |
|---|---|
| `CCS.Dump.All` | Capture the world, view target, final pose, stack, running camera, patches, effective modifiers and actions together. |
| `CCS.Dump.Stack` | Inspect the Auto-Director summary when present, live contexts, their cameras, trees and patches, plus pending contexts. |
| `CCS.Dump.Tree` | Focus on the active director's camera, last pose, evaluation tree and patches. |
| `CCS.Dump.Camera` | Trace a camera's wired inputs, exposed values, per-node pose changes and outputs. |
| `CCS.Dump.Patches` | Compare layer, phase, alpha, distance attenuation and expiration with the [HUD rows](../reference/debugging/debug-panel.md#ccsdumppatches). |

For example, `CCS.Dump.Camera Gameplay.ThirdPerson.Follow` finds the first live context whose running camera has that exact tag, ignoring case. This includes suspended contexts. If a source camera only survives as a leaf of a blend, use `CCS.Dump.Tree` or `CCS.Dump.Stack`.

## Choosing the right tool

For a camera that jumps, start with **Debug Panel** to check for a transition, then use **Viewport Debug** to see where the camera and its targets are. Run `CCS.Dump.Camera` when you need to share the current state. For a quick check in a packaged Development build, use `showdebug camera`.

## See also

- [ShowDebug reference](../reference/debugging/showdebug.md) — full section-by-section breakdown of the `showdebug camera` overlay
- [Debug Panel & Dump Commands reference](../reference/debugging/debug-panel.md) — complete CVar table, output format details, and build-gating notes
- [Profiling & Performance](profiling.md) — using these tools alongside Unreal Insights for timing analysis
- [Adding a gizmo to a new node](../reference/debugging/debug-panel.md#adding-a-gizmo-to-a-new-node) — live and recorded debug drawing
