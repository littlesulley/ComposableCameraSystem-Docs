# Debug Panel & Dump Commands

Inspect a live camera in the editor, draw debug overlays in gameplay, or copy a snapshot of camera state. See the [debugging guide](../../user-guide/debugging.md) for when to use each tool.

---

## Runtime Previewer

In the Camera Type Asset editor, open **Window → Runtime Previewer**. During PIE, choose a live camera from the toolbar's **Debug** picker. The docked preview shows the camera's pose and frustum relative to the controlled pawn.

![[assets/images/Pasted image 20260603154605.png]]

*The lower-right tab shows the pawn and camera frustum. This older capture shows a single Camera Tag in Details. Current assets use Camera Tags.*

Mouse input moves the preview's observer camera. The preview mirrors the pawn's skeletal pose when it can, otherwise it displays a static or fallback mesh. The tab reports one of four states.

| Status | Meaning |
|---|---|
| `NoPIE` | PIE/SIE is not running. |
| `NoCamera` | No matching camera is selected or the selected camera has no valid snapshot yet. |
| `NoPawn` | The bound runtime camera cannot resolve a controlled pawn. |
| `Live` | Pawn proxy and camera relation are updating from the bound runtime camera. |

The widget releases preview actors before its preview scene is destroyed. Runtime Previewer code lives in the editor module and is not present in cooked builds.

---

## Runtime Graph Inspector

The Camera Type Asset editor registers an editor-only Runtime Debug tab and augments graph-node tooltips while PIE is running. Both read `UComposableCameraInstance::SnapshotDebugState()` from the selected PIE instance. The editor matches camera nodes by `NodeIndex`. Compute nodes use a separate index space and do not receive these per-frame camera entries. Each entry includes:

| Field | Purpose |
|---|---|
| `NodeDisplayName` | Human-readable runtime node label. |
| `NodeIndex` | Index in the type asset's `NodeTemplates` array. |
| `bWasTicked` | Whether the node ticked in the captured frame. |
| `PoseAfterNode` | Cumulative pose immediately after the node completed. |
| `ParameterValues` | Formatted runtime values for declared pins and editable node properties. |
| `OutputPinValues` | Formatted output-pin values from the runtime data block. |

The graph overlay uses this data to distinguish active and idle nodes and to populate hover cards. Modifier-owned fields intentionally report the runtime property value after modifier application, because checked modifier properties outrank pin auto-resolution during the activation.

The Runtime Debug tab can focus the selected node from the hover card. Pinned hover cards detach from Slate's reusable tooltip host and remain visible as independent inspectors until closed.

Runtime graph inspection is editor-only and is not compiled into cooked builds.

---

## Debug Panel (`FComposableCameraDebugPanel`)

### Activation

Use `CCS.Debug.Panel 1` or **Camera HUD** in the Edit Window's **Debugging** page. CCS mounts a Slate overlay in each game viewport and resolves its camera manager in that viewport's world. A missing-manager message in one PIE client is a reason to check that client's player controller and camera manager settings.

| Console variable | Default | Effect |
|---|---|---|
| `CCS.Debug.Panel` | `0` | Show the main cards on the left. |
| `CCS.Debug.Panel.Blur` | `1` | Blur the scene behind cards. Use `0` for translucent cards without blur. |
| `CCS.Debug.Panel.Width` | `0.27` | Desired width of each column as a fraction of the viewport, clamped to 0.15–0.60. |
| `CCS.Debug.Panel.Page` | `0` | Select an overflow page. The first page is index 0 and the badge counts from 1. |
| `CCS.Debug.Panel.Legend` | `1` | Show color keys for enabled, relevant viewport gizmos. |
| `CCS.Debug.Panel.Warnings` | `1` | Show recent warnings and errors. |
| `CCS.Debug.Panel.Patches` | `1` | Include active director, global and Sequencer patch rows. |
| `CCS.Debug.Panel.PoseHistory` | `0` | Show six history plots on the right, independently of the main cards. |
| `CCS.Debug.Panel.PoseHistory.Width` | `0.23` | Desired fraction of viewport width for history, clamped to 0.15–0.50. |
| `CCS.Debug.Panel.PoseHistory.Freeze` | `0` | Stop adding samples to the history shared with the 3D trail. |

