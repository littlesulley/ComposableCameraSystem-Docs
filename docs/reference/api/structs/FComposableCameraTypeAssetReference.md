
# FComposableCameraTypeAssetReference { #fcomposablecameratypeassetreference }

```cpp
#include <ComposableCameraTypeAssetReference.h>
```

```cpp
struct FComposableCameraTypeAssetReference
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:55

Designer-facing wrapper for a [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) + its exposed parameters + exposed variables, laid out as two FInstancedPropertyBag fields.

This is the struct a [UComposableCameraLevelSequenceComponent](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent) owns. It exists for two reasons:

1) Sequencer needs something it can bind standard property tracks against. Stock FMovieSceneFloatTrack / FMovieSceneDoubleVectorTrack / etc. walk FProperty paths on the bound object; we can't invent our own channel types per CCS pin type without writing a lot of custom MovieScene sections. The FInstancedPropertyBag route gives us type-correct FProperty's for free.

2) Designers editing the component in the Details panel need one field per exposed parameter (typed float / vector / actor picker / -, matching what the TypeAsset declared. FInstancedPropertyBag renders exactly that.

{#structFComposableCameraTypeAssetReference_1autotoc_md3_1s1}

### Parameters vs Variables { #structFComposableCameraTypeAssetReference_1autotoc_md3 }
The TypeAsset's ExposedParameters and ExposedVariables arrays are kept as separate bags intentionally. They correspond to visually-distinct categories in the Sequencer "Add Track" menu ("Camera Parameters" vs "Camera Variables") and eliminate any chance of name collision between a parameter and a variable that happen to share a name at the TypeAsset level.

{#structFComposableCameraTypeAssetReference_1autotoc_md4_1s1}

### Lifecycle { #structFComposableCameraTypeAssetReference_1autotoc_md4 }
[RebuildBagsFromTypeAsset()](#rebuildbagsfromtypeasset) must be called whenever TypeAsset changes (the component calls it from PostEditChangeProperty). Values for properties whose name + type survive the rebuild are carried over; everything else is reset to the bag's default for that type.

At camera activation time, [BuildParameterBlock()](#buildparameterblock-4) walks both bags and emits a [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) ready to hand to [UE::ComposableCameras::ConstructCameraFromTypeAsset](../helpers/ComposableCameras.md#constructcamerafromtypeasset).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`TypeAsset`](#typeasset)  | The TypeAsset this reference targets. Changing this triggers RebuildBagsFromTypeAsset on the owning component. |
| `FInstancedPropertyBag` | [`Parameters`](#parameters-3)  | One entry per TypeAsset::ExposedParameters, typed according to each exposed parameter's PinType. |
| `FInstancedPropertyBag` | [`Variables`](#variables)  | One entry per TypeAsset::ExposedVariables (NOT InternalVariables. Those are not caller-overridable). Same FixedLayout and "no |

---

#### TypeAsset { #typeasset }

```cpp
TObjectPtr< UComposableCameraTypeAsset > TypeAsset
```

Type: TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:62

The TypeAsset this reference targets. Changing this triggers RebuildBagsFromTypeAsset on the owning component.

---

#### Parameters { #parameters-3 }

```cpp
FInstancedPropertyBag Parameters
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:79

One entry per TypeAsset::ExposedParameters, typed according to each exposed parameter's PinType.

