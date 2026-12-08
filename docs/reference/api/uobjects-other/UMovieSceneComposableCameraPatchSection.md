
# UMovieSceneComposableCameraPatchSection { #umoviescenecomposablecamerapatchsection }

```cpp
#include <MovieSceneComposableCameraPatchSection.h>
```

```cpp
class UMovieSceneComposableCameraPatchSection
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:71

> **Inherits:** `UMovieSceneParameterSection`

One section on a [UMovieSceneComposableCameraPatchTrack](UMovieSceneComposableCameraPatchTrack.md#umoviescenecomposablecamerapatchtrack). Represents a single Patch activation window in the timeline, **bound to a specific [AComposableCameraLevelSequenceActor](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor)** via TargetActorBinding.

The section IS the addressing artifact:

* WHEN the patch is active ->the section's TrueRange.
* WHO it applies to ->the LS Actor at TargetActorBinding.
* WHAT enter/exit envelope it uses->Params (asset defaults + per-section overrides; section easing folds in).
* WHAT parameter values it carries->Parameters / Variables bags (static defaults) + per-name UMovieSceneParameterSection channels (overridden when keyed).

Per-frame the TrackInstance:

1. Resolves TargetActorBinding ->bound LS Actor->its [UComposableCameraLevelSequenceComponent](UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent).
1. Samples parameter block from channels (priority) + bag (fallback).
1. Computes envelope alpha statelessly via `PatchEnvelope::ComputeStatelessAlpha(playhead, range, durations, -`.
1. Calls `LSComp->SetSequencerPatchOverlay(this, params, alpha)`.

The LS Component then applies all registered overlays in its own TickComponent (after InternalCamera tick, before projection). Sorted by `Params.LayerIndex`, each overlay ticks its cached evaluator with the running pose as input and blends by alpha. Final pose's Position + Rotation + FOV land on the CineCamera.

Same code path runs in BOTH editor preview (Sequencer scrub in the editor viewport) and PIE (Camera Cut Track targets the LS Actor). Spawn Tracks own LS Actor lifetime, so patches apply only while the host component exists and ticks.

**Patches added via the BP library (`AddCameraPatch(PlayerIndex, ContextName, ...)`) are a separate path** that lives on the gameplay PCM/Director, not here. The two surfaces are intentionally orthogonal:

* Sequencer Section ->LS Actor's CineCamera (cinematic overlay).
* BP `AddCameraPatch` ->gameplay Director's RunningCamera (gameplay overlay).

Inherits from UMovieSceneParameterSection so each ExposedParameter can be promoted to a keyable channel inside the section (Scalar / Bool / Vector2D / Vector3D / Vector4-as-Color named curves with auto channel-proxy reconstruction. Same pattern UMaterialParameterCollection / UMovieSceneCustomPrimitiveDataSection use).

Parameter resolution order (per ExposedParameter, every frame):

1. Channel exists (user promoted via right-click "Camera Parameters ->X") ->sample channel at the current frame.
1. Else ->bag default (Parameters / Variables FInstancedPropertyBag. Set in the section's Details panel by the designer).
1. Else ->asset's authored default (handled at Patch construction time by ConstructCameraFromTypeAsset).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) > | [`PatchAsset`](#patchasset-1)  | The Patch asset to add when the section enters its range. Required - null asset ->section is a no-op. |
| [`FComposableCameraPatchActivateParams`](../structs/FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams) | [`Params`](#params)  | Per-section envelope / lifetime / composition overrides. Each `bOverride*` defaults false ->the asset's default field is used. Section easing folds in too: if `bOverrideEnterDuration` is unset, `Easing.GetEaseInDuration()` is used (same for exit), so dragging the section's ease handles directly reshapes the patch envelope. |
| `FInstancedPropertyBag` | [`Parameters`](#parameters-4)  | Static default values for ExposedParameters. One bag entry per exposed parameter, typed by its PinType. Layout rebuilt on PatchAsset change. Used as fallback values when no channel curve exists for the parameter. |
| `FInstancedPropertyBag` | [`Variables`](#variables-1)  | Static default values for ExposedVariables. Same shape and lifetime as Parameters; carried separately so the track editor's parameter menu splits "Camera Parameters" vs. "Camera Variables" into distinct sections. |
| `FMovieSceneObjectBindingID` | [`TargetActorBinding`](#targetactorbinding)  | Editor-preview binding. When set, the patch's effect is applied onto the bound [`AComposableCameraLevelSequenceActor`](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor)'s CineCamera while the Sequencer scrubber is in this section's range, so designers see the patch live in the editor viewport without entering PIE. The runtime (PIE / Game) path is unaffected and continues to drive patches through the active Director resolved via `PlayerIndex` / `ContextName` above. |

---

#### PatchAsset { #patchasset-1 }

```cpp
TObjectPtr< UComposableCameraPatchTypeAsset > PatchAsset
```

Type: TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:133

The Patch asset to add when the section enters its range. Required - null asset ->section is a no-op.

---

#### Params { #params }

```cpp
FComposableCameraPatchActivateParams Params
```

Type: [`FComposableCameraPatchActivateParams`](../structs/FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams)

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:147

Per-section envelope / lifetime / composition overrides. Each `bOverride*` defaults false ->the asset's default field is used. Section easing folds in too: if `bOverrideEnterDuration` is unset, `Easing.GetEaseInDuration()` is used (same for exit), so dragging the section's ease handles directly reshapes the patch envelope.

Note: `bExpireOnCameraChange` and the schedule channels (Duration / Manual / Condition) inside this struct are designed for the BP-driven PCM path. For Sequencer-driven patches the section's TrueRange is the authoritative lifetime, and these schedule fields are advisory at best. Leaving them at defaults is recommended.

---

#### Parameters { #parameters-4 }

```cpp
FInstancedPropertyBag Parameters
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:153

Static default values for ExposedParameters. One bag entry per exposed parameter, typed by its PinType. Layout rebuilt on PatchAsset change. Used as fallback values when no channel curve exists for the parameter.

---

#### Variables { #variables-1 }

```cpp
FInstancedPropertyBag Variables
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:159

Static default values for ExposedVariables. Same shape and lifetime as Parameters; carried separately so the track editor's parameter menu splits "Camera Parameters" vs. "Camera Variables" into distinct sections.

---

#### TargetActorBinding { #targetactorbinding }

```cpp
FMovieSceneObjectBindingID TargetActorBinding
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:179

Editor-preview binding. When set, the patch's effect is applied onto the bound [`AComposableCameraLevelSequenceActor`](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor)'s CineCamera while the Sequencer scrubber is in this section's range, so designers see the patch live in the editor viewport without entering PIE. The runtime (PIE / Game) path is unaffected and continues to drive patches through the active Director resolved via `PlayerIndex` / `ContextName` above.

Bind to a [`AComposableCameraLevelSequenceActor`](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) Spawnable / Possessable in the same Sequencer (drag the binding row onto this field, or use the picker dropdown). If the bound object isn't an LS Actor or doesn't have a [`UComposableCameraLevelSequenceComponent`](UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent), editor preview is a silent no-op.

Leave unset (NAME_None GUID) to disable editor preview entirely. The patch will only show when running in PIE.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UMovieSceneComposableCameraPatchSection`](#umoviescenecomposablecamerapatchsection-1)  |  |
| `void` | [`PostLoad`](#postload-5) `virtual` `override` |  |
| `void` | [`ImportEntityImpl`](#importentityimpl) `virtual` `override` |  |
| `bool` | [`PopulateEvaluationFieldImpl`](#populateevaluationfieldimpl) `virtual` `inline` `override` | Override the parameter-section base's PopulateEvaluationFieldImpl - which returns `true` (i.e. "I handle entity-field setup, skip the |
| `void` | [`RebuildBagsFromPatchAsset`](#rebuildbagsfrompatchasset)  | Sync Parameters / Variables bag layouts to the current PatchAsset's exposed surface. Preserves values for entries whose name + type survive via FInstancedPropertyBag::MigrateToNewBagStruct. Resets both bags empty when PatchAsset is null. |
| `void` | [`BuildParameterBlock`](#buildparameterblock-4) `const` | Build a parameter block at the given subframe time. Channel-keyed params are sampled from their curves; un-keyed params fall back to bag values. Resets OutBlock while retaining its internal hash-table capacity. |
| `void` | [`BuildParameterBlock`](#buildparameterblock-5) `const` |  |

---

#### UMovieSceneComposableCameraPatchSection { #umoviescenecomposablecamerapatchsection-1 }

```cpp
UMovieSceneComposableCameraPatchSection(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:76

---

#### PostLoad { #postload-5 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:79

---

#### ImportEntityImpl { #importentityimpl }

`virtual` `override`

```cpp
virtual void ImportEntityImpl(UMovieSceneEntitySystemLinker * EntityLinker, const UE::MovieScene::FEntityImportParams & ImportParams, UE::MovieScene::FImportedEntity * OutImportedEntity) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:86

---

#### PopulateEvaluationFieldImpl { #populateevaluationfieldimpl }

`virtual` `inline` `override`

```cpp
virtual inline bool PopulateEvaluationFieldImpl(const TRange< FFrameNumber > & EffectiveRange, const FMovieSceneEvaluationFieldEntityMetaData & InMetaData, FMovieSceneEntityComponentFieldBuilder * OutFieldBuilder) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:102

Override the parameter-section base's PopulateEvaluationFieldImpl - which returns `true` (i.e. "I handle entity-field setup, skip the
standard ImportEntityImpl path"; the base expects its outer track to call `ExternalPopulateEvaluationField` to inject per-curve entities into a material/parameter blender). We don't use that pattern. We want our own per-section TrackInstance dispatch via ImportEntityImpl, not parameter-blender entities. Returning `false` falls back to the standard import path so ImportEntityImpl is actually called per Sequencer evaluation. **Without this override, OnAnimate never fires.**

---

#### RebuildBagsFromPatchAsset { #rebuildbagsfrompatchasset }

```cpp
void RebuildBagsFromPatchAsset()
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:121

Sync Parameters / Variables bag layouts to the current PatchAsset's exposed surface. Preserves values for entries whose name + type survive via FInstancedPropertyBag::MigrateToNewBagStruct. Resets both bags empty when PatchAsset is null.

Note: this only syncs the BAG (static defaults). Channel curves on the parent class are NOT auto-created. They're added on demand when the designer right-clicks a parameter in the section context menu and chooses "Add Keyable Channel" (which calls AddScalarParameterKey / etc. with the bag value as the seed key).

---

#### BuildParameterBlock { #buildparameterblock-4 }

`const`

```cpp
void BuildParameterBlock(FFrameTime CurrentTime, FComposableCameraParameterBlock & OutBlock) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:126

Build a parameter block at the given subframe time. Channel-keyed params are sampled from their curves; un-keyed params fall back to bag values. Resets OutBlock while retaining its internal hash-table capacity.

---

#### BuildParameterBlock { #buildparameterblock-5 }

`const`

```cpp
void BuildParameterBlock(FFrameNumber CurrentFrame, FComposableCameraParameterBlock & OutBlock) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:127