When vertical space runs out, cards flow into a second column if space permits, then onto more pages. If a card itself is clipped, enlarge the viewport or run the corresponding dump command. Turn both `CCS.Debug.Panel` and `CCS.Debug.Panel.PoseHistory` off to remove the overlay. Shipping builds omit it.

### Current Pose and Pose History

**Pos** and **Rot** show the player camera manager's output. The right column shows effective FOV or orthographic width, projection mode and aspect ratio. **Lens** shows aperture, focus, ISO and focal length when applicable. If the pose drives neither physical settings nor exposure, **Lens (Cine)** reads the view target's Cine Camera component when available. Otherwise the lens row is hidden.

**Pose History** holds up to 120 frames, about two seconds at 60 fps. The plots show X/Y/Z and pitch/yaw/roll. Vertical marks indicate changes in the active context. Hover over the plot to inspect that sample's values, elapsed game time back from the newest sample, FOV and context. See [Catch a one-frame pop](../../user-guide/debugging.md#catch-a-one-frame-pop).

### Context Stack & Blend Tree

`Stack: 2 (+1)` means two live contexts and one pending destruction. Look for `ACTIVE`, `BLENDING`, `SUSPENDED` and `PENDING` beside context names. `LEAF` is a camera, `REF` references another director's tree and `BLEND` combines the `from` and `to` branches. The progress percentage and inline weight curve help distinguish transition time from blend weight.

The optional **AutoDir** row reports the asset, active rule with priority, pending rule with elapsed time when applicable, and aggregated tags. Use `CCS.Dump.Stack` for a copy of this information.

### Running Camera · Nodes

This card follows the camera's execution chain, including variable writes. It shows node outputs, tags, parameters, variables, the execution count, runtime data size in bytes and remaining lifetime for a transient camera. Use `CCS.Dump.Camera` for named pin values and the effect of each node on the pose.

### Modifiers · By Target Node

Each group is an exact node class. Check camera tags, candidate scope, priority (`P`) and mode (`Reactivate` or `InPlace`). Read the property rows below the candidates to see which asset owns each value. In-place transitions show phase, progress and values where available. A property can still be in `EXIT` after its candidate is removed.

| Status | Meaning |
|---|---|
| `ACTIVE` | Selected for all eligible properties. |
| `PARTIAL` | Selected for some properties. The fraction shows how many it owns. |
| `UNSUPP` | The custom modifier cannot run in place. |
| `SHADOW` | Another candidate won by priority or registration order. |
| `FILTER` | The camera's tags did not match the query. |
| `NO NODE` | This camera has no exact target node class. |
| `DEAD` | A stored asset or modifier is no longer valid. |

### Actions · Patches · Logs

This card and the modifier card hide automatically when empty.

- **Actions** show `PRE CAM`, `PRE NODE`, `POST NODE` or `POST CAM`, the action name, `curr` or `persist` scope, target and expiration. `MissingTarget` flags a node-scoped action without a target class.
- **Patches** show phase (`ENTER`, `ACTIVE`, `EXIT` or `EXPIRED`), asset, layer, timing and expiration. `[CTX L0]` means layer 0 on the active context. `GLOBAL` marks the player's global manager. `SEQ` marks a Sequencer overlay and can include the host actor. Each instance has its own row. For world shakes, read envelope `α` and distance factor `Attn` separately.
- **Logs** show the newest four captured warnings or errors with age and repeat count. The log capture retains 16 entries from `LogComposableCameraSystem` and `LogComposableCameraSystemEditor`. Repeated messages with the same category and verbosity share one entry.

---

## Viewport Debug (`FComposableCameraViewportDebug`)

### Activation

```
CCS.Debug.Viewport 1                      ← master switch (frustum + per-node gizmos)
CCS.Debug.Viewport 0                      ← off (default)
CCS.Debug.Viewport.AlwaysShow 1           ← force frustum even while possessing
CCS.Debug.Viewport.Trail 1                ← draw the camera path from pose history
CCS.Debug.Viewport.Nodes.All 1           ← OR-enable all node gizmos
CCS.Debug.Viewport.Transitions.All 1     ← OR-enable all transition gizmos
```

