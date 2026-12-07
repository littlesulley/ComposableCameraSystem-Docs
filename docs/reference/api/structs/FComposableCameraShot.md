
# FComposableCameraShot { #fcomposablecamerashot }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FComposableCameraShot
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:653

Top-level Shot data. The layered composition snapshot for one shot. Three orthogonal solver layers (Placement / Aim / Lens) each take a sub-struct + a per-layer anchor spec, plus an independent Focus layer and a single Roll value composed onto the final rotation.

Targets are pure world-space objects (Actor + Bone + Offset + Bounds); they carry NO screen-space data. Screen-space composition lives on Placement (`ScreenPosition`) and Aim (`ScreenPosition`). Each tied to its own anchor.

See DesignDoc for the full data model and TechDoc for solver details.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraShotTarget`](FComposableCameraShotTarget.md#fcomposablecamerashottarget) > | [`Targets`](#targets)  | All actors tracked by this Shot, in authoring order. Index stability matters: Placement / Aim / Focus anchor specs reference indices into this array. Reordering must update those indices in lockstep. |
| [`FShotPlacement`](FShotPlacement.md#fshotplacement) | [`Placement`](#placement)  | Placement layer. Decides Position. |
| [`FShotAim`](FShotAim.md#fshotaim) | [`Aim`](#aim)  | Aim layer. Decides Rotation (Position is already set by Placement). |
| `float` | [`Roll`](#roll)  | Camera roll about its forward (look) axis, in degrees. Composed onto the output rotation as the final operation; the solver pre-rotates Aim.ScreenPosition by -Roll before solving so the screen constraint holds at any Roll. 0 = level. |
| `float` | [`RollSpeed`](#rollspeed)  | IIR damping speed for [`Roll`](#roll) (`FMath::FInterpTo` Speed semantics). `0` = no damping -> camera snaps to the authored Roll every frame (default). Positive = damped. When the designer Alt+RMB-drags Roll or a Sequencer track keys it, the camera eases into the new angle. The IIR is **wrap-aware**: a transition from +175 deg to -175 deg (visually +10 deg) takes the short way around, not the long way. Requires `PriorPose != nullptr` like the other stateful damping; first-frame seed snaps to authored. |
| [`FShotLens`](FShotLens.md#fshotlens) | [`Lens`](#lens)  | Lens layer. Decides FOV + Aperture. |
| [`FShotFocus`](FShotFocus.md#fshotfocus) | [`Focus`](#focus)  | Focus layer. Decides focus distance. Independent of pose / FOV. |

---

#### Targets { #targets }

```cpp
TArray< FComposableCameraShotTarget > Targets
```

Type: TArray< [`FComposableCameraShotTarget`](FComposableCameraShotTarget.md#fcomposablecamerashottarget) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:667

All actors tracked by this Shot, in authoring order. Index stability matters: Placement / Aim / Focus anchor specs reference indices into this array. Reordering must update those indices in lockstep.

Category is `"Shot"` (NOT a sub-category like `"Shot|Targets"`) so the array renders at the top of the Details panel, above the Placement / Aim / Lens / Focus sub-structs. Designer authoring flow is "pick the actors first, then frame them". Targets at the top reflects that.

---

#### Placement { #placement }

```cpp
FShotPlacement Placement
```

Type: [`FShotPlacement`](FShotPlacement.md#fshotplacement)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:671

Placement layer. Decides Position.

---

#### Aim { #aim }

```cpp
FShotAim Aim
```

Type: [`FShotAim`](FShotAim.md#fshotaim)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:675

Aim layer. Decides Rotation (Position is already set by Placement).

---

#### Roll { #roll }

```cpp
float Roll = 0.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:704

Camera roll about its forward (look) axis, in degrees. Composed onto the output rotation as the final operation; the solver pre-rotates Aim.ScreenPosition by -Roll before solving so the screen constraint holds at any Roll. 0 = level.

Range `[-180, 180]` deg. Kept narrow on purpose:

1. The Alt+RMB-drag Roll gesture (Section 23.13) accumulates via `FMath::UnwindDegrees`, which already maps every accumulated value into `[-180, 180]`. Numeric input through the Details panel slider is clamped to the same range, so the field's edit surfaces and authoring gesture agree on the canonical representation.
1. Values outside `[-180, 180]` are mathematically equivalent (mod 360). Extending to e.g. `[-540, 540]` would let the designer author redundant values (540 deg == 180 deg visually) and open up confusing transition behavior (a linear blend from Shot A Roll=170 to Shot B Roll=540 takes the long way around).
1. FRotator's wrap math handles in-engine values outside the range correctly. The clamp is purely a UX / authoring- canonical-form constraint, not a runtime correctness one.

If a future use case (e.g. multi-revolution roll for a transition effect) demands wider range, prefer a dedicated transition node over widening this clamp. The canonical shot Roll should stay unique-per-pose.

---

#### RollSpeed { #rollspeed }

```cpp
float RollSpeed = 0.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:718

IIR damping speed for [`Roll`](#roll) (`FMath::FInterpTo` Speed semantics). `0` = no damping -> camera snaps to the authored Roll every frame (default). Positive = damped. When the designer Alt+RMB-drags Roll or a Sequencer track keys it, the camera eases into the new angle. The IIR is **wrap-aware**: a transition from +175 deg to -175 deg (visually +10 deg) takes the short way around, not the long way. Requires `PriorPose != nullptr` like the other stateful damping; first-frame seed snaps to authored.

---

#### Lens { #lens }

```cpp
FShotLens Lens
```

Type: [`FShotLens`](FShotLens.md#fshotlens)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:722

Lens layer. Decides FOV + Aperture.

---

#### Focus { #focus }

```cpp
FShotFocus Focus
```

Type: [`FShotFocus`](FShotFocus.md#fshotfocus)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:726

Focus layer. Decides focus distance. Independent of pose / FOV.