* FixedLayout prevents the designer from reshaping the bag by hand in the Details panel. Its structure is derived from the TypeAsset and must only be mutated via RebuildBagsFromTypeAsset.
* We deliberately do NOT set meta=(InterpBagProperties=true) here. That metadata would make Sequencer's core drill-in walk the bag automatically and surface leaves through a deep "TypeAssetReference
  "Parameters > Value > Leaf" chain. Duplicating what our own FComposableCameraLevelSequenceComponentTrackEditor already surfaces at two levels (Camera Parameters > Leaf). Instead, we only rely on CPF_Interp being set on each dynamic bag leaf by RebuildBagsFromTypeAsset (see [UE::ComposableCameras::ExposedBag::AddDescIfSupported](../helpers/ExposedBag.md#adddescifsupported)) - that single flag is what makes CanKeyProperty succeed; the outer bag metadata is not required for the custom track-editor path.

---

#### Variables { #variables }

```cpp
FInstancedPropertyBag Variables
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:85

One entry per TypeAsset::ExposedVariables (NOT InternalVariables. Those are not caller-overridable). Same FixedLayout and "no
InterpBagProperties" rationale as Parameters.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RebuildBagsFromTypeAsset`](#rebuildbagsfromtypeasset)  | Regenerate the Parameters and Variables bag layouts to match the current TypeAsset, preserving any existing values whose name + type survive. |
| `void` | [`BuildParameterBlock`](#buildparameterblock-4) `const` | Read every current bag value into OutBlock so it can be passed to [UE::ComposableCameras::ConstructCameraFromTypeAsset](../helpers/ComposableCameras.md#constructcamerafromtypeasset). Uses [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)'s existing typed setters so the block is indistinguishable from one produced by the K2Node activation path. |
| `void` | [`BuildParameterAndVariableBlocks`](#buildparameterandvariableblocks) `const` | Emit ExposedParameters and ExposedVariables into SEPARATE blocks. They are distinct slot namespaces on the runtime data block and may share a name; apply OutParameters with (bApplyExposedVariables=false) and OutVariables with (bApplyExposedParameters=false). With a snapshot, persistent (!bResetEveryFrame) variables are emitted only when their bag value changed; bResetEveryFrame variables are always emitted and never snapshotted. |

---

#### RebuildBagsFromTypeAsset { #rebuildbagsfromtypeasset }

```cpp
void RebuildBagsFromTypeAsset()
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:97

Regenerate the Parameters and Variables bag layouts to match the current TypeAsset, preserving any existing values whose name + type survive.

If TypeAsset is null, both bags are reset empty.

Called from UComposableCameraLevelSequenceComponent::PostEditChangeProperty when TypeAsset is swapped, and from ComponentActivated / OnRegister on first load so freshly-placed components pick up the latest interface.

---

#### BuildParameterBlock { #buildparameterblock-4 }

`const`

```cpp
void BuildParameterBlock(FComposableCameraParameterBlock & OutBlock, FComposableCameraParameterBlock * InOutLastVariablesSnapshot = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:112

Read every current bag value into OutBlock so it can be passed to [UE::ComposableCameras::ConstructCameraFromTypeAsset](../helpers/ComposableCameras.md#constructcamerafromtypeasset). Uses [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)'s existing typed setters so the block is indistinguishable from one produced by the K2Node activation path.

When InOutLastVariablesSnapshot is non-null, persistent (`!bResetEveryFrame`) exposed variables are emitted ONLY when their bag value differs from the snapshot, preserving runtime graph `SetVariable` mutations across ticks while still propagating Sequencer property-track animations on [`Variables`](#variables).

Safe to call with a null TypeAsset. Writes nothing in that case.

---

#### BuildParameterAndVariableBlocks { #buildparameterandvariableblocks }

`const`

```cpp
void BuildParameterAndVariableBlocks(FComposableCameraParameterBlock & OutParameters, FComposableCameraParameterBlock & OutVariables, FComposableCameraParameterBlock * InOutLastVariablesSnapshot = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraTypeAssetReference.h:123

Emit ExposedParameters and ExposedVariables into SEPARATE blocks. They are distinct slot namespaces on the runtime data block and may share a name; apply OutParameters with (bApplyExposedVariables=false) and OutVariables with (bApplyExposedParameters=false). With a snapshot, persistent (!bResetEveryFrame) variables are emitted only when their bag value changed; bResetEveryFrame variables are always emitted and never snapshotted.
