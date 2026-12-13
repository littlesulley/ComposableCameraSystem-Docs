
# UComposableCameraTransitionTableDataAsset { #ucomposablecameratransitiontabledataasset }

```cpp
#include <ComposableCameraTransitionTableDataAsset.h>
```

```cpp
class UComposableCameraTransitionTableDataAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:140

> **Inherits:** `UDataAsset`

Data asset holding a transition routing table.

Provides a centralized, project-level definition of which transition to use when switching between camera type pairs. Referenced from [UComposableCameraProjectSettings::TransitionTable](UComposableCameraProjectSettings.md#transitiontable).

Resolution order when switching from camera A to camera B:

1. Caller-supplied override (TransitionOverride parameter)
1. Table lookup by (A, B) pair . This asset
1. A's ExitTransition . Source camera declares how to leave
1. B's EnterTransition . Target camera declares how to enter
1. Hard cut (no transition)

Steps 3 and 4 are per-camera-type-asset fields; step 2 is what this table provides. Together they cover both project-wide gameplay routing and per-camera self-contained transitions (puzzle, UI, cinematic cameras).

**See also**: [UComposableCameraProjectSettings::TransitionTable](UComposableCameraProjectSettings.md#transitiontable)

**See also**: [UComposableCameraTypeAsset::EnterTransition](UComposableCameraTypeAsset.md#entertransition-1)

**See also**: [UComposableCameraTypeAsset::ExitTransition](UComposableCameraTypeAsset.md#exittransition)

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraTransitionTableEntry`](../structs/FComposableCameraTransitionTableEntry.md#fcomposablecameratransitiontableentry) > | [`Entries`](#entries-1)  | The transition routing entries. The highest combined endpoint score wins. Earlier entries break ties. |

---

#### Entries { #entries-1 }

```cpp
TArray< FComposableCameraTransitionTableEntry > Entries
```

Type: TArray< [`FComposableCameraTransitionTableEntry`](../structs/FComposableCameraTransitionTableEntry.md#fcomposablecameratransitiontableentry) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:149

The transition routing entries. The highest combined endpoint score wins. Earlier entries break ties.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PostLoad`](#postload-9) `virtual` `override` |  |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`FindTransition`](#findtransition) `const` | Find the highest-scoring usable rule for the source and target. |
| [`FComposableCameraTransitionPairEvaluation`](../structs/FComposableCameraTransitionPairEvaluation.md#fcomposablecameratransitionpairevaluation) | [`EvaluatePairDetailed`](#evaluatepairdetailed) `const` | Evaluate a (Source, Target) pair across all table entries plus Source.ExitTransition / Target.EnterTransition fallbacks, capturing equal-score shadowing conflicts and empty-transition warnings. |
| `void` | [`PreloadPresets`](#preloadpresets)  | Preload and pin all soft TransitionPreset assets so runtime lookup never calls LoadSynchronous on hot paths. |

---

#### PostLoad { #postload-9 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:156

---

#### FindTransition { #findtransition }

`const`

```cpp
UComposableCameraTransitionBase * FindTransition(const UComposableCameraTypeAsset * Source, const UComposableCameraTypeAsset * Target) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:166

Find the highest-scoring usable rule for the source and target.

**Returns**

The matched transition, or nullptr if no entry matches.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `Source` | const [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The currently-active camera's type asset. A null endpoint can match an explicit wildcard. |
| `Target` | const [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The camera type asset being activated. A null endpoint can match an explicit wildcard. |

---

#### EvaluatePairDetailed { #evaluatepairdetailed }

`const`

```cpp
FComposableCameraTransitionPairEvaluation EvaluatePairDetailed(const UComposableCameraTypeAsset * Source, const UComposableCameraTypeAsset * Target) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:181

Evaluate a (Source, Target) pair across all table entries plus Source.ExitTransition / Target.EnterTransition fallbacks, capturing equal-score shadowing conflicts and empty-transition warnings.

---

#### PreloadPresets { #preloadpresets }

```cpp
void PreloadPresets()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:186

Preload and pin all soft TransitionPreset assets so runtime lookup never calls LoadSynchronous on hot paths.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`ScoreEntryForPair`](#scoreentryforpair) `static` | Compute the 2..8 specificity score (0 = non-match) of a single table entry for (Source -> Target). |

---

#### ScoreEntryForPair { #scoreentryforpair }

`static`

```cpp
static int32 ScoreEntryForPair(const FComposableCameraTransitionTableEntry & Entry, const UComposableCameraTypeAsset * Source, const UComposableCameraTypeAsset * Target, bool * OutMatchedReverse = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:171

Compute the 2..8 specificity score (0 = non-match) of a single table entry for (Source -> Target).

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< TObjectPtr< [`UComposableCameraTransitionDataAsset`](UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > > | [`PreloadedPresets`](#preloadedpresets)  |  |

---

#### PreloadedPresets { #preloadedpresets }

```cpp
TArray< TObjectPtr< UComposableCameraTransitionDataAsset > > PreloadedPresets
```

Type: TArray< TObjectPtr< [`UComposableCameraTransitionDataAsset`](UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:190
