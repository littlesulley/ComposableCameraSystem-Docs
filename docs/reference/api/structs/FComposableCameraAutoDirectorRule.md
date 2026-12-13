
# FComposableCameraAutoDirectorRule { #fcomposablecameraautodirectorrule }

```cpp
#include <ComposableCameraAutoDirectorDataAsset.h>
```

```cpp
struct FComposableCameraAutoDirectorRule
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:164

Single priority-ranked camera selection rule inside [UComposableCameraAutoDirectorDataAsset](../data-assets/UComposableCameraAutoDirectorDataAsset.md#ucomposablecameraautodirectordataasset).

NOTE: The TypeAsset field is intentionally named [`CameraType`](#cameratype) so the editor's existing `FComposableCameraParameterTableRowCustomization` automatically binds [`ParameterOverrides`](#parameteroverrides) to its exposed parameter / exposed variable schema via FInstancedPropertyBag.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FString` | [`DisplayTitle`](#displaytitle)  | Summary title rendered on collapsed array rows in the Details panel. |
| `FName` | [`RuleName`](#rulename)  | Human-readable identifier surfaced in logs, Debug HUD, and GetActiveRuleName(). |
| `bool` | [`bEnabled`](#benabled-2)  | Disabled rules are skipped during evaluation without removing authored configuration. |
| `int32` | [`Priority`](#priority)  | Higher priority wins; ties break deterministically by earlier array index. |
| `FGameplayTagQuery` | [`TagQuery`](#tagquery)  | Gameplay tag query evaluated against aggregated tags from SubjectPawn (IGameplayTagAssetInterface), PlayerController (IGameplayTagAssetInterface), and AutoDirectorComponent LooseTags. An empty TagQuery matches unconditionally (useful for a low-priority default Explore fallback rule). |
| TObjectPtr< [`UComposableCameraAutoDirectorConditionBase`](../uobjects-other/UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) > | [`Condition`](#condition)  | Optional secondary C++ or Blueprint predicate evaluated only after TagQuery matches. |
| [`EComposableCameraAutoDirectorCameraSource`](../enumerations/Enumerations.md#ecomposablecameraautodirectorcamerasource) | [`CameraSource`](#camerasource)  | Selects direct TypeAsset + inline parameter bag vs reusable DataTable preset row. |
| TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`CameraType`](#cameratype)  | Camera Type Asset activated when this rule wins (named CameraType for automatic PropertyBag UI binding). |
| [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) | [`ParameterOverrides`](#parameteroverrides)  | Sparse typed exposed parameter & exposed variable overrides for CameraType. |
| `FDataTableRowHandle` | [`DataTableRow`](#datatablerow)  | Reusable preset row from a DataTable of [FComposableCameraParameterTableRow](FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow). |
| `bool` | [`bAutoBindSubjectActor`](#bautobindsubjectactor)  | Automatically inject the evaluated SubjectActor (typically the possessed Pawn) into an exposed Actor parameter/variable on the target CameraTypeAsset (e.g. PivotActor) unless explicitly overridden. |
| `FName` | [`SubjectActorParameterName`](#subjectactorparametername)  | Exposed Actor parameter or variable name receiving SubjectActor when bAutoBindSubjectActor is true. |
| TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`TransitionOverride`](#transitionoverride)  | Optional transition override; when null, falls back to TransitionTable -> ExitTransition -> EnterTransition -> Cut. |
| [`FComposableCameraActivateParams`](FComposableCameraActivateParams.md#fcomposablecameraactivateparams) | [`ActivationParams`](#activationparams-1)  | Pose preservation and initial transform settings passed to camera activation. |
| `float` | [`ActivationDelay`](#activationdelay)  | Seconds this rule must remain the top-scoring candidate continuously before preempting the active rule. Filters 1-frame tag/velocity jitter without transition thrashing. |
| `float` | [`MinActiveDuration`](#minactiveduration)  | Minimum seconds this rule stays latched after activation before normal rules can preempt it (unless the challenger sets bIgnoreMinDurationPreemption = true). |
| `bool` | [`bIgnoreMinDurationPreemption`](#bignoremindurationpreemption)  | Allows emergency rules (e.g. LockOn / Death / Finisher) to bypass the current rule's MinActiveDuration lock. |

---

#### DisplayTitle { #displaytitle }

```cpp
FString DisplayTitle
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:170

Summary title rendered on collapsed array rows in the Details panel.

---

#### RuleName { #rulename }

```cpp
FName RuleName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:174

Human-readable identifier surfaced in logs, Debug HUD, and GetActiveRuleName().

---

#### bEnabled { #benabled-2 }

```cpp
bool bEnabled = true
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:178

Disabled rules are skipped during evaluation without removing authored configuration.

---

#### Priority { #priority }

```cpp
int32 Priority = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:182

Higher priority wins; ties break deterministically by earlier array index.

---

#### TagQuery { #tagquery }

```cpp
FGameplayTagQuery TagQuery
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:190

Gameplay tag query evaluated against aggregated tags from SubjectPawn (IGameplayTagAssetInterface), PlayerController (IGameplayTagAssetInterface), and AutoDirectorComponent LooseTags. An empty TagQuery matches unconditionally (useful for a low-priority default Explore fallback rule).

---

#### Condition { #condition }

```cpp
TObjectPtr< UComposableCameraAutoDirectorConditionBase > Condition
```

Type: TObjectPtr< [`UComposableCameraAutoDirectorConditionBase`](../uobjects-other/UComposableCameraAutoDirectorConditionBase.md#ucomposablecameraautodirectorconditionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:194

Optional secondary C++ or Blueprint predicate evaluated only after TagQuery matches.

---

#### CameraSource { #camerasource }

```cpp
EComposableCameraAutoDirectorCameraSource CameraSource = EComposableCameraAutoDirectorCameraSource::CameraTypeAsset
```

Type: [`EComposableCameraAutoDirectorCameraSource`](../enumerations/Enumerations.md#ecomposablecameraautodirectorcamerasource)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:198

Selects direct TypeAsset + inline parameter bag vs reusable DataTable preset row.

---

#### CameraType { #cameratype }

```cpp
TSoftObjectPtr< UComposableCameraTypeAsset > CameraType
```

Type: TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:203

Camera Type Asset activated when this rule wins (named CameraType for automatic PropertyBag UI binding).

---

#### ParameterOverrides { #parameteroverrides }

```cpp
FComposableCameraExposedParameterValues ParameterOverrides
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:210

Sparse typed exposed parameter & exposed variable overrides for CameraType.

---

#### DataTableRow { #datatablerow }

```cpp
FDataTableRowHandle DataTableRow
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:217

Reusable preset row from a DataTable of [FComposableCameraParameterTableRow](FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow).

---

#### bAutoBindSubjectActor { #bautobindsubjectactor }

```cpp
bool bAutoBindSubjectActor = true
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:224

Automatically inject the evaluated SubjectActor (typically the possessed Pawn) into an exposed Actor parameter/variable on the target CameraTypeAsset (e.g. PivotActor) unless explicitly overridden.

---

#### SubjectActorParameterName { #subjectactorparametername }

```cpp
FName SubjectActorParameterName = TEXT("PivotActor")
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:228

Exposed Actor parameter or variable name receiving SubjectActor when bAutoBindSubjectActor is true.

---

#### TransitionOverride { #transitionoverride }

```cpp
TObjectPtr< UComposableCameraTransitionDataAsset > TransitionOverride
```

Type: TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:232

Optional transition override; when null, falls back to TransitionTable -> ExitTransition -> EnterTransition -> Cut.

---

#### ActivationParams { #activationparams-1 }

```cpp
FComposableCameraActivateParams ActivationParams
```

Type: [`FComposableCameraActivateParams`](FComposableCameraActivateParams.md#fcomposablecameraactivateparams)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:236

Pose preservation and initial transform settings passed to camera activation.

---

#### ActivationDelay { #activationdelay }

```cpp
float ActivationDelay = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:243

Seconds this rule must remain the top-scoring candidate continuously before preempting the active rule. Filters 1-frame tag/velocity jitter without transition thrashing.

---

#### MinActiveDuration { #minactiveduration }

```cpp
float MinActiveDuration = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:250

Minimum seconds this rule stays latched after activation before normal rules can preempt it (unless the challenger sets bIgnoreMinDurationPreemption = true).

---

#### bIgnoreMinDurationPreemption { #bignoremindurationpreemption }

```cpp
bool bIgnoreMinDurationPreemption = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:254

Allows emergency rules (e.g. LockOn / Death / Finisher) to bypass the current rule's MinActiveDuration lock.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RefreshDisplayTitle`](#refreshdisplaytitle)  | Update DisplayTitle for Details array headers. |
| [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | [`ResolveTypeAsset`](#resolvetypeasset) `const` | Resolve the underlying [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) (loading if needed during Preload) and optional DataTable row. |
| `void` | [`BuildParameterBlock`](#buildparameterblock-1) `const` | Build the runtime [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) including SubjectActor auto-injection. |

---

#### RefreshDisplayTitle { #refreshdisplaytitle }

```cpp
void RefreshDisplayTitle(int32 RuleIndex)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:257

Update DisplayTitle for Details array headers.

---

#### ResolveTypeAsset { #resolvetypeasset }

`const`

```cpp
UComposableCameraTypeAsset * ResolveTypeAsset(const FComposableCameraParameterTableRow ** OutResolvedRow = nullptr, bool bAllowSynchronousLoad = true) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:260

Resolve the underlying [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) (loading if needed during Preload) and optional DataTable row.

---

#### BuildParameterBlock { #buildparameterblock-1 }

`const`

```cpp
void BuildParameterBlock(const UComposableCameraTypeAsset & TypeAsset, AActor * SubjectActor, const FComposableCameraParameterTableRow * OptionalRow, FComposableCameraParameterBlock & OutParameters, const FString & SourceDescription) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:263

Build the runtime [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) including SubjectActor auto-injection.
