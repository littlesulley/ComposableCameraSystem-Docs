
# FShotLens { #fshotlens }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FShotLens
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:570

Lens layer. Decides FOV + Aperture.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EShotFOVMode`](../enumerations/Enumerations.md#eshotfovmode) | [`FOVMode`](#fovmode)  |  |
| `float` | [`ManualFOV`](#manualfov)  |  |
| `float` | [`DesiredViewportFillRatio`](#desiredviewportfillratio)  | Used iff FOVMode == SolvedFromBoundsFit. The perceptual-union-box's longest axis should occupy this fraction of the viewport. 0.5 = half the viewport's longest axis. |
| `FFloatInterval` | [`FOVClamp`](#fovclamp)  | Hard clamp on the solved FOV. |
| `float` | [`Aperture`](#aperture)  | Lens aperture (f-stops). No auto mode. Purely artistic. |
| `float` | [`FOVSpeed`](#fovspeed)  | IIR damping speed for the solved FOV (`FMath::FInterpTo` Speed semantics). `0` = no damping -> camera snaps to the authored / solved FOV every frame (default). Positive = damped. When the designer drags [`ManualFOV`](#manualfov) or `SolvedFromBoundsFit`'s solved FOV jumps (target-set composition change), the lens glides toward the new value over time. Independent of Placement.DistanceSpeed (which damps depth). Requires `PriorPose != nullptr` like the other stateful damping; first-frame seed snaps to authored. |

---

#### FOVMode { #fovmode }

```cpp
EShotFOVMode FOVMode = EShotFOVMode::Manual
```

Type: [`EShotFOVMode`](../enumerations/Enumerations.md#eshotfovmode)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:575

---

#### ManualFOV { #manualfov }

```cpp
float ManualFOV = 79.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:579

---

#### DesiredViewportFillRatio { #desiredviewportfillratio }

```cpp
float DesiredViewportFillRatio = 0.5f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:586

Used iff FOVMode == SolvedFromBoundsFit. The perceptual-union-box's longest axis should occupy this fraction of the viewport. 0.5 = half the viewport's longest axis.

---

#### FOVClamp { #fovclamp }

```cpp
FFloatInterval FOVClamp { 12.f, 100.f }
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:591

Hard clamp on the solved FOV.

---

#### Aperture { #aperture }

```cpp
float Aperture = 2.8f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:596

Lens aperture (f-stops). No auto mode. Purely artistic.

---

#### FOVSpeed { #fovspeed }

```cpp
float FOVSpeed = 0.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:610

IIR damping speed for the solved FOV (`FMath::FInterpTo` Speed semantics). `0` = no damping -> camera snaps to the authored / solved FOV every frame (default). Positive = damped. When the designer drags [`ManualFOV`](#manualfov) or `SolvedFromBoundsFit`'s solved FOV jumps (target-set composition change), the lens glides toward the new value over time. Independent of Placement.DistanceSpeed (which damps depth). Requires `PriorPose != nullptr` like the other stateful damping; first-frame seed snaps to authored.
