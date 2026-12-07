
# FComposableCameraShotTarget { #fcomposablecamerashottarget }

```cpp
#include <ComposableCameraShotTarget.h>
```

```cpp
struct FComposableCameraShotTarget
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:72

Per-Actor data within a single [FComposableCameraShot](FComposableCameraShot.md#fcomposablecamerashot). Targets are PURELY world-space objects: identity (Actor + Bone + Offset via the embedded [`FComposableCameraTargetInfo`](FComposableCameraTargetInfo.md#fcomposablecameratargetinfo)) plus an optional bounding box used by the FOV bounds-fit solve. Targets do NOT carry screen-space composition data. Screen-space composition lives on the Shot's Placement / Aim layers: [`FShotPlacement::ScreenPosition`](FShotPlacement.md#screenposition-1) for where the placement anchor lands, and [`FShotAim::ScreenPosition`](FShotAim.md#screenposition) for where the aim anchor lands.

Properties are BlueprintReadOnly per the Shot system's "no runtime BP API
for mutating Shot data" principle.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`SubjectId`](#subjectid)  | Stable instance-channel identity. Legacy shots may leave this invalid until instanced. |
| [`FComposableCameraTargetInfo`](FComposableCameraTargetInfo.md#fcomposablecameratargetinfo) | [`Target`](#target)  | Identity + pivot resolution. Drives the world point this target contributes to all solver passes. |
| [`EShotTargetBoundsShape`](../enumerations/Enumerations.md#eshottargetboundsshape) | [`BoundsShape`](#boundsshape)  |  |
| `FVector` | [`ManualBoundsExtent`](#manualboundsextent)  | Half-extent in world units; used iff BoundsShape == ManualExtent. |
| [`EBoundsCachePolicy`](../enumerations/Enumerations.md#eboundscachepolicy) | [`BoundsCachePolicy`](#boundscachepolicy)  | Cache refresh policy when BoundsShape == AutoFromComponentBounds. |
| `int32` | [`BoundsRefreshIntervalFrames`](#boundsrefreshintervalframes)  | Refresh interval in frames when BoundsCachePolicy == Periodic. |
| `FVector` | [`CachedAutoBoundsExtent`](#cachedautoboundsextent)  | Snapshot of Actor->GetComponentsBoundingBox().GetExtent(). Populated via [RefreshAutoBoundsCache()](#refreshautoboundscache). Never read directly by user code; go through [GetEffectiveBoundsExtent()](#geteffectiveboundsextent) which dispatches on BoundsShape. |
| `TWeakObjectPtr< class UPrimitiveComponent >` | [`CachedBoundsMeshComponent`](#cachedboundsmeshcomponent)  | Cached weak ref to the actor's first SkeletalMesh / StaticMesh component used by [`RefreshAutoBoundsCache`](#refreshautoboundscache). Polish P.1. Without this, `Live`-policy refreshes call `Actor->FindComponentByClass<...>()` per tick per target (`O(actor.Components.Num())` linear walk), which accumulates measurably on character actors with 30+ components in a 4-target Shot at 60fps. With the cache, `Live` reduces to a weak-ptr validity check + a `Bounds.GetBox()` read; only invalidation (actor swap, component destroyed) re-runs `FindComponentByClass`. |
| `FName` | [`CachedBoundsSourceComponentName`](#cachedboundssourcecomponentname)  | Cache key includes None, so clearing an explicit component restores auto selection. |
| `float` | [`BoundsContributionWeight`](#boundscontributionweight)  | Importance weight of this target's bounds in the FOV bounds-fit solve. Drives the BlackEye-style "perceptual union box" sizing: high-weight targets dominate the resulting box, low-weight ones contribute proportionally less. 0 = target has bounds but doesn't drive FOV. Clamped [0, 1]. Only ratios matter in the perceptual-box math, the [0, 1] convention keeps Details-panel intent readable. |

---

#### SubjectId { #subjectid }

```cpp
FGuid SubjectId
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:78

Stable instance-channel identity. Legacy shots may leave this invalid until instanced.

---

#### Target { #target }

```cpp
FComposableCameraTargetInfo Target
```