The trail draws up to 120 frames of positions with facing ticks and a sphere at each change of context. It requires the master switch and a running camera. It can run with the HUD hidden. Use `CCS.Debug.Panel.PoseHistory.Freeze 1` to hold the path and `0` to resume capture.

The HUD legend shows enabled gizmos for nodes on the running camera and active transitions in the current context. Enable a specific gizmo or its matching `*.All` switch. **Source Pose** and **Target Pose** appear when a relevant transition can draw.

Per-node gizmos (all default 0):

| CVar | Node |
|---|---|
| `CCS.Debug.Viewport.PivotOffset` | `PivotOffsetNode` |
| `CCS.Debug.Viewport.LookAt` | `LookAtNode` |
| `CCS.Debug.Viewport.CollisionPush` | `CollisionPushNode` |
| `CCS.Debug.Viewport.Spline` | `SplineNode` |
| `CCS.Debug.Viewport.PivotDamping` | `PivotDampingNode` |
| `CCS.Debug.Viewport.PivotLookAhead` | `PivotLookAheadNode` |
| `CCS.Debug.Viewport.LockOnAimPoint` | `LockOnAimPointNode` |
| `CCS.Debug.Viewport.ReceivePivotActor` | `ReceivePivotActorNode` |
| `CCS.Debug.Viewport.RelativeFixedPose` | `RelativeFixedPoseNode` |
| `CCS.Debug.Viewport.OcclusionFade` | `OcclusionFadeNode` |
| `CCS.Debug.Viewport.VolumeConstraint` | `VolumeConstraintNode` |
| `CCS.Debug.Viewport.FocusPull` | `FocusPullNode` |
| `CCS.Debug.Viewport.HitchcockZoom` | `HitchcockZoomNode` |
| `CCS.Debug.Viewport.Spiral` | `SpiralNode` |
| `CCS.Debug.Viewport.ScreenSpacePivot` | `ScreenSpacePivotNode` |
| `CCS.Debug.Viewport.ScreenSpaceConstraints` | `ScreenSpaceConstraintsNode` |
| `CCS.Debug.Viewport.CompositionFraming` | `CompositionFramingNode` |

For a single transition, append its name to `CCS.Debug.Viewport.Transitions.` and set it to `1`, for example `CCS.Debug.Viewport.Transitions.CompositionPreserving 1`. The available suffixes are `Linear`, `Smooth`, `Ease`, `Cubic`, `Inertialized`, `Cylindrical`, `Spline`, `PathGuided`, `DynamicDeocclusion` and `CompositionPreserving`. Each defaults to `0`.

### Rendering pathway

`FComposableCameraViewportDebug` uses a core ticker and sends `DrawDebug*` calls to the world's `LineBatcher`. Every viewport showing that world can draw the gizmos, including the editor viewport after F8 eject.

### Frustum auto-hide

The frustum (drawn at the near plane) occludes the scene when the player is viewing through the camera. Auto-hide logic:

- In editor builds: frustum only fires when `GEditor->bIsSimulatingInEditor` is true (F8 eject / Simulate mode).
- In non-editor builds: frustum always fires when the master CVar is on.
- `CCS.Debug.Viewport.AlwaysShow 1`: bypasses the auto-hide in editor builds.

### Adding a gizmo to a new node

Override `OnDrawDebug(FComposableCameraDebugDrawSink& Draw, bool bViewerIsOutsideCamera) const` on the native node evaluator. For a UObject node using the compatibility evaluator, override `DrawNodeDebug` on the node. Guard the debug implementation with `#if !UE_BUILD_SHIPPING` and register a per-node console variable under `CCS.Debug.Viewport`.

```cpp
if (CVarShowMyNodeGizmo.GetValueOnGameThread() == 0 &&
    !FComposableCameraViewportDebug::ShouldShowAllNodeGizmos() &&
    !Draw.ShouldForceDrawAllNodeGizmos())
{
    return;
}
```

