
# FShotPlacement { #fshotplacement }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FShotPlacement
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:371

Placement layer. Decides camera POSITION. Layered architecture: the solver runs Placement first to get a Position, then Aim (which only decides Rotation), then Lens (FOV), then Focus.

Anchor concepts unified: Placement's anchor is the world point the camera is placed RELATIVE TO; Aim's anchor (separate field on [`FShotAim`](FShotAim.md#fshotaim)) is the world point the camera LOOKS AT. They can be the same (standard third-person) or different (OTS. Placed near A, looking at B).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec) | [`PlacementAnchor`](#placementanchor)  | Where in the world the camera is placed RELATIVE to. Resolved from the Shot's Targets list (or a fixed world point). |
| [`EShotPlacementMode`](../enumerations/Enumerations.md#eshotplacementmode) | [`Mode`](#mode-2)  | Selects how Position is computed. |
| [`EShotPlacementBasisFrame`](../enumerations/Enumerations.md#eshotplacementbasisframe) | [`BasisFrame`](#basisframe)  | Reference-frame selector for [`LocalCameraDirection`](#localcameradirection). World means global axes; InheritFromActor means the basis actor's world quat. Only consumed in `AnchorOrbit` mode (pure spherical); the `AnchorAtScreen` mode borrows its forward axis from Aim and has no need for a basis. |
| `int32` | [`BasisActorIndex`](#basisactorindex)  | Index into Targets. The actor whose world quat is the basis when `BasisFrame == InheritFromActor`. Falls back to World basis when out of range or the actor is null. AnchorOrbit-only. |
| `int32` | [`BasisSecondaryTargetIndex`](#basissecondarytargetindex)  | B endpoint of TwoTargetAxis. Coincident/unresolved endpoints use World basis. |
| `FVector2D` | [`LocalCameraDirection`](#localcameradirection)  | Camera position direction in BasisFrame's basis, expressed as (Yaw, Pitch) in degrees. AnchorOrbit-only -`AnchorAtScreen` derives camera position from the placement screen constraint and Aim rotation seed, no spherical direction parameter. Roll about the look axis is authored separately on the Shot's top-level `Roll` field. |
| `float` | [`Distance`](#distance)  | Camera-to-PlacementAnchor distance in world units (cm). Semantics depend on Mode: |
| `float` | [`DistanceSpeed`](#distancespeed)  | IIR damping speed for [`Distance`](#distance) (`FMath::FInterpTo` Speed semantics). `0` = no damping -> camera snaps to the authored Distance every frame (default behavior). Positive = damped. When the designer drags the Distance slider or a Sequencer track keys it, the camera glides toward the new value over time instead of teleporting. Higher values = snappier; lower values = heavier camera. Independent of the screen-space framing zones (which damp X / Y); this damps Z. |
| `FVector2D` | [`ScreenPosition`](#screenposition-1)  | `AnchorAtScreen`-only. Where the resolved PlacementAnchor should land on screen, normalized to [-0.5, 0.5] -(0, 0) is screen center. The placement pass positions the camera so PlacementAnchor lands at this screen point under an assumed rotation. The Aim pass then solves rotation for AimAnchor. On activation / reseed, the solver may run a bounded joint seed to reduce first-frame drift. |
| [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones) | [`PlacementZones`](#placementzones)  | Cinemachine-style screen-space framing zones for `Placement.ScreenPosition`. Only consumed in `AnchorAtScreen` placement mode (where placement actually produces a screen-position constraint on PlacementAnchor); ignored in `AnchorOrbit` (no `Placement.ScreenPosition`) and [`FixedWorldPosition`](#fixedworldposition) (placement is world-locked, not screen-driven). |
| `FVector` | [`FixedWorldPosition`](#fixedworldposition)  | Used iff `Mode == FixedWorldPosition`. Camera lives at this world point; PlacementAnchor / Distance / Direction / ScreenPosition are ignored in this mode. |

---

#### PlacementAnchor { #placementanchor }

```cpp
FComposableCameraAnchorSpec PlacementAnchor
```

Type: [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:388

Where in the world the camera is placed RELATIVE to. Resolved from the Shot's Targets list (or a fixed world point).

---

#### Mode { #mode-2 }

```cpp
EShotPlacementMode Mode = EShotPlacementMode::AnchorOrbit
```

Type: [`EShotPlacementMode`](../enumerations/Enumerations.md#eshotplacementmode)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:392

Selects how Position is computed.

---

#### BasisFrame { #basisframe }

```cpp
EShotPlacementBasisFrame BasisFrame = EShotPlacementBasisFrame::InheritFromActor
```

Type: [`EShotPlacementBasisFrame`](../enumerations/Enumerations.md#eshotplacementbasisframe)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:403

Reference-frame selector for [`LocalCameraDirection`](#localcameradirection). World means global axes; InheritFromActor means the basis actor's world quat. Only consumed in `AnchorOrbit` mode (pure spherical); the `AnchorAtScreen` mode borrows its forward axis from Aim and has no need for a basis.

---

#### BasisActorIndex { #basisactorindex }

```cpp
int32 BasisActorIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:410

Index into Targets. The actor whose world quat is the basis when `BasisFrame == InheritFromActor`. Falls back to World basis when out of range or the actor is null. AnchorOrbit-only.

---

#### BasisSecondaryTargetIndex { #basissecondarytargetindex }

```cpp
int32 BasisSecondaryTargetIndex = 1
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:415

B endpoint of TwoTargetAxis. Coincident/unresolved endpoints use World basis.

---

#### LocalCameraDirection { #localcameradirection }

```cpp
FVector2D LocalCameraDirection = FVector2D(180.f, 0.f)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:424

Camera position direction in BasisFrame's basis, expressed as (Yaw, Pitch) in degrees. AnchorOrbit-only -`AnchorAtScreen` derives camera position from the placement screen constraint and Aim rotation seed, no spherical direction parameter. Roll about the look axis is authored separately on the Shot's top-level `Roll` field.

---

#### Distance { #distance }

```cpp
float Distance = 200.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:457

Camera-to-PlacementAnchor distance in world units (cm). Semantics depend on Mode:

* AnchorOrbit: Euclidean. Measured along the unit direction vector implied by [`LocalCameraDirection`](#localcameradirection). In the typical case where camera looks at the placement anchor, this equals the cam-frame depth.
* AnchorAtScreen: cam-frame depth (X coordinate of PlacementAnchor under the assumed camera rotation used by the placement pass). Designer thinks "I want PlacementAnchor
    this far in front of camera" regardless of where the lateral offset lands it.

Range `[1, 10000]` cm = `[1cm, 100m]`. Floor matches the solver's pre-flight check (1cm prevents division by ~0 in screen-space placement math). Ceiling is a sanity cap against typo / scroll-spam pushing Distance to ~1e9. The solver's float math degrades well before that, so a hard 100m clamp is cheaper to enforce here than to chase down NaN poses downstream. 100m covers the vast majority of in-engine framing (character / interior / vehicle scale); projects that genuinely need >100m can lift this manually - promote to a project setting if the need recurs.

`SliderExponent = "3.0"` weights the Details-panel drag toward the low end of the range so dragging at <1000 cm (the typical framing scale) doesn't blast past the value the designer is trying to hit. Picked over a fixed `Delta = "1.0"` because at high-end values (multi-km vista shots) a fixed-cm-per-pixel rate would be agonizingly slow.

---

#### DistanceSpeed { #distancespeed }

```cpp
float DistanceSpeed = 0.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:475

IIR damping speed for [`Distance`](#distance) (`FMath::FInterpTo` Speed semantics). `0` = no damping -> camera snaps to the authored Distance every frame (default behavior). Positive = damped. When the designer drags the Distance slider or a Sequencer track keys it, the camera glides toward the new value over time instead of teleporting. Higher values = snappier; lower values = heavier camera. Independent of the screen-space framing zones (which damp X / Y); this damps Z.

Skipped in [`FixedWorldPosition`](#fixedworldposition) mode (Distance is unused there). Requires `PriorPose != nullptr` like the rest of the stateful solver. First-frame seed snaps to authored value, damping kicks in from frame 2 onward.

---

#### ScreenPosition { #screenposition-1 }

```cpp
FVector2D ScreenPosition = FVector2D::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:491

`AnchorAtScreen`-only. Where the resolved PlacementAnchor should land on screen, normalized to [-0.5, 0.5] -(0, 0) is screen center. The placement pass positions the camera so PlacementAnchor lands at this screen point under an assumed rotation. The Aim pass then solves rotation for AimAnchor. On activation / reseed, the solver may run a bounded joint seed to reduce first-frame drift.

Requires `Aim.Mode == LookAtAnchor` AND `AimAnchor != PlacementAnchor`. The screen-seeded solve degenerates without both. Solver logs a warning and skips pose update otherwise.

---

#### PlacementZones { #placementzones }

```cpp
FShotScreenZones PlacementZones
```

Type: [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:508

Cinemachine-style screen-space framing zones for `Placement.ScreenPosition`. Only consumed in `AnchorAtScreen` placement mode (where placement actually produces a screen-position constraint on PlacementAnchor); ignored in `AnchorOrbit` (no `Placement.ScreenPosition`) and [`FixedWorldPosition`](#fixedworldposition) (placement is world-locked, not screen-driven).

When enabled the placement solve runs against the zone-derived effective screen target instead of the raw authored [`ScreenPosition`](#screenposition-1), with damping applied in screen space. Anchor inside the dead zone produces zero error ->the camera holds its previous `LastOutputPose`. See [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones) for the algorithm description.

---

#### FixedWorldPosition { #fixedworldposition }

```cpp
FVector FixedWorldPosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:517

Used iff `Mode == FixedWorldPosition`. Camera lives at this world point; PlacementAnchor / Distance / Direction / ScreenPosition are ignored in this mode.

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`MinDistance`](#mindistance) `static` `constexpr` | Authoring range for [`Distance`](#distance), in cm. Mirrored by the field's `ClampMin` / `ClampMax` UPROPERTY meta. But since UPROPERTY meta only enforces clamping at the Details-panel input layer, all *code* writers (gestures, reverse-solve, BP setters, runtime) must go through `FMath::Clamp(..., MinDistance, MaxDistance)` to keep the canonical range in sync. See the [`Distance`](#distance) field comment for the rationale behind the bounds. |
| `float` | [`MaxDistance`](#maxdistance) `static` `constexpr` |  |

---

#### MinDistance { #mindistance }

`static` `constexpr`

```cpp
float MinDistance = 1.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:382

Authoring range for [`Distance`](#distance), in cm. Mirrored by the field's `ClampMin` / `ClampMax` UPROPERTY meta. But since UPROPERTY meta only enforces clamping at the Details-panel input layer, all *code* writers (gestures, reverse-solve, BP setters, runtime) must go through `FMath::Clamp(..., MinDistance, MaxDistance)` to keep the canonical range in sync. See the [`Distance`](#distance) field comment for the rationale behind the bounds.

---

#### MaxDistance { #maxdistance }

`static` `constexpr`

```cpp
float MaxDistance = 10000.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:383