Type: [`FComposableCameraTargetInfo`](FComposableCameraTargetInfo.md#fcomposablecameratargetinfo)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:83

Identity + pivot resolution. Drives the world point this target contributes to all solver passes.

---

#### BoundsShape { #boundsshape }

```cpp
EShotTargetBoundsShape BoundsShape = EShotTargetBoundsShape::None
```

Type: [`EShotTargetBoundsShape`](../enumerations/Enumerations.md#eshottargetboundsshape)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:88

---

#### ManualBoundsExtent { #manualboundsextent }

```cpp
FVector ManualBoundsExtent = FVector(50.f)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:93

Half-extent in world units; used iff BoundsShape == ManualExtent.

---

#### BoundsCachePolicy { #boundscachepolicy }

```cpp
EBoundsCachePolicy BoundsCachePolicy = EBoundsCachePolicy::StaticSnapshot
```

Type: [`EBoundsCachePolicy`](../enumerations/Enumerations.md#eboundscachepolicy)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:98

Cache refresh policy when BoundsShape == AutoFromComponentBounds.

---

#### BoundsRefreshIntervalFrames { #boundsrefreshintervalframes }

```cpp
int32 BoundsRefreshIntervalFrames = 30
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:103

Refresh interval in frames when BoundsCachePolicy == Periodic.

---

#### CachedAutoBoundsExtent { #cachedautoboundsextent }

```cpp
FVector CachedAutoBoundsExtent = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:114

Snapshot of Actor->GetComponentsBoundingBox().GetExtent(). Populated via [RefreshAutoBoundsCache()](#refreshautoboundscache). Never read directly by user code; go through [GetEffectiveBoundsExtent()](#geteffectiveboundsextent) which dispatches on BoundsShape.

Marked Transient: the cache is rebuilt at Shot activation and is never serialized.

---

#### CachedBoundsMeshComponent { #cachedboundsmeshcomponent }

```cpp
TWeakObjectPtr< class UPrimitiveComponent > CachedBoundsMeshComponent
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:135

Cached weak ref to the actor's first SkeletalMesh / StaticMesh component used by [`RefreshAutoBoundsCache`](#refreshautoboundscache). Polish P.1. Without this, `Live`-policy refreshes call `Actor->FindComponentByClass<...>()` per tick per target (`O(actor.Components.Num())` linear walk), which accumulates measurably on character actors with 30+ components in a 4-target Shot at 60fps. With the cache, `Live` reduces to a weak-ptr validity check + a `Bounds.GetBox()` read; only invalidation (actor swap, component destroyed) re-runs `FindComponentByClass`.

Stored as `TWeakObjectPtr<UPrimitiveComponent>` (the common base of SkelMesh + StaticMesh) so the same field handles either class. Mutable so the const-method [`GetEffectiveBoundsExtent`](#geteffectiveboundsextent) could still do a read-side validity check if needed; current callers only mutate via [`RefreshAutoBoundsCache`](#refreshautoboundscache) (already non-const). Transient so the cache doesn't persist across save/load. Actors must re-resolve on first tick after load.

---

#### CachedBoundsSourceComponentName { #cachedboundssourcecomponentname }

```cpp
FName CachedBoundsSourceComponentName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:138

Cache key includes None, so clearing an explicit component restores auto selection.

---

#### BoundsContributionWeight { #boundscontributionweight }

```cpp
float BoundsContributionWeight = 1.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:151

Importance weight of this target's bounds in the FOV bounds-fit solve. Drives the BlackEye-style "perceptual union box" sizing: high-weight targets dominate the resulting box, low-weight ones contribute proportionally less. 0 = target has bounds but doesn't drive FOV. Clamped [0, 1]. Only ratios matter in the perceptual-box math, the [0, 1] convention keeps Details-panel intent readable.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RefreshAutoBoundsCache`](#refreshautoboundscache)  | Refreshes CachedAutoBoundsExtent from Actor's component bounds. No-op when BoundsShape != AutoFromComponentBounds OR Target.Actor is null. Call from: (a) Shot Editor on Actor pick / BoundsShape toggle; (b) Runtime when the Shot becomes active in LS; (c) Periodic / Live tick if the policy demands. |
| `FVector` | [`GetEffectiveBoundsExtent`](#geteffectiveboundsextent) `const` | Returns the effective bounds half-extent based on BoundsShape: None -> FVector::ZeroVector (target ignored by FOV solve) ManualExtent -> ManualBoundsExtent AutoFromComponentBounds -> CachedAutoBoundsExtent (zero if cache cold. Degrades silently to "no bounds") |

---

#### RefreshAutoBoundsCache { #refreshautoboundscache }

```cpp
void RefreshAutoBoundsCache()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:167

Refreshes CachedAutoBoundsExtent from Actor's component bounds. No-op when BoundsShape != AutoFromComponentBounds OR Target.Actor is null. Call from: (a) Shot Editor on Actor pick / BoundsShape toggle; (b) Runtime when the Shot becomes active in LS; (c) Periodic / Live tick if the policy demands.

Walks the actor's component hierarchy via GetComponentsBoundingBox (O(component count)). Never call from per-frame code unless the cache policy is Live.

---

#### GetEffectiveBoundsExtent { #geteffectiveboundsextent }

`const`

```cpp
FVector GetEffectiveBoundsExtent() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:176

Returns the effective bounds half-extent based on BoundsShape: None -> FVector::ZeroVector (target ignored by FOV solve) ManualExtent -> ManualBoundsExtent AutoFromComponentBounds -> CachedAutoBoundsExtent (zero if cache cold. Degrades silently to "no bounds")