Emit the primitives through `Draw`. The third check lets Rewind capture the gizmo even when live switches are off. Use `bViewerIsOutsideCamera` to gate geometry that would block the player's own view. For transitions, use the corresponding `ShouldShowAllTransitionGizmos()` and `ShouldForceDrawAllTransitionGizmos()` checks.

### `DrawSolidDebugSphere`

For a labeled marker at a resolved world position, use the sink inside the debug override.

```cpp
Draw.DrawSphere(Center, 12.f, FColor::Yellow, 100, SDPG_Foreground,
                true, 12, 0.f, TEXT("Pivot"));
```

The live sink's `DrawSolidDebugSphere` helper draws a translucent wireframe. Its alpha argument overrides the color's alpha, and the segment count is clamped to 4–32. Use `SDPG_Foreground` for a marker visible through meshes, or `SDPG_World` for depth testing.

---

## Rewind Debugger Trace Playback

CCS editor builds register a Rewind Debugger extension and a trace analyzer/provider pair. When a Rewind recording starts, the extension toggles the `ComposableCameraSystemChannel` trace channel on; when recording stops, it toggles the channel off. Non-editor, Test, and Shipping targets compile the CCS Rewind trace writer path out.

In editor builds with trace support, `CCS.Debug.Trace 1` enables the camera trace channel for background tracing. Rewind manages the channel automatically for recordings. In playback, open **Composable Camera** to inspect context and camera segments, stack depth badges and the transition weight curve. **Composable Camera Frame State** compares the recorded CCS pose, projection status and rendered view at the scrub cursor.

The recording contains two streams.

| Stream | Source | Contents |
|---|---|---|
| Active camera | Player camera manager | Rendered camera pose, view target, camera component, player controller, pawn, and source kind. This is the authoritative historical camera pose. |
| CCS evaluation | Gameplay PCM or `UComposableCameraLevelSequenceComponent` | CCS pose, camera type asset, context, stack depth, transition name and weight when available, projection status, source object identity and serialized debug primitives. This is the authoritative source for CCS node and transition gizmos. |

During playback, the extension queries the selected Rewind target, finds the active-camera frame for the current trace time, then attaches a compatible CCS evaluation frame. Gameplay playback matches the same PCM/player identity; Level Sequence playback matches the LS source object/view-target path. Native non-CCS camera frames can still show the active camera pose but have no CCS gizmos.

Recorded primitives are emitted through `FComposableCameraDebugDrawSink` during evaluation. The capture sink forces all 3D node and transition gizmos, so Rewind playback can show useful history even when live `CCS.Debug.Viewport.<Node>` CVars were disabled while recording. The live sink keeps normal CVar behavior.

Primitive playback uses the same color constants and legend metadata as live viewport debug. Sphere labels are recorded as short `FName` values and drawn through the Rewind Canvas pass, not as persistent HUD debug strings, so scrubbing does not leave stale labels behind.

---

## Shot Zone Overlay (`FComposableCameraShotZoneOverlay`)

Run `CCS.Debug.Viewport.ShotZones 1` to see the active Composition Framing Shot in screen space. This switch defaults to `0` and works independently of the 3D viewport switch. The overlay checks both native evaluators and UObject nodes, filters by viewport world and, when available, checks the active view target to exclude background Sequencer cameras.

- Use `AnchorAtScreen` for Placement or `LookAtAnchor` for Aim and provide a resolvable anchor.
- The disc marks the authored screen position. Enabling zones adds a dead-zone outline, a translucent soft ring and a separate projected marker when the anchor is in front of the camera.
- If nothing appears, enable `CCS.Debug.Viewport.ShotZones.Diagnostics 1` while Shot Zones is on. A crosshair and the active count, controller and canvas size confirm that the overlay is drawing. The count precedes world and target filtering.

## Dump Commands (`CCS.Dump.*`)

Runtime dumps write to `LogComposableCameraSystem` at Display verbosity and copy the same text to the clipboard. They are unavailable in Shipping. Each command first checks the world where you invoked it, then looks for a PIE or Game world with a CCS player camera manager. If no manager is available it logs a warning.

