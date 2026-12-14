# Camera Patches

A Camera Patch runs its own graph on top of the running camera. The camera produces the base pose first, then each active Patch blends its result in layer order. Use one for recoil, a temporary zoom, or a keyed effect in Sequencer.

---

## Creating a Patch asset

In the Content Browser, right-click and choose **Composable Camera System → Composable Camera Patch**. The new `UComposableCameraPatchTypeAsset` opens in the same graph editor as a Camera Type.

![[assets/images/Pasted image 20260426203337.png]]

Wire the graph and expose parameters as you would for a regular camera. A Patch starts from the upstream pose, so use nodes that can modify it. Build validation reports incompatible nodes such as `RelativeFixedPoseNode`, `MixingCameraNode`, and `ViewTargetProxyNode`. Check **Build Messages** for disconnected nodes and unwired pins with defaults. Saving skips those connection warnings in UE's Message Log. Missing required inputs and invalid Patch settings still reach the validator.

### Patch-specific asset settings

In the asset's **Details** panel, expand **Patch** to configure the envelope, composition and lifetime.

| Field | Effect |
|---|---|
| `DefaultEnterDuration` | Fade-in time when no per-call override is set. |
| `DefaultExitDuration` | Fade-out time when no per-call override is set. |
| `DefaultEaseType` | Easing curve applied symmetrically to both the enter and exit ramps. |
| `DefaultLayerIndex` | Composition order (lower index runs first, same convention as GameplayCameras' StackOrder). |
| `DefaultSingleInstancePolicy` | How repeated activations of this asset interact on one manager. Defaults to `AllowMultiple`. |
| `DefaultExpirationType` | Which expiration channels are active by default (`Duration`, `Manual`, `Condition`, or any combination). |
| `DefaultDuration` | Seconds in Active phase before auto-expiry (only consulted when the Duration channel is enabled). |
| `RemainCondition` | Optional condition object. Each new instance gets its own copy. |

You can override timing, expiration channels, layer and concurrency per call. The asset supplies the ease curve and condition. The screenshot below shows an earlier layout without **Default Single Instance Policy** or **Remain Condition**.

![[assets/images/Pasted image 20260426203401.png]]

---

## Procedural shakes

Open **Noise & Shake** in the graph palette. Place a shake node after the nodes that establish the pose in a Camera Type, or connect it to **Start** in a Patch to trigger it independently.

| Node | When to use it | What to tune |
|---|---|---|
| **Perlin Noise Shake** | Irregular handheld sway or vibration | Enable axes, then set frequency and amplitude. Use 1–4 octaves. `Lacunarity` multiplies frequency and `Persistence` scales amplitude on each successive octave. |
| **Wave Oscillator Shake** | Footfalls, breathing or a rhythmic pulse | Choose Sine, Triangle, Sawtooth or Square. Set the initial phase per axis to stagger the peaks. |
| **Directional Kick Shake** | A single landing or hit | Set `KickTranslation`, `KickRotation` and `KickFOV`. `ImpulseWhip` moves out from zero. `InstantDisplacement` starts displaced, so use a short or zero enter duration. Raise `SpringFrequency` for a faster recovery or set `SpringDampingRatio` to 1 for a critically damped return. |

Location uses centimeters, rotation and FOV use degrees, and frequency uses Hz. Choose **Camera Local** for offsets relative to the shot, **World** for fixed axes, or **User Defined** with a reference rotation. The **Location Offset**, **Rotation Offset**, **FOV Offset** and **Normalized Intensity** outputs can drive other nodes.

For Perlin and Wave, drive **Amplitude Multiplier** and **Frequency Multiplier** from exposed parameters. Changing frequency preserves the current phase. Enable **Deterministic Seed** for repeatable noise or random starting phases across activations.

## Runtime path (Blueprint / C++)

Choose a Blueprint node by how the effect starts and stops.

| Gameplay event | Node | Result |
|---|---|---|
| A hit or a zoom with an explicit end | **Add Camera Patch** | A handle for a Patch in one camera context |
| A condition that you test every tick | [Request Camera Patch This Frame](#continuous-patches) | One continuous instance that fades when requests stop |
| An event at a world location | [Add World Camera Patch](#world-shakes) | **Affected Players** and an array of **Patch Handles** |

On all three nodes, select a **Patch Asset** directly on the node to see its required typed inputs. Right-click the node and choose **Add Override Pin** for optional parameters or variables. Connecting a runtime asset reference removes asset-specific pins.

### Adding a Patch

From Blueprint, use the **Add Camera Patch** node from `UComposableCameraBlueprintLibrary`:

```
AddCameraPatch(PlayerIndex, PatchAsset, ContextName, Params, [exposed parameter pins])
→ UComposableCameraPatchHandle
```

- **`PlayerIndex`** — which player controller's PCM to target (0 for single-player).
- **`PatchAsset`** — a `UComposableCameraPatchTypeAsset` reference.
- **`ContextName`** — leave at `None` for the active context, or name an existing context on the stack. An unknown name fails the request.
- **`Params`** — a `FComposableCameraPatchActivateParams` struct for per-call overrides.

![[assets/images/Pasted image 20260426203526.png]]

Check that the returned `UComposableCameraPatchHandle` is valid before using it. Store it in a Blueprint variable or a C++ `UPROPERTY` to query the phase, read the alpha or expire this instance later. The manager keeps the Patch running even if the handle is collected.

### Per-call parameter overrides (`FComposableCameraPatchActivateParams`)

Use the override toggles in `FComposableCameraPatchActivateParams` to replace individual asset settings.

| Override toggle | Field | Description |
|---|---|---|
| `bOverrideEnterDuration` | `EnterDuration` | Replace the asset's `DefaultEnterDuration`. Pass `0` for an instant fade-in. |
| `bOverrideExitDuration` | `ExitDuration` | Replace the asset's `DefaultExitDuration`. Pass `0` for an instant cut on expiry. |
| `bOverrideExpirationType` | `ExpirationType` | Override the expiration channel bitmask. |
| `bOverrideDuration` | `Duration` | Override the Active-phase duration in seconds. |
| `bOverrideLayerIndex` | `LayerIndex` | Override the composition layer index for this call. |
| `bOverrideSingleInstancePolicy` | `SingleInstancePolicy` | Choose how to handle a repeat request. |
| `bOverridePlaySpace` | `UserPlaySpaceRotation` | Set a world orientation for all procedural shake nodes in this Patch. |
| *(always used)* | `Scale` | Defaults to 1. World Patches multiply this value by distance attenuation first. From 0 to 1, the result scales the entire Patch's blend weight. Above 1, it amplifies only procedural shake amplitudes. |
| *(always used)* | `bExpireOnCameraChange` | Set to `true` to auto-expire when the Director's running camera changes. |

In **Make Composable Camera Patch Activate Params → Details → Pin Options**, check **As pin** to override a field. Clear the checkbox to use its asset default. The eye icon only changes visibility. The example below shows the duration and layer pins.

![[assets/images/Pasted image 20260426203620.png]]

### Repeated activations

The single-instance policy applies to explicit activations of the same asset on the same manager. Each context and each player's global manager has its own set of instances.

| Policy | Effect |
|---|---|
| `AllowMultiple` | Stack independent instances. |
| `RestartExisting` | Reset the graph and envelope in place. Use this to trigger another kick on every impact. |
| `IgnoreIfActive` | Keep an entering or active instance unchanged. **Add Camera Patch** returns a handle to that instance. A world request skips that listener. |
| `RefreshAndMaxScale` | Reset the active timer, retain the larger scale and resume a fading instance without restarting its graph. Useful for sustained vibration. |

### Continuous patches

For a sprint effect, create a Patch with **Wave Oscillator Shake**, expose **Frequency Multiplier**, then call **Request Camera Patch This Frame** from Tick while sprinting. Feed the player's speed ratio into the multiplier. Each request updates the same instance on that manager. The first application pass without a request starts the exit fade. Request it again during that fade to resume.

**Global Patch** is on by default, so the effect follows the player across context changes. Disable it to use **Context Name**. Polling has its own instance per asset and manager, separate from explicit adds. It needs no handle and replaces the Duration and Condition schedule. To fade out, stop calling the node. A request with zero scale still keeps it alive.

### World shakes

Call **Add World Camera Patch (Spatial Shake)** once at the event location. Each nearby local player who receives the Patch gets an instance on their global manager. **Affected Players** counts these players. **Patch Handles** contains one handle per accepted player. Cameras outside the radius when the event fires cannot join later. Requests rejected by `IgnoreIfActive` also have no entry.

Each frame, distance from the fixed **Epicenter** controls the strength for each accepted camera. With the default radii and linear **Falloff**, a camera at 550 cm gets half scale. Move it within 100 cm for full scale. At or beyond 1,000 cm the shake is silent, while the envelope and expiration timer continue. Returning before expiration restores the current distance factor. Set **Outer Radius** above **Inner Radius** and raise **Falloff** to 2 for a quadratic curve.

For an impact, add **Directional Kick Shake** to a timed Patch, set **Kick Translation X** to a positive value and enable **Orient Towards Epicenter**. The forward axis tracks the direction **from the epicenter to each camera**, pushing each view away from the event.

#### Stopping a world shake

For a machine that vibrates while powered, use a **Wave Oscillator Shake** Patch with **Manual** expiration.

1. On power-up, call **Add World Camera Patch** once. Promote **Patch Handles** to a Blueprint array variable.
2. On power-down, pass the saved array to **Expire World Camera Patch**. This reaches the original instances even if their players have changed contexts or left the radius.
3. Leave **Exit Duration Override** at −1 to use each instance's fade, set a duration in seconds, or use 0 for an immediate cut. To stop just one listener, pass one array element to **Expire Camera Patch**.

Use `AllowMultiple` and save a separate array per event to stop overlapping effects independently. `RestartExisting` and `RefreshAndMaxScale` reuse the instance and update its epicenter and radii, so older handles can still stop it. **Expire World Camera Patch** skips stale handles and instances reused by an ordinary global Patch.

#### Reusable shake sources

For a reusable emitter, add a **Composable Camera Shake Source** component to an actor. Assign the Patch, activation settings and exposed overrides in Details. Enable **Auto Start** for BeginPlay or call **Start Camera Shake** with a scale multiplier. **Start Camera Patch Shake** accepts an explicit asset and uses the configured parameter overrides only when the assets match. Moving the source affects subsequent triggers. **Stop All Camera Shakes** fades the component's tracked instances, or cuts them with **Immediate**. EndPlay requests an immediate stop.

### Patch lifecycle and expiration

The Director applies context Patches after evaluating the camera tree. The player camera manager (PCM) then applies global Patches. A global Patch can survive context changes.

**Expiration channels.** The `ExpirationType` bitmask on each instance controls when the Patch transitions to Exiting:

- `Duration` — the Patch automatically flips to Exiting after `Duration` seconds in the Active phase. Useful for any timed effect.
- `Manual` — use **Expire Camera Patch** for one handle or [**Expire World Camera Patch**](#stopping-a-world-shake) for a saved group. Useful when game state controls the effect's lifetime.
- `Condition` — assign a subclass of `UComposableCameraPatchConditionBase` to **Remain Condition**. Its `CanRemain(DeltaTime, UpstreamPose)` runs during the Active phase. Return `false` to start the exit fade. Without a condition object, the manager falls back to the asset's `CanRemain`.
- `bExpireOnCameraChange` — a per-call flag (not part of the bitmask). Set it in `FComposableCameraPatchActivateParams` to auto-expire the Patch when the Director switches to a different running camera.

Channels combine: `Duration | Manual` expires on whichever fires first. Multiple patches can be active simultaneously at different layers.

**Manual expiry.** Call **Expire Camera Patch** with the stored handle when the effect should end. Set `ExitDurationOverride` to −1 to keep the configured exit duration or 0 for an instant cut. The example below shows how to pass the handle. If you run both nodes immediately in sequence, the Patch expires before its first visible frame.

![[assets/images/Pasted image 20260426203716.png]]

**Soft expire-all.** Use **Expire All Patches on Context** for one active or named context. Global effects are managed separately. In C++, call `ExpireAll(ExitDurationOverride)` on the appropriate manager for a fade or `DestroyAll()` for immediate teardown.

![[assets/images/Pasted image 20260426203732.png]]

### Layer ordering

Within a runtime manager, Patches run from lowest to highest `LayerIndex`, with earlier additions first at the same index. Each Patch receives the previous layer's output. Put a hit reaction at layer 0 and zoom at layer 1 to apply zoom after the hit reaction. Global Patches always run after context Patches, regardless of layer.

---

## Sequencer timeline path

Use the Sequencer track when you want to time an effect, key its parameters, and preview it in the editor viewport.

### Setup

1. Open a **Level Sequence** that contains (or spawns) an `AComposableCameraLevelSequenceActor` with a `UComposableCameraLevelSequenceComponent`.
2. In the Sequencer toolbar, choose **+ Add → Composable Camera Patch Track**. This adds a root track.
3. Move the playhead to the start of the effect and click **+ Section**. You can also drag a Patch asset into Sequencer to create a section with the asset assigned.

![[assets/images/Pasted image 20260426204023.png]]

### Configuring a section

Select the section and open its **Details panel**:

- **Patch Asset** — assign a `UComposableCameraPatchTypeAsset`. The Parameters and Variables bags in the section update automatically to reflect the asset's exposed surface.
- **Params** — set the layer, scale, play space and envelope overrides here. The section range controls lifetime. Each overlapping section has its own evaluator.
- **Parameters / Variables** — static default values for each exposed parameter or variable. These are the fallback when no keyframe channel exists for a parameter.
- **Target Actor Binding** — use the picker to select the `AComposableCameraLevelSequenceActor` in this sequence. Although the field is under **Editor Preview**, it is required for both scrubbing and playback. The section skips frames where the binding cannot resolve to a Level Sequence component.

![[assets/images/Pasted image 20260426204058.png]]

### Envelope from section easing

Drag the **Easing** handles at each end of the section to shape the fades. Each end uses the corresponding duration override first, then a nonzero section easing duration, then the asset default. To force an instant cut, enable the override and set it to zero.

### Keying parameter channels

Exposed parameters on the Patch asset can be promoted to keyable channels:

1. Right-click the section row in Sequencer.
2. Under **Camera Parameters** (or **Camera Variables**), click the parameter you want to key.
3. The parameter is promoted to a channel — it now appears as a sub-row under the section, just like a material parameter on a Material Parameter Track.
4. Set keyframes normally. The channel takes priority over the bag default value for that parameter on every frame.

Set constant values in Details and give a channel to each parameter you want to animate.

### Editor preview vs. PIE

**Editor preview** applies the Patch to the bound actor's CineCamera. The playhead, section range and easing determine envelope alpha, so you can inspect either fade by scrubbing backward or forward.

![[assets/images/patch_preview.gif]]

**PIE** uses the same overlay path. The Level Sequence component applies overlays in layer order before projecting the final pose to the CineCamera. Switching the Patch asset or rebuilding its graph refreshes the evaluator. Changing the binding removes the previous actor's overlay.

![[assets/images/patch_pie.gif]]

Target the bound actor on the **Camera Cuts** track to see its patched view during playback.

---

## Debug observability

Enable the [Debug Panel](../reference/debugging/debug-panel.md) and its Patch rows.

```
CCS.Debug.Panel 1
CCS.Debug.Panel.Patches 1
```

Look under **Actions · Patches · Logs** for the active context (`CTX`), player (`GLOBAL`) and Sequencer (`SEQ`) rows. For world shakes, compare distance attenuation (`Attn`) with envelope alpha. A `GLOBAL` row with alpha 1 and `Attn` 0 can mean the camera left the radius while the Patch remains active.

For an individual runtime Patch, query **Get Patch Phase** and **Get Patch Alpha** with its handle. Alpha is independent of **Scale** and distance. Use `CCS.Dump.Patches` for a text snapshot or `stat CCS` for the `PatchManager Apply` and `Patch TickEvaluator` cycle counters.

---

## Common patterns

**Hit reaction.** `Duration`-expiring Patch, `EnterDuration` ≈ 0 (instant snap), `ExitDuration` ≈ 0.2s. Triggered by a gameplay event. No handle storage needed.

**ADS zoom overlay.** `Manual`-expiring Patch, `bExpireOnCameraChange = true`. Store the handle in a component variable. Call `AddCameraPatch` on ADS enter, `ExpirePatch` on ADS exit. The `bExpireOnCameraChange` flag is a safety net — if the player dies mid-ADS the Patch expires cleanly without leaking.

**Condition-gated effect.** In a **Remain Condition** Blueprint, return `false` from `CanRemain` when the upstream FOV falls below 30°. Enable the Condition channel on the Patch.

**Cinematic lens push.** Expose the FOV input in a Patch, bind the section to the Level Sequence actor and key the FOV channel. Drag the section's easing handles to adjust the fades.

**Stacked overlays.** Two or more simultaneous Patches at different layer indices. The lower layer's output is the upper layer's input — the overlay composition is well-defined and deterministic.

---

For the full C++ API reference, see [Reference → Camera Patch Catalog](../reference/patches.md). For the enum / struct API pages, see [`UComposableCameraPatchManager`](../reference/api/uobjects-other/UComposableCameraPatchManager.md), [`UComposableCameraPatchHandle`](../reference/api/uobjects-other/UComposableCameraPatchHandle.md), and [`UComposableCameraPatchTypeAsset`](../reference/api/data-assets/UComposableCameraPatchTypeAsset.md).
