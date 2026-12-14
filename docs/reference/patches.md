# Camera Patch Catalog

Camera Patches layer temporary effects onto a camera pose. Each Director applies its context Patches after the camera tree. The Player Camera Manager (PCM) then applies its global Patches. See [Camera Patches](../user-guide/concepts/patches.md) for the lifecycle and composition model.

---

## `UComposableCameraPatchTypeAsset`

Author a Patch in the same graph editor as a Camera Type. `UComposableCameraPatchTypeAsset` derives from `UComposableCameraTypeAsset`, and `AddCameraPatch` requires the Patch type.

| Field | Type | Purpose |
|---|---|---|
| `DefaultEnterDuration` | `float` | Fade-in duration used when `AddPatch` doesn't override it. |
| `DefaultExitDuration` | `float` | Fade-out duration. |
| `DefaultEaseType` | `EComposableCameraPatchEase` | Symmetrical easing curve for both enter and exit ramps. |
| `DefaultLayerIndex` | `int32` | Composition order (lower runs earlier, matching GameplayCameras' StackOrder). |
| `DefaultSingleInstancePolicy` | `EComposableCameraPatchSingleInstancePolicy` | Controls repeated activations on the same manager. |
| `DefaultExpirationType` | `uint8` (bitmask) | Which expiration channels are active by default. |
| `DefaultDuration` | `float` | Seconds in Active phase before auto-expiry (Duration channel only). |
| `RemainCondition` | `UComposableCameraPatchConditionBase` | Condition object duplicated for each new or restarted instance. |

Implement `CanRemain(DeltaTime, UpstreamPose)` in a Blueprint or C++ [condition](api/uobjects-other/UComposableCameraPatchConditionBase.md) subclass and enable the Condition channel. Each copy can hold its own state and access its world. The asset's `CanRemain` is the fallback.

**C++ reference:** [`UComposableCameraPatchTypeAsset`](api/data-assets/UComposableCameraPatchTypeAsset.md)

---

## `UComposableCameraPatchManager`

Use `Director->GetPatchManager()` for a context or `PCM->GetGlobalPatchManager()` for the player. Layers sort in ascending order within each manager, with earlier additions first for ties.

| Method | Purpose |
|---|---|
| `AddPatch(Asset, Params, ParameterBlock)` | Activate a Patch or reuse an instance according to policy. Check for a null handle, including when Duration is enabled without a finite, positive duration. |
| `RequestPatchThisFrame(Asset, Params, ParameterBlock)` | Create or update one continuous instance per asset. Skipping a request starts the exit on the next application pass. |
| `ExpirePatch(Handle, ExitDurationOverride)` | Begin exit for an instance owned by this manager. Repeating the call during exit leaves the ramp unchanged. |
| `Apply(DeltaTime, InputPose)` | Per-frame application pass. Advances patch envelopes, checks expiration, ticks evaluator cameras with the upstream pose, and returns the blended output pose. |
| `DestroyAll()` | Tear down all instances immediately and invalidate in-flight activations. A context pop can defer teardown while a transition still references the source. |
| `ExpireAll(ExitDurationOverride)` | Soft expire all active patches via the normal envelope ramp. |
| `ApplyParameterBlockToActivePatch(Handle, Block)` | Change inputs for a runtime Patch owned by this manager while entering or active. |

`Apply` evaluates a snapshot of the current instances. New instances added by a callback join the next pass. Recursive calls on the same manager return the input pose unchanged. If initialization resets the manager or a restart removes its own instance, callers may receive a null handle.

**C++ reference:** [`UComposableCameraPatchManager`](api/uobjects-other/UComposableCameraPatchManager.md)

---

## `UComposableCameraPatchHandle`

*Runtime. Caller-facing opaque handle.*

Pass the handle returned by `AddPatch` to `ExpirePatch` to retire the Patch. The handle holds a weak reference to the instance. `IsActive()` remains true through the exit fade. `GetAlpha()` returns the envelope value before scaling and `GetElapsedTime()` reports time spent in the Active phase.

!!! warning "GC lifetime"
    Store the handle in a Blueprint variable or C++ `UPROPERTY` to keep access to an individual instance. The manager can still expire the instance if the handle is collected.

**C++ reference:** [`UComposableCameraPatchHandle`](api/uobjects-other/UComposableCameraPatchHandle.md)

---

## Patch lifecycle types (`ComposableCameraPatchTypes.h`)

### `EComposableCameraPatchPhase`

| Value | Meaning |
|---|---|
| `Entering` | Alpha ramping toward 1 over `EnterDuration`. |
| `Active` | Alpha == 1. Expiration channels evaluated each frame. |
| `Exiting` | Alpha ramping from its value at expiration to 0 over `ExitDuration`. |
| `Expired` | Terminal. Removed by `PatchManager::Apply` at end of frame. |

### `EComposableCameraPatchExpirationType` (bitmask)

| Bit | Channel |
|---|---|
| `Duration` | Auto-expires after N seconds in Active phase. |
| `Manual` | Use `ExpireCameraPatch` for one handle or `ExpireWorldCameraPatch` for a group of world Patch handles. |
| `Condition` | Expires when the condition object's `CanRemain()` or its asset fallback returns false. |

Enable multiple channels to start the exit as soon as any one fires.

### `EComposableCameraPatchEase`

`Linear`, `EaseIn`, `EaseOut`, `EaseInOut`, `Smooth` — applied symmetrically to both the enter and exit alpha ramps.

### `FComposableCameraPatchActivateParams`

Use the corresponding `bOverride*` flag to override timing, expiration channels or layer per call. In Blueprint, select the Make Struct node and use **Details → Pin Options → As pin** to toggle the override. Clear the checkbox to use the asset default. The eye icon only changes visibility.

- `Scale` is the base intensity. World Patches multiply it by current distance attenuation. From 0 to 1 the resulting scale multiplies the envelope weight. Above 1, only the procedural shake amplitudes increase.
- `bOverridePlaySpace` supplies `UserPlaySpaceRotation` to procedural shake nodes.
- `bExpireOnCameraChange` requests exit when the running camera differs from the one at activation. This check runs in the Active phase.
- `bOverrideSingleInstancePolicy` selects `AllowMultiple`, `RestartExisting`, `IgnoreIfActive` or `RefreshAndMaxScale` for explicit adds. See [Repeated activations](../user-guide/camera-patches.md#repeated-activations). On an ignored request, `WasRequestIgnored()` identifies a handle to the original instance. Leave cleanup to its owner.

## Spatial and continuous effects

| API | Use |
|---|---|
| `RequestCameraPatchThisFrame` | [Update a continuous Patch](../user-guide/camera-patches.md#continuous-patches) on the player or a context. The Blueprint node defaults to global. |
| `AddWorldCameraPatch` | [Trigger a spatial Patch](../user-guide/camera-patches.md#world-shakes) on each accepted local player's global manager. Return the affected count. |
| `AddWorldCameraPatchWithHandles` | Pass a C++ output array pointer to collect one handle per accepted player. The function resets the array on every call, including rejected requests. The Blueprint node uses `AddWorldCameraPatchAndGetHandles` when **Patch Handles** is connected. |
| `ExpireWorldCameraPatch(PatchHandles, ExitDurationOverride)` | [Stop a saved group](../user-guide/camera-patches.md#stopping-a-world-shake) by instance identity, regardless of current range. Invalid, ignored, expired and non-world handles are skipped. A negative override uses each instance's exit duration. Zero cuts immediately. |
| [`UComposableCameraShakeSourceComponent`](api/uobjects-other/UComposableCameraShakeSourceComponent.md) | Trigger at the component location with `StartCameraShake` or `StartCameraPatchShake`. `StopAllCameraShakes` stops the tracked instances. |

The source's [`ShakeConfig`](api/structs/FComposableCameraShakeSourceConfig.md) holds the Patch asset, activation parameters and typed overrides. Use `ComputeAttenuationFactor(Location)` to check a listener against the component's current location. Each trigger fixes its own epicenter.

The initial distance check selects listeners. Each subsequent `Apply` samples the incoming global pose before any global layer modifies it. At or beyond `OuterRadius`, attenuation is zero even if `InnerRadius` equals or exceeds it. Otherwise the factor is 1 through `InnerRadius`, then `((OuterRadius - distance) / (OuterRadius - InnerRadius)) ^ Falloff`. At zero attenuation the manager skips the graph tick and continues the envelope and expiration checks.

---

## Sequencer integration

### `UMovieSceneComposableCameraPatchTrack`

Root-level (no object binding) Sequencer track. Each section represents one Patch activation window. Multi-row supported for stacking overlapping patches in the same track. Modeled on `UMovieSceneCVarTrack`.

### `UMovieSceneComposableCameraPatchSection`

Each section holds an asset, activation settings, and a parameter bag. It derives from `UMovieSceneParameterSection`. To key an exposed parameter, right-click and choose **Camera Parameters → X**. Keyed values take priority over bag defaults, then asset defaults.

`TargetActorBinding` must resolve to a Level Sequence actor with a `UComposableCameraLevelSequenceComponent` in both preview and playback. The section supplies a separate overlay on that actor's CineCamera. The player and context Patch managers run independently.

**C++ references:** [`UMovieSceneComposableCameraPatchTrack`](api/uobjects-other/UMovieSceneComposableCameraPatchTrack.md) · [`UMovieSceneComposableCameraPatchSection`](api/uobjects-other/UMovieSceneComposableCameraPatchSection.md)

---

## Patch envelope math (`ComposableCameraPatchEnvelope.h`)

Two pure functions in `UE::ComposableCameras::PatchEnvelope`:

- **`ApplyEase(Ease, t)`** — canonical single implementation of the 5-curve ease shapes. Both the stateful runtime path and the stateless Sequencer-preview path call this to stay in sync.
- **`ComputeStatelessAlpha(CurrentFrame, SectionStart, SectionEnd, EnterDurationSeconds, ExitDurationSeconds, Ease, TickRate)`** — used by the Sequencer editor preview so scrubbing backwards correctly shows the fade-out without requiring a live stateful phase machine.