### `CCS.Dump.All`

Use this for a bug report. It captures the world, active context, view target and final pose, then the stack, active camera (when present), patches, effective modifier ownership and registration order, and action hooks, targets and durations. Compare the world in the header with your intended PIE client.

### `CCS.Dump.Stack`

Shows live depth and pending count, followed by an Auto-Director summary when available. The arrow identifies the active context. Each live entry includes its running camera, last pose, evaluation tree and patches. Pending entries appear by name at the end.

### `CCS.Dump.Tree`

Shows the active director's running camera, last pose, flattened tree and patches. Use this to inspect the source and target of a blend, including branches with no direct camera tag lookup.

### `CCS.Dump.Patches`

The HUD, `CCS.Dump.Patches` and the **All Active Patches** section of `CCS.Dump.All` use the same capture. Rows appear in scope order, with `[Ctx]` for the active context, `[Global]` for the player and `[Seq]` for Sequencer overlays in this world. Use `CCS.Dump.Tree` to isolate the active director.

For a [world shake](../../user-guide/camera-patches.md#world-shakes), `a=1.00` and `attn=0.50` mean a full envelope and half the requested scale at the current distance. Moving outside the radius can reduce `attn` to zero while the Patch stays active. Read `exp=DMC` as duration, manual and condition channels. `+CamChange` indicates expiration on camera change.

### `CCS.Dump.Camera [tag]`

With no argument the command dumps the active context's running camera. A tag selects the first live context whose running camera has that exact tag, ignoring case. For example, `CCS.Dump.Camera Gameplay.ThirdPerson.Follow` can match any entry in the camera's tag container. Pending contexts and cameras reachable only through a blend leaf are skipped.

The dump lists the instance, class, tags, pose, elapsed and total transient lifetime when applicable, execution steps, parameter and variable values, and runtime data size. Read a node's entries as follows.

| Entry | Meaning |
|---|---|
| `dPose` | Nonzero position, rotation or effective FOV changes captured across the tick. A missing row alone cannot tell you whether the node ran. |
| `<- [wire]` | Input reads an upstream output. |
| `<- [param]` | Input reads an exposed parameter. |
| `<- [override]` | Input has an authored default override. Plain C++ defaults are omitted. |
| `PinName = value` | Output value from the runtime data block. |
| `-> set` | Variable write in the execution chain. |

Use the HUD's modifier property rows to see whether another asset owns an input. A dump's source label describes its data binding.

---

## Editor Dump Command (`CCS.Editor.Dump.Graph`)

Editor-only command (stripped in Shipping). Available in the editor Output Log console when at least one Camera Type Asset editor is open.

```
CCS.Editor.Dump.Graph
```

Iterates every currently-open Camera Type Asset editor via `UAssetEditorSubsystem::GetAllEditedAssets()` and dumps the full graph state for each asset to `LogComposableCameraSystemEditor` at Display verbosity **and** copies the output to the system clipboard.

**Contents of each dump:**

| Section | What is captured |
|---|---|
| Asset | Package, class, camera tags, build status and message count |
| Node templates | Class and position when available |
| Compute templates | Class, position |
| Pin connections | All `FComposableCameraPinConnection` entries |
| Exec chains | `ExecutionOrder`, `FullExecChain`, `ComputeExecutionOrder`, `ComputeFullExecChain` |
| Exposed parameters | Name, type, target node and pin, required flag |
| Internal / exposed variables | Name, GUID, type, initial value and per-frame reset flag |
| Variable node records | Per-variable-node GUID mapping + wired pins |
| Default transitions | `EnterTransition` and `ExitTransition` classes |

If a graph looks different after saving and reopening, compare dumps from before and after. Paste the difference into a bug report.

---

## See also

- [User Guide → Debugging](../../user-guide/debugging.md) — choosing a tool and inspecting a frame
- [ShowDebug reference](showdebug.md) — section-by-section breakdown of `showdebug camera`
- [Custom Nodes](../../extending/custom-nodes.md) — authoring and testing a node
- [Profiling & Performance](../../user-guide/profiling.md) — using debug tools alongside Unreal Insights
