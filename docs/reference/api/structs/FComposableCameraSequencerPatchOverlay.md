
# FComposableCameraSequencerPatchOverlay { #fcomposablecamerasequencerpatchoverlay }

```cpp
#include <ComposableCameraLevelSequenceComponent.h>
```

```cpp
struct FComposableCameraSequencerPatchOverlay
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:32

Per-section editor-preview overlay state owned by UComposableCameraLevelSequenceComponent::SequencerPatchOverlays.

Top-level USTRUCT (not nested) because UHT rejects USTRUCT-inside-UCLASS. One entry per active patch section; map key is the section pointer.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSharedPtr< [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) > | [`Evaluator`](#evaluator-2)  | Lazy-constructed non-Actor evaluator for this section (zero SpawnActor). GC references inside Evaluator are walked via [UComposableCameraLevelSequenceComponent::AddReferencedObjects](../uobjects-other/UComposableCameraLevelSequenceComponent.md#addreferencedobjects-14). |
| [`FComposableCameraParameterBlock`](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`LatestParameters`](#latestparameters)  | Latest parameter block sampled from the section's channels at the current playhead frame; re-pushed every frame the section is in-range so per-tick application sees animated values. |
| `float` | [`Alpha`](#alpha-3)  | Envelope alpha at the current frame, computed by the caller via PatchEnvelope::ComputeStatelessAlpha. 0 = no contribution, 1 = full. |
| TWeakObjectPtr< class [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) > | [`BuiltPatchAsset`](#builtpatchasset)  | PatchAsset and compiled EvaluationRevision used to build Evaluator. Rebuilt on mismatch. |
| `uint32` | [`BuiltRevision`](#builtrevision)  |  |

---

#### Evaluator { #evaluator-2 }

```cpp
TSharedPtr< FComposableCameraEvaluator > Evaluator
```

Type: TSharedPtr< [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:38

Lazy-constructed non-Actor evaluator for this section (zero SpawnActor). GC references inside Evaluator are walked via [UComposableCameraLevelSequenceComponent::AddReferencedObjects](../uobjects-other/UComposableCameraLevelSequenceComponent.md#addreferencedobjects-14).

---

#### LatestParameters { #latestparameters }

```cpp
FComposableCameraParameterBlock LatestParameters
```

Type: [`FComposableCameraParameterBlock`](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:44

Latest parameter block sampled from the section's channels at the current playhead frame; re-pushed every frame the section is in-range so per-tick application sees animated values.

---

#### Alpha { #alpha-3 }

```cpp
float Alpha = 0.f
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:48

Envelope alpha at the current frame, computed by the caller via PatchEnvelope::ComputeStatelessAlpha. 0 = no contribution, 1 = full.

---

#### BuiltPatchAsset { #builtpatchasset }

```cpp
TWeakObjectPtr< class UComposableCameraPatchTypeAsset > BuiltPatchAsset
```

Type: TWeakObjectPtr< class [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) >

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:51

PatchAsset and compiled EvaluationRevision used to build Evaluator. Rebuilt on mismatch.

---

#### BuiltRevision { #builtrevision }

```cpp
uint32 BuiltRevision = 0
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraLevelSequenceComponent.h:52
