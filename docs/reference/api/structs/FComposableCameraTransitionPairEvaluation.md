
# FComposableCameraTransitionPairEvaluation { #fcomposablecameratransitionpairevaluation }

```cpp
#include <ComposableCameraTransitionTableDataAsset.h>
```

```cpp
struct FComposableCameraTransitionPairEvaluation
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:96

Detailed evaluation & conflict diagnostic result for a single (Source, Target) camera pair. Shared identically between runtime FindTransition() and the Editor's 2D Transition Matrix view.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) * | [`ResolvedTransition`](#resolvedtransition)  |  |
| [`EComposableCameraTransitionResolutionSource`](../enumerations/Enumerations.md#ecomposablecameratransitionresolutionsource) | [`ResolutionSource`](#resolutionsource)  |  |
| `int32` | [`WinningEntryIndex`](#winningentryindex)  |  |
| `int32` | [`WinningScore`](#winningscore)  |  |
| `bool` | [`bMatchedViaReverseDirection`](#bmatchedviareversedirection)  |  |
| `TArray< int32, TInlineAllocator< 2 > >` | [`ShadowedEqualScoreEntryIndices`](#shadowedequalscoreentryindices)  | Subsequent entries in declaration order that scored identically to WinningScore (silently shadowed!). |
| `TArray< int32, TInlineAllocator< 2 > >` | [`SkippedEmptyTransitionEntryIndices`](#skippedemptytransitionentryindices)  | Matching entries skipped because both inline Transition and TransitionPreset were unset. |

---

#### ResolvedTransition { #resolvedtransition }

```cpp
UComposableCameraTransitionBase * ResolvedTransition = nullptr
```

Type: [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) *

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:98

---

#### ResolutionSource { #resolutionsource }

```cpp
EComposableCameraTransitionResolutionSource ResolutionSource = EComposableCameraTransitionResolutionSource::HardCut
```

Type: [`EComposableCameraTransitionResolutionSource`](../enumerations/Enumerations.md#ecomposablecameratransitionresolutionsource)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:99

---

#### WinningEntryIndex { #winningentryindex }

```cpp
int32 WinningEntryIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:100

---

#### WinningScore { #winningscore }

```cpp
int32 WinningScore = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:101

---

#### bMatchedViaReverseDirection { #bmatchedviareversedirection }

```cpp
bool bMatchedViaReverseDirection = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:102

---

#### ShadowedEqualScoreEntryIndices { #shadowedequalscoreentryindices }

```cpp
TArray< int32, TInlineAllocator< 2 > > ShadowedEqualScoreEntryIndices
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:105

Subsequent entries in declaration order that scored identically to WinningScore (silently shadowed!).

---

#### SkippedEmptyTransitionEntryIndices { #skippedemptytransitionentryindices }

```cpp
TArray< int32, TInlineAllocator< 2 > > SkippedEmptyTransitionEntryIndices
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:108

Matching entries skipped because both inline Transition and TransitionPreset were unset.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`HasConflictWarning`](#hasconflictwarning) `const` `inline` |  |

---

#### HasConflictWarning { #hasconflictwarning }

`const` `inline`

```cpp
inline bool HasConflictWarning() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:110
