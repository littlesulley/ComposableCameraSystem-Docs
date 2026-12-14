
# UComposableCameraPatchManager { #ucomposablecamerapatchmanager }

```cpp
#include <ComposableCameraPatchManager.h>
```

```cpp
class UComposableCameraPatchManager
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:25

> **Inherits:** `UObject`

Director-scoped owner of active Camera Patches.

Constructed by [UComposableCameraDirector](../core/UComposableCameraDirector.md#ucomposablecameradirector) and destroyed with it. Apply runs after the director evaluation tree, advances patch envelopes, checks expiration, ticks each patch evaluator with the current upstream pose, and blends outputs in layer order.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraPatchManager`](#ucomposablecamerapatchmanager-1)  |  |
| [`UComposableCameraPatchHandle`](UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) * | [`AddPatch`](#addpatch)  | Add a Patch on this Director. |
| `void` | [`RequestPatchThisFrame`](#requestpatchthisframe)  | Frame-polled continuous Patch activation (inspired by GameplayCameras' RequestCameraShakeThisFrame). |
| `void` | [`ExpirePatch`](#expirepatch)  | Manually retire a Patch. |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`Apply`](#apply) `nodiscard` | Per-frame application pass. |
| `void` | [`DestroyAll`](#destroyall)  | Synchronous teardown of every active Patch. Called when the owning context is popped immediately (non-top context) or the Director itself is being destroyed. Patches in flight do NOT get an exit blend through this path - matching how EvaluationTree is dropped synchronously in the same situations. AddPatch is rejected until teardown returns; recursive DestroyAll is a no-op. |
| `void` | [`ExpireAll`](#expireall)  | Soft "expire every active Patch". Flips each one to Exiting via the normal envelope ramp (mirroring per-handle ExpirePatch). Patches mid-Entering fade out from their current alpha; Active-phase patches fade from 1. Already-Exiting / Expired entries are left alone (idempotent). Removal happens in the next Apply pass's end-of-frame sweep, NOT inside this call. |
| `void` | [`ApplyParameterBlockToActivePatch`](#applyparameterblocktoactivepatch)  | Mid-life parameter mutation. Re-applies a parameter block onto the Patch evaluator's runtime data block via the source asset's ApplyParameterBlock. Exactly the path the LS Component uses on its own per-tick re-sync (see [UComposableCameraLevelSequenceComponent::TickComponent](UComposableCameraLevelSequenceComponent.md#tickcomponent-2)). |
| `int32` | [`GetActivePatchCount`](#getactivepatchcount) `const` `inline` |  |
| `uint64` | [`GetApplyCounter`](#getapplycounter) `const` `inline` | Monotonic counter incremented each time Apply steps active patches. |
| `bool` | [`WasDestroyedByTeardown`](#wasdestroyedbyteardown) `const` `inline` | True after [DestroyAll()](#destroyall) tears down active patches until a new patch is added. |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot-2) `const` | Replace the output with the current ActivePatches as a value-type snapshot consumed by the debug HUD / dump commands. Walks ActivePatches in iteration order (sorted by LayerIndex asc, PushSequence asc. Same order Apply uses). |
| `void` | [`AppendDebugSnapshot`](#appenddebugsnapshot) `const` | Append one scope without clearing rows captured from other managers. |

---

#### UComposableCameraPatchManager { #ucomposablecamerapatchmanager-1 }

```cpp
UComposableCameraPatchManager()
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:30

---

#### AddPatch { #addpatch }

```cpp
UComposableCameraPatchHandle * AddPatch(UComposableCameraPatchTypeAsset * PatchAsset, const FComposableCameraPatchActivateParams & Params, const FComposableCameraParameterBlock & ParameterBlock)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:53

Add a Patch on this Director.

Rejects null assets and Duration-enabled patches whose resolved Duration is <= 0. Logs a warning and returns nullptr on rejection.

Recursive single-instance requests for an asset still initializing on this manager return nullptr. The outer activation retains ownership.

On success, spawns the evaluator camera, builds it from the patch asset, sorted-inserts the instance into ActivePatches by (LayerIndex ascending, PushSequence ascending), and returns a handle.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ParameterBlock` | const [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) & | Caller-supplied exposed-parameter / exposed-variable values for the Patch evaluator. Same shape and keyspace as the block accepted by ActivateNewCameraFromTypeAsset; routed through the Patch evaluator's ConstructCameraFromTypeAsset and cached on the runtime instance for later re-construction. |

---

#### RequestPatchThisFrame { #requestpatchthisframe }

```cpp
void RequestPatchThisFrame(UComposableCameraPatchTypeAsset * PatchAsset, const FComposableCameraPatchActivateParams & Params, const FComposableCameraParameterBlock & ParameterBlock)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:67

Frame-polled continuous Patch activation (inspired by GameplayCameras' RequestCameraShakeThisFrame).

Call once per frame while a continuous shake/overlay (sprinting, beam weapon, sliding, machinery) should remain active. The first call creates a frame-polled instance that ramps in via EnterDuration; subsequent frame calls keep it alive and refresh Scale / PlaySpace / ParameterBlock; the first Apply pass after callers stop invoking RequestPatchThisFrame automatically transitions it to Exiting via ExitDuration — requiring zero manual [UComposableCameraPatchHandle](UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) storage or cleanup.

---

#### ExpirePatch { #expirepatch }

```cpp
void ExpirePatch(UComposableCameraPatchHandle * Handle, float ExitDurationOverride = -1.f)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:80

Manually retire a Patch.

Live patches flip to Exiting and are removed by Apply after the exit envelope reaches Expired.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ExitDurationOverride` | `float` | < 0 ->use the Patch's own ExitDuration; 0 ->cut immediately. |

---

#### Apply { #apply }

`nodiscard`

```cpp
[[nodiscard]] FComposableCameraPose Apply(float DeltaTime, const FComposableCameraPose & InputPose, bool bDeduplicateWithinFrame = false)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:91

Per-frame application pass.

Iterates sorted ActivePatches. Each non-expired patch sees the pose produced by the tree plus all lower-layer patches, then blends its evaluator output by CurrentAlpha. The pass snapshots instance identities; patches added by callbacks start on the next pass. Recursive Apply returns its input unchanged.

---

#### DestroyAll { #destroyall }

```cpp
void DestroyAll()
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:102

Synchronous teardown of every active Patch. Called when the owning context is popped immediately (non-top context) or the Director itself is being destroyed. Patches in flight do NOT get an exit blend through this path - matching how EvaluationTree is dropped synchronously in the same situations. AddPatch is rejected until teardown returns; recursive DestroyAll is a no-op.

---

#### ExpireAll { #expireall }

```cpp
void ExpireAll(float ExitDurationOverride = -1.f)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:114

Soft "expire every active Patch". Flips each one to Exiting via the normal envelope ramp (mirroring per-handle ExpirePatch). Patches mid-Entering fade out from their current alpha; Active-phase patches fade from 1. Already-Exiting / Expired entries are left alone (idempotent). Removal happens in the next Apply pass's end-of-frame sweep, NOT inside this call.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ExitDurationOverride` | `float` | < 0 ->each patch keeps its own ExitDuration. >= 0 ->that value replaces every patch's ExitDuration. |

---

#### ApplyParameterBlockToActivePatch { #applyparameterblocktoactivepatch }

```cpp
void ApplyParameterBlockToActivePatch(UComposableCameraPatchHandle * Handle, const FComposableCameraParameterBlock & Parameters)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:139

Mid-life parameter mutation. Re-applies a parameter block onto the Patch evaluator's runtime data block via the source asset's ApplyParameterBlock. Exactly the path the LS Component uses on its own per-tick re-sync (see [UComposableCameraLevelSequenceComponent::TickComponent](UComposableCameraLevelSequenceComponent.md#tickcomponent-2)).

Drives Sequencer integration's per-frame parameter keying: the patch track's TrackInstance::OnAnimate rebuilds a block from the section's current bag values and pushes it through this entry once per frame for every still-active section.

Cost is O(exposed-parameter count) per call; ApplyParameterBlock copies typed values directly into the data block with no allocations on hits. Safe to call every frame on the same handle. No-op if the handle is null / stale / already in Exiting / Expired phase, or if the evaluator has no runtime data block yet.

NOTE: this is NOT the broader `SetPatchParameter(handle, name, value)` runtime mutation API. It takes a complete parameter block (every exposed value at once), which is the natural shape Sequencer keys produce. A single-key per-call API is still deferred (PatchSystemProposal Section 0 "Remaining deferred work") because there is no current driver for it.

---

#### GetActivePatchCount { #getactivepatchcount }

`const` `inline`

```cpp
inline int32 GetActivePatchCount() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:143

---

#### GetApplyCounter { #getapplycounter }

`const` `inline`

```cpp
inline uint64 GetApplyCounter() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:146

Monotonic counter incremented each time Apply steps active patches.

---

#### WasDestroyedByTeardown { #wasdestroyedbyteardown }

`const` `inline`

```cpp
inline bool WasDestroyedByTeardown() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:149

True after [DestroyAll()](#destroyall) tears down active patches until a new patch is added.

---

#### BuildDebugSnapshot { #builddebugsnapshot-2 }

`const`

```cpp
void BuildDebugSnapshot(TArray< struct FComposableCameraPatchSnapshot > & OutPatches) const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:154

Replace the output with the current ActivePatches as a value-type snapshot consumed by the debug HUD / dump commands. Walks ActivePatches in iteration order (sorted by LayerIndex asc, PushSequence asc. Same order Apply uses).

---

#### AppendDebugSnapshot { #appenddebugsnapshot }

`const`

```cpp
void AppendDebugSnapshot(TArray< FComposableCameraPatchSnapshot > & OutPatches) const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:158

Append one scope without clearing rows captured from other managers.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< TObjectPtr< [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) > > | [`ActivePatches`](#activepatches)  | Sorted by (LayerIndex ascending, PushSequence ascending). |
| TArray< TObjectPtr< [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) > > | [`ApplyingPatches`](#applyingpatches)  | Reused, GC-tracked Apply snapshot. Capacity grows only in AddPatch. |
| `bool` | [`bApplyingPatches`](#bapplyingpatches)  |  |
| `bool` | [`bDestroyingAllPatches`](#bdestroyingallpatches)  |  |
| `bool` | [`bDestroyedByTeardown`](#bdestroyedbyteardown)  |  |
| `uint64` | [`TeardownSerial`](#teardownserial)  | Unlike bDestroyedByTeardown, a nested AddPatch cannot hide an intervening teardown. |
| TArray< TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >, TInlineAllocator< 2 > > | [`InitializingPatches`](#initializingpatches)  | Synchronous single-instance builds and restarts, including nested activations of other assets. |
| `uint64` | [`LastEnvelopeStepFrame`](#lastenvelopestepframe)  |  |
| `uint64` | [`ApplyCounter`](#applycounter)  |  |
| `int32` | [`NextPushSequence`](#nextpushsequence)  | Monotonic counter. Assigned to each new instance's PushSequence on insert. |

---

#### ActivePatches { #activepatches }

```cpp
TArray< TObjectPtr< UComposableCameraPatchInstance > > ActivePatches
```

Type: TArray< TObjectPtr< [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) > >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:164

Sorted by (LayerIndex ascending, PushSequence ascending).

---

#### ApplyingPatches { #applyingpatches }

```cpp
TArray< TObjectPtr< UComposableCameraPatchInstance > > ApplyingPatches
```

Type: TArray< TObjectPtr< [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) > >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:168

Reused, GC-tracked Apply snapshot. Capacity grows only in AddPatch.

---

#### bApplyingPatches { #bapplyingpatches }

```cpp
bool bApplyingPatches = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:170

---

#### bDestroyingAllPatches { #bdestroyingallpatches }

```cpp
bool bDestroyingAllPatches = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:171

---

#### bDestroyedByTeardown { #bdestroyedbyteardown }

```cpp
bool bDestroyedByTeardown = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:172

---

#### TeardownSerial { #teardownserial }

```cpp
uint64 TeardownSerial = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:174

Unlike bDestroyedByTeardown, a nested AddPatch cannot hide an intervening teardown.

---

#### InitializingPatches { #initializingpatches }

```cpp
TArray< TObjectPtr< UComposableCameraPatchTypeAsset >, TInlineAllocator< 2 > > InitializingPatches
```

Type: TArray< TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >, TInlineAllocator< 2 > >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:176

Synchronous single-instance builds and restarts, including nested activations of other assets.

---

#### LastEnvelopeStepFrame { #lastenvelopestepframe }

```cpp
uint64 LastEnvelopeStepFrame = MAX_uint64
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:177

---

#### ApplyCounter { #applycounter }

```cpp
uint64 ApplyCounter = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:178

---

#### NextPushSequence { #nextpushsequence }

```cpp
int32 NextPushSequence = 0
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchManager.h:182

Monotonic counter. Assigned to each new instance's PushSequence on insert.
