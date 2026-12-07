
# FComposableCameraAnchorSpec { #fcomposablecameraanchorspec }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FComposableCameraAnchorSpec
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:196

Resolves a single world-space anchor point from various sources. Reused by [`FShotPlacement::PlacementAnchor`](FShotPlacement.md#placementanchor), [`FShotAim::AimAnchor`](FShotAim.md#aimanchor), and [`FShotFocus::FocusAnchor`](FShotFocus.md#focusanchor). Three different roles, one shape.

Three modes:

* SingleTarget: anchor = one target's pivot
* WeightedWorldCentroid: anchor = weighted centroid of N targets
* FixedWorldPosition: anchor = an explicit world point

Properties are BlueprintReadOnly because Shot data is designer-authored.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EShotAnchorMode`](../enumerations/Enumerations.md#eshotanchormode) | [`Mode`](#mode-3)  |  |
| `int32` | [`TargetIndex`](#targetindex)  | Index into the owning Shot's Targets array. Used iff Mode == SingleTarget. Validated >= 0 && < Targets.Num() at solve time. |
| TArray< [`FComposableCameraAnchorTargetWeight`](FComposableCameraAnchorTargetWeight.md#fcomposablecameraanchortargetweight) > | [`WeightedTargets`](#weightedtargets)  | Per-target weights for WeightedWorldCentroid mode. |
| `FVector` | [`WorldPosition`](#worldposition)  | Explicit world-space point, used iff Mode == FixedWorldPosition. |

---

#### Mode { #mode-3 }

```cpp
EShotAnchorMode Mode = EShotAnchorMode::SingleTarget
```

Type: [`EShotAnchorMode`](../enumerations/Enumerations.md#eshotanchormode)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:201

---

#### TargetIndex { #targetindex }

```cpp
int32 TargetIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:207

Index into the owning Shot's Targets array. Used iff Mode == SingleTarget. Validated >= 0 && < Targets.Num() at solve time.

---

#### WeightedTargets { #weightedtargets }

```cpp
TArray< FComposableCameraAnchorTargetWeight > WeightedTargets
```

Type: TArray< [`FComposableCameraAnchorTargetWeight`](FComposableCameraAnchorTargetWeight.md#fcomposablecameraanchortargetweight) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:212

Per-target weights for WeightedWorldCentroid mode.

---

#### WorldPosition { #worldposition }

```cpp
FVector WorldPosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:217

Explicit world-space point, used iff Mode == FixedWorldPosition.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`ResolveWorldPosition`](#resolveworldposition) `const` | Resolves to a single world point given the Shot's full target list. Returns false (OutPos unchanged) when: SingleTarget - TargetIndex out of range OR Actor null WeightedCentroid . No entry has Weight > 0 AND a valid Actor FixedWorldPosition. Never (always returns true) |

---

#### ResolveWorldPosition { #resolveworldposition }

`const`

```cpp
bool ResolveWorldPosition(TConstArrayView< FComposableCameraShotTarget > Targets, FVector & OutPos) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:226

Resolves to a single world point given the Shot's full target list. Returns false (OutPos unchanged) when: SingleTarget - TargetIndex out of range OR Actor null WeightedCentroid . No entry has Weight > 0 AND a valid Actor FixedWorldPosition. Never (always returns true)
