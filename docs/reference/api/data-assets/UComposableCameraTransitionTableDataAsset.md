
# UComposableCameraTransitionTableDataAsset { #ucomposablecameratransitiontabledataasset }

```cpp
#include <ComposableCameraTransitionTableDataAsset.h>
```

```cpp
class UComposableCameraTransitionTableDataAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:102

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
| TArray< [`FComposableCameraTransitionTableEntry`](../structs/FComposableCameraTransitionTableEntry.md#fcomposablecameratransitiontableentry) > | [`Entries`](#entries-1)  | The transition routing entries. Exact-match by (Source, Target) pair; first matching entry in declaration order wins. |

---

#### Entries { #entries-1 }

```cpp
TArray< FComposableCameraTransitionTableEntry > Entries
```

Type: TArray< [`FComposableCameraTransitionTableEntry`](../structs/FComposableCameraTransitionTableEntry.md#fcomposablecameratransitiontableentry) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:111

The transition routing entries. Exact-match by (Source, Target) pair; first matching entry in declaration order wins.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PostLoad`](#postload-8) `virtual` `override` |  |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`FindTransition`](#findtransition) `const` | Look up the transition for an exact (Source, Target) pair. |

---

#### PostLoad { #postload-8 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:118

---

#### FindTransition { #findtransition }

`const`

```cpp
UComposableCameraTransitionBase * FindTransition(const UComposableCameraTypeAsset * Source, const UComposableCameraTypeAsset * Target) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:128

Look up the transition for an exact (Source, Target) pair.

**Returns**

The matched transition, or nullptr if no entry matches.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `Source` | const [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The currently-active camera's type asset. Returns nullptr if null. |
| `Target` | const [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The camera type asset being activated. Returns nullptr if null. |
