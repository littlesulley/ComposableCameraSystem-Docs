
# FShotAim { #fshotaim }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FShotAim
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:525

Aim layer. Decides camera ROTATION (Position is already determined by the Placement layer).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec) | [`AimAnchor`](#aimanchor)  | Where in the world the camera LOOKS AT. Independent of Placement's anchor. When they differ, you get OTS / two-shot framing for free. Resolved from the Shot's Targets list (or a fixed world point). |
| [`EShotAimMode`](../enumerations/Enumerations.md#eshotaimmode) | [`Mode`](#mode)  | Selects how Rotation is computed. Currently a single mode (LookAtAnchor); kept as an enum for symmetry with PlacementMode and future expansion (e.g. ManualEuler). |
| `FVector2D` | [`ScreenPosition`](#screenposition)  | Where the resolved aim anchor should land on screen, normalized to [-0.5, 0.5]. With `AimZones.bEnabled == false` this is a hard rotation constraint. The closed-form solver satisfies it exactly via `SolveCameraRotationForScreenTarget` every frame. With `AimZones.bEnabled == true` this becomes the *target* position the anchor is damped toward (and the center of the zone rectangles). |
| [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones) | [`AimZones`](#aimzones)  | Cinemachine-style screen-space framing zones for `Aim.ScreenPosition`. Only meaningful for `AimMode == LookAtAnchor` (NoOp ignores ScreenPosition entirely). When enabled the closed-form rotation solver runs against the zone-derived effective screen target instead of the raw authored [`ScreenPosition`](#screenposition). See [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones) for the algorithm. |

---

#### AimAnchor { #aimanchor }

```cpp
FComposableCameraAnchorSpec AimAnchor
```

Type: [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:533

Where in the world the camera LOOKS AT. Independent of Placement's anchor. When they differ, you get OTS / two-shot framing for free. Resolved from the Shot's Targets list (or a fixed world point).

---

#### Mode { #mode }

```cpp
EShotAimMode Mode = EShotAimMode::LookAtAnchor
```

Type: [`EShotAimMode`](../enumerations/Enumerations.md#eshotaimmode)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:539

Selects how Rotation is computed. Currently a single mode (LookAtAnchor); kept as an enum for symmetry with PlacementMode and future expansion (e.g. ManualEuler).

---

#### ScreenPosition { #screenposition }

```cpp
FVector2D ScreenPosition = FVector2D::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:551

Where the resolved aim anchor should land on screen, normalized to [-0.5, 0.5]. With `AimZones.bEnabled == false` this is a hard rotation constraint. The closed-form solver satisfies it exactly via `SolveCameraRotationForScreenTarget` every frame. With `AimZones.bEnabled == true` this becomes the *target* position the anchor is damped toward (and the center of the zone rectangles).

---

#### AimZones { #aimzones }

```cpp
FShotScreenZones AimZones
```

Type: [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:563

Cinemachine-style screen-space framing zones for `Aim.ScreenPosition`. Only meaningful for `AimMode == LookAtAnchor` (NoOp ignores ScreenPosition entirely). When enabled the closed-form rotation solver runs against the zone-derived effective screen target instead of the raw authored [`ScreenPosition`](#screenposition). See [`FShotScreenZones`](FShotScreenZones.md#fshotscreenzones) for the algorithm.
