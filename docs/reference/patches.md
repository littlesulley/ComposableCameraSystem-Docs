# Camera Patch Catalog

Camera Patches layer temporary effects onto a camera pose. The Director evaluates the base pose first, then runs each active Patch graph in layer order. See [Camera Patches](../user-guide/concepts/patches.md) for the lifecycle and composition model.

---

## `UComposableCameraPatchTypeAsset`

*Concrete. Blueprintable.*

Author a Patch in the same graph editor as a Camera Type. `UComposableCameraPatchTypeAsset` derives from `UComposableCameraTypeAsset`, and `AddCameraPatch` requires the Patch type.

| Field | Type | Purpose |
|---|---|---|
| `DefaultEnterDuration` | `float` | Fade-in duration used when `AddPatch` doesn't override it. |
| `DefaultExitDuration` | `float` | Fade-out duration. |
| `DefaultEaseType` | `EComposableCameraPatchEase` | Symmetrical easing curve for both enter and exit ramps. |
| `DefaultLayerIndex` | `int32` | Composition order (lower runs earlier, matching GameplayCameras' StackOrder). |
| `DefaultExpirationType` | `uint8` (bitmask) | Which expiration channels are active by default. |
| `DefaultDuration` | `float` | Seconds in Active phase before auto-expiry (Duration channel only). |

Override `CanRemain(DeltaTime, UpstreamPose)` in a Blueprint subclass to implement per-frame Condition-channel expiration (e.g. "stop this recoil overlay when the player's FOV drops below 30°").

**C++ reference:** [`UComposableCameraPatchTypeAsset`](api/data-assets/UComposableCameraPatchTypeAsset.md)

---

## `UComposableCameraPatchManager`

*Runtime. Director-scoped.*

Each Director creates its own manager to track active patches and apply them in order each frame.

Key entry points (also exposed via Blueprint through `UK2Node_AddCameraPatch` / `UComposableCameraBlueprintLibrary`):

| Method | Purpose |
|---|---|
| `AddPatch(Asset, Params, ParameterBlock)` | Activate a patch. Returns a `UComposableCameraPatchHandle`. Rejects null asset and invalid Duration. Sorted-inserts by `(LayerIndex asc, PushSequence asc)`. |
| `ExpirePatch(Handle, ExitDurationOverride)` | Manually retire a patch (Manual expiration channel). |
| `Apply(DeltaTime, InputPose)` | Per-frame application pass. Advances patch envelopes, checks expiration, ticks evaluator cameras with the upstream pose, and returns the blended output pose. |
| `DestroyAll()` | Synchronous teardown — no exit blend. Called on context pop and director destroy. |
| `ExpireAll(ExitDurationOverride)` | Soft expire all active patches via the normal envelope ramp. |
| `ApplyParameterBlockToActivePatch(Handle, Block)` | Per-frame parameter re-sync (used by Sequencer track instance). |

**C++ reference:** [`UComposableCameraPatchManager`](api/uobjects-other/UComposableCameraPatchManager.md)

---

## `UComposableCameraPatchHandle`

*Runtime. Caller-facing opaque handle.*

Pass the handle returned by `AddPatch` to `ExpirePatch` to retire the patch. The handle holds a weak reference to the instance. After the instance expires or the Director is destroyed, `IsActive()` returns false and getters return safe defaults.

!!! warning "GC lifetime"
    Blueprint variables hold strong refs automatically. In C++, store the handle in a `UPROPERTY` on the owning class — a raw local pointer will be collected, making Manual-channel expiry impossible (Duration/Condition channels still fire normally).

**C++ reference:** [`UComposableCameraPatchHandle`](api/uobjects-other/UComposableCameraPatchHandle.md)

---

## Patch lifecycle types (`ComposableCameraPatchTypes.h`)

### `EComposableCameraPatchPhase`

| Value | Meaning |
|---|---|
| `Entering` | Alpha ramping 0 → 1 over `EnterDuration`. Evaluator ticks at full fidelity. |
| `Active` | Alpha == 1. Expiration channels evaluated each frame. |
| `Exiting` | Alpha ramping 1 → 0 over `ExitDuration`. |
| `Expired` | Terminal. Removed by `PatchManager::Apply` at end of frame. |

### `EComposableCameraPatchExpirationType` (bitmask)

| Bit | Channel |
|---|---|
| `Duration` | Auto-expires after N seconds in Active phase. |
| `Manual` | Expires only on explicit `ExpirePatch(handle)` call. |
| `Condition` | Expires when `PatchAsset::CanRemain()` returns false. |

Enable multiple channels to start the exit as soon as any one fires.

### `EComposableCameraPatchEase`

`Linear`, `EaseIn`, `EaseOut`, `EaseInOut`, `Smooth` — applied symmetrically to both the enter and exit alpha ramps.

### `FComposableCameraPatchActivateParams`

Override the envelope, expiration, or layer per call. Each override has a matching `bOverride*` bool (`InlineEditConditionToggle`). For **Add Camera Patch**, use **Show Pin For X** in the MakeStruct node's Details panel to toggle the override. The pin's eye icon only changes how the pin appears. Clear **Show Pin For X** to use the asset default.

---

## Sequencer integration

### `UMovieSceneComposableCameraPatchTrack`

Root-level (no object binding) Sequencer track. Each section represents one Patch activation window. Multi-row supported for stacking overlapping patches in the same track. Modeled on `UMovieSceneCVarTrack`.

### `UMovieSceneComposableCameraPatchSection`

Each section holds an asset, activation settings, and a parameter bag. It derives from `UMovieSceneParameterSection`. To key an exposed parameter, right-click and choose **Camera Parameters → X**. Keyed values take priority over bag defaults, then asset defaults.

`TargetActorBinding` selects the `AComposableCameraLevelSequenceActor` whose CineCamera receives the patch. Blueprint patches run separately on the gameplay Director.

**C++ references:** [`UMovieSceneComposableCameraPatchTrack`](api/uobjects-other/UMovieSceneComposableCameraPatchTrack.md) · [`UMovieSceneComposableCameraPatchSection`](api/uobjects-other/UMovieSceneComposableCameraPatchSection.md)

---

## Patch envelope math (`ComposableCameraPatchEnvelope.h`)

Two pure functions in `UE::ComposableCameras::PatchEnvelope`:

- **`ApplyEase(Ease, t)`** — canonical single implementation of the 5-curve ease shapes. Both the stateful runtime path and the stateless Sequencer-preview path call this to stay in sync.
- **`ComputeStatelessAlpha(CurrentFrame, SectionStart, SectionEnd, EnterDurationSeconds, ExitDurationSeconds, Ease, TickRate)`** — used by the Sequencer editor preview so scrubbing backwards correctly shows the fade-out without requiring a live stateful phase machine.
