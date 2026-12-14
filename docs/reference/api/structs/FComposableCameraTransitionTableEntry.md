
# FComposableCameraTransitionTableEntry { #fcomposablecameratransitiontableentry }

```cpp
#include <ComposableCameraTransitionTableDataAsset.h>
```

```cpp
struct FComposableCameraTransitionTableEntry
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:27

One entry in the transition routing table.

Supports exact (Source -> Target) pairs, optional bidirectional matching (Source <-> Target), explicit wildcard opt-ins (bMatchAnySource / bMatchAnyTarget), and reusable TransitionPreset data assets. Both endpoints contribute to the [routing score](../../../user-guide/transitions-and-blending.md#how-the-matrix-picks-a-rule).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bMatchAnySource`](#bmatchanysource)  | When true, matches any source camera type (including initial activation with null source). |
| TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`SourceTypeAsset`](#sourcetypeasset-1)  | Source camera type asset (optional when bMatchAnySource is true or SourceTagQuery is authored). |
| `FGameplayTagQuery` | [`SourceTagQuery`](#sourcetagquery)  | Optional GameplayTag query matching Source->CameraTags (can be used standalone as a tag wildcard or combined with SourceTypeAsset). |
| `bool` | [`bMatchAnyTarget`](#bmatchanytarget)  | When true, matches any target camera type. |
| TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`TargetTypeAsset`](#targettypeasset)  | Target camera type asset (optional when bMatchAnyTarget is true or TargetTagQuery is authored). |
| `FGameplayTagQuery` | [`TargetTagQuery`](#targettagquery)  | Optional GameplayTag query matching Target->CameraTags (can be used standalone as a tag wildcard or combined with TargetTypeAsset). |
| `bool` | [`bBidirectional`](#bbidirectional)  | When true, this entry also matches the reverse direction (Target -> Source). |
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`Transition`](#transition-2)  | Inline transition instance to use (takes priority over TransitionPreset when non-null). |
| TSoftObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`TransitionPreset`](#transitionpreset)  | Optional reusable transition preset asset used when inline Transition is null. |
| `FString` | [`DisplayTitle`](#displaytitle-1)  | Computed display string for the array header (e.g. "ThirdPerson -> FirstPerson"). |

---

#### bMatchAnySource { #bmatchanysource }

```cpp
bool bMatchAnySource = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:33

When true, matches any source camera type (including initial activation with null source).

---

#### SourceTypeAsset { #sourcetypeasset-1 }

```cpp
TSoftObjectPtr< UComposableCameraTypeAsset > SourceTypeAsset
```

Type: TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:37

Source camera type asset (optional when bMatchAnySource is true or SourceTagQuery is authored).

---

#### SourceTagQuery { #sourcetagquery }

```cpp
FGameplayTagQuery SourceTagQuery
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:41

Optional GameplayTag query matching Source->CameraTags (can be used standalone as a tag wildcard or combined with SourceTypeAsset).

---

#### bMatchAnyTarget { #bmatchanytarget }

```cpp
bool bMatchAnyTarget = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:45

When true, matches any target camera type.

---

#### TargetTypeAsset { #targettypeasset }

```cpp
TSoftObjectPtr< UComposableCameraTypeAsset > TargetTypeAsset
```

Type: TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:49

Target camera type asset (optional when bMatchAnyTarget is true or TargetTagQuery is authored).

---

#### TargetTagQuery { #targettagquery }

```cpp
FGameplayTagQuery TargetTagQuery
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:53

Optional GameplayTag query matching Target->CameraTags (can be used standalone as a tag wildcard or combined with TargetTypeAsset).

---

#### bBidirectional { #bbidirectional }

```cpp
bool bBidirectional = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:57

When true, this entry also matches the reverse direction (Target -> Source).

---

#### Transition { #transition-2 }

```cpp
TObjectPtr< UComposableCameraTransitionBase > Transition
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:61

Inline transition instance to use (takes priority over TransitionPreset when non-null).

---

#### TransitionPreset { #transitionpreset }

```cpp
TSoftObjectPtr< UComposableCameraTransitionDataAsset > TransitionPreset
```

Type: TSoftObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:65

Optional reusable transition preset asset used when inline Transition is null.

---

#### DisplayTitle { #displaytitle-1 }

```cpp
FString DisplayTitle
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:69

Computed display string for the array header (e.g. "ThirdPerson -> FirstPerson").

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`UpdateDisplayTitle`](#updatedisplaytitle)  | Rebuild DisplayTitle from current Source/Target. |
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`ResolveEntryTransition`](#resolveentrytransition) `const` | Resolve inline Transition or reusable TransitionPreset->Transition. |

---

#### UpdateDisplayTitle { #updatedisplaytitle }

```cpp
void UpdateDisplayTitle()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:72

Rebuild DisplayTitle from current Source/Target.

---

#### ResolveEntryTransition { #resolveentrytransition }

`const`

```cpp
UComposableCameraTransitionBase * ResolveEntryTransition() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:75

Resolve inline Transition or reusable TransitionPreset->Transition.
