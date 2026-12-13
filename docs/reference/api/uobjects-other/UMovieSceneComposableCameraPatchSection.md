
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

The section range controls the lifetime of the overlay. During scrubbing and playback, the track instance resolves the bound actor's [Level Sequence component](UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent), samples parameters and variables separately, and computes the envelope at the current playhead position. Keyed channels take precedence over bag values, then asset defaults.

The component applies overlays in layer order before projecting the pose to the CineCamera. Gameplay Patches on the Director and Player Camera Manager run independently. See [Sequencer timeline setup](../../../user-guide/camera-patches.md#sequencer-timeline-path).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) > | [`PatchAsset`](#patchasset-2)  | The Patch asset to add when the section enters its range. Required - null asset ->section is a no-op. |
| [`FComposableCameraPatchActivateParams`](../structs/FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams) | [`Params`](#params-1)  | Per-section layer, scale, play space and envelope settings. Each fade uses the duration override first, then a positive section easing duration, then the asset default. |
| `FInstancedPropertyBag` | [`Parameters`](#parameters-4)  | Static default values for ExposedParameters. One bag entry per exposed parameter, typed by its PinType. Layout rebuilt on PatchAsset change. Used as fallback values when no channel curve exists for the parameter. |
| `FInstancedPropertyBag` | [`Variables`](#variables-1)  | Static default values for ExposedVariables. Same shape and lifetime as Parameters; carried separately so the track editor's parameter menu splits "Camera Parameters" vs. "Camera Variables" into distinct sections. |
| `FMovieSceneObjectBindingID` | [`TargetActorBinding`](#targetactorbinding)  | Required binding to the [Level Sequence actor](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) receiving the Patch in editor preview, PIE and game playback. |

---

#### PatchAsset { #patchasset-2 }

```cpp
TObjectPtr< UComposableCameraPatchTypeAsset > PatchAsset
```

Type: TObjectPtr< [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:137

The Patch asset to add when the section enters its range. Required - null asset ->section is a no-op.

---

#### Params { #params-1 }

```cpp
FComposableCameraPatchActivateParams Params
```

Type: [`FComposableCameraPatchActivateParams`](../structs/FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams)

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:151

Per-section layer, scale, play space and envelope settings. Each fade uses the duration override first, then a positive section easing duration, then the asset default.

The section's `TrueRange` determines its lifetime. Gameplay expiration channels and `bExpireOnCameraChange` do not control the section.

---

#### Parameters { #parameters-4 }

```cpp
FInstancedPropertyBag Parameters
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:157

Static default values for ExposedParameters. One bag entry per exposed parameter, typed by its PinType. Layout rebuilt on PatchAsset change. Used as fallback values when no channel curve exists for the parameter.

---

#### Variables { #variables-1 }

```cpp
FInstancedPropertyBag Variables
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:163

Static default values for ExposedVariables. Same shape and lifetime as Parameters; carried separately so the track editor's parameter menu splits "Camera Parameters" vs. "Camera Variables" into distinct sections.

---

#### TargetActorBinding { #targetactorbinding }

```cpp
FMovieSceneObjectBindingID TargetActorBinding
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:183

Required binding to the [Level Sequence actor](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) receiving the Patch in editor preview, PIE and game playback.

Select the spawnable or possessable actor in **Target Actor Binding**. When the binding is unset or fails to resolve to a Level Sequence component, the track skips the overlay and clears any previous target for this section.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UMovieSceneComposableCameraPatchSection`](#umoviescenecomposablecamerapatchsection-1)  |  |
| `void` | [`PostLoad`](#postload-6) `virtual` `override` |  |
| `void` | [`ImportEntityImpl`](#importentityimpl) `virtual` `override` |  |
| `bool` | [`PopulateEvaluationFieldImpl`](#populateevaluationfieldimpl) `virtual` `inline` `override` | Returns `false` so Sequencer imports the section through `ImportEntityImpl` and dispatches its track instance. |
| `void` | [`RebuildBagsFromPatchAsset`](#rebuildbagsfrompatchasset)  | Sync Parameters / Variables bag layouts to the current PatchAsset's exposed surface. Preserves values for entries whose name + type survive via FInstancedPropertyBag::MigrateToNewBagStruct. Resets both bags empty when PatchAsset is null. |
| `void` | [`BuildParameterBlock`](#buildparameterblock-5) `const` | Build a parameter block at the given subframe time. Channel-keyed params are sampled from their curves; un-keyed params fall back to bag values. Resets OutBlock while retaining its internal hash-table capacity. |
| `void` | [`BuildParameterBlock`](#buildparameterblock-6) `const` |  |
| `void` | [`BuildParameterAndVariableBlocks`](#buildparameterandvariableblocks-1) `const` | Emit ExposedParameters and ExposedVariables into separate blocks (distinct slot namespaces that may share a name). Passing the same block for both reproduces the legacy merge. |

---

#### UMovieSceneComposableCameraPatchSection { #umoviescenecomposablecamerapatchsection-1 }

```cpp
UMovieSceneComposableCameraPatchSection(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:76

---

#### PostLoad { #postload-6 }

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

#### BuildParameterBlock { #buildparameterblock-5 }

`const`

```cpp
void BuildParameterBlock(FFrameTime CurrentTime, FComposableCameraParameterBlock & OutBlock) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:126

Build a parameter block at the given subframe time. Channel-keyed params are sampled from their curves; un-keyed params fall back to bag values. Resets OutBlock while retaining its internal hash-table capacity.

---

#### BuildParameterBlock { #buildparameterblock-6 }

`const`

```cpp
void BuildParameterBlock(FFrameNumber CurrentFrame, FComposableCameraParameterBlock & OutBlock) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:127

---

#### BuildParameterAndVariableBlocks { #buildparameterandvariableblocks-1 }

`const`

```cpp
void BuildParameterAndVariableBlocks(FFrameTime CurrentTime, FComposableCameraParameterBlock & OutParameters, FComposableCameraParameterBlock & OutVariables) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchSection.h:130

Emit ExposedParameters and ExposedVariables into separate blocks (distinct slot namespaces that may share a name). Passing the same block for both reproduces the legacy merge.
