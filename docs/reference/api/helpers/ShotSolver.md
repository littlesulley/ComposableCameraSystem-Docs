
# ShotSolver { #shotsolver }

Composition Solver for [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot). Three-layer pipeline (Placement -> Aim -> Lens) plus independent Focus and Roll composition.

### Classes

| Name | Description |
|------|-------------|
| [`FShotSolveContext`](../structs/FShotSolveContext.md#fshotsolvecontext) |  |
| [`FShotSolveResult`](../structs/FShotSolveResult.md#fshotsolveresult) |  |
| [`FShotPriorPose`](../structs/FShotPriorPose.md#fshotpriorpose) |  |

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`ClampAuthoredScreenPosition`](#clampauthoredscreenposition) `inline` |  |
| `FVector2D` | [`PreRotateScreenForRoll`](#prerotatescreenforroll) `inline` |  |
| `float` | [`DampAngleDeg`](#dampangledeg) `inline` |  |
| `FQuat` | [`ResolvePlacementBasis`](#resolveplacementbasis)  |  |
| `FVector` | [`SolveAnchorOrbitPosition`](#solveanchororbitposition)  |  |
| `FVector2D` | [`ApplyScreenZones`](#applyscreenzones)  |  |
| `FVector2D` | [`ResolveEffectiveScreenTarget`](#resolveeffectivescreentarget)  |  |
| `bool` | [`SolveAnchorAtScreenPos`](#solveanchoratscreenpos)  |  |
| `FRotator` | [`SolveLookAtAnchorRotation`](#solvelookatanchorrotation)  |  |
| `bool` | [`SolveAnchorAtScreenLookAtJointSeed`](#solveanchoratscreenlookatjointseed)  |  |
| `bool` | [`SolvePlacement`](#solveplacement)  |  |
| `bool` | [`SolveAim`](#solveaim)  |  |
| `float` | [`SolvePerceptualUnionBoxFOV`](#solveperceptualunionboxfov)  |  |
| `float` | [`SolveLens`](#solvelens)  |  |
| `float` | [`SolveFocus`](#solvefocus)  |  |
| [`FShotSolveResult`](../structs/FShotSolveResult.md#fshotsolveresult) | [`SolveShot`](#solveshot)  |  |

---

#### ClampAuthoredScreenPosition { #clampauthoredscreenposition }

`inline`

```cpp
inline bool ClampAuthoredScreenPosition(FVector2D & InOutScreenPos)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:45

---

#### PreRotateScreenForRoll { #prerotatescreenforroll }

`inline`

```cpp
inline FVector2D PreRotateScreenForRoll(const FVector2D & Authored, float CosRoll, float SinRoll, float AspectRatio)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:53

---

#### DampAngleDeg { #dampangledeg }

`inline`

```cpp
inline float DampAngleDeg(float LastDeg, float TargetDeg, float DeltaTime, float Speed)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:61

---

#### ResolvePlacementBasis { #resolveplacementbasis }

```cpp
FQuat ResolvePlacementBasis(const FComposableCameraShot & Shot)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:72

---

#### SolveAnchorOrbitPosition { #solveanchororbitposition }

```cpp
FVector SolveAnchorOrbitPosition(const FVector & AnchorPos, const FQuat & BasisQuat, float Distance, const FVector2D & LocalCameraDirection, const FVector2D & ScreenPosition, float TanHalfHOR, float AspectRatio)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:74

---

#### ApplyScreenZones { #applyscreenzones }

```cpp
FVector2D ApplyScreenZones(const FVector2D & CurrentScreen, const FVector2D & AuthoredScreenPos, const FShotScreenZones & Zones, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:83

---

#### ResolveEffectiveScreenTarget { #resolveeffectivescreentarget }

```cpp
FVector2D ResolveEffectiveScreenTarget(const FComposableCameraAnchorSpec & Anchor, TConstArrayView< FComposableCameraShotTarget > Targets, const FVector2D & AuthoredScreenPos, const FShotScreenZones & Zones, const FShotPriorPose & PriorPose, float TanHalfHOR, float AspectRatio, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:89

---

#### SolveAnchorAtScreenPos { #solveanchoratscreenpos }

```cpp
bool SolveAnchorAtScreenPos(const FVector & PlacementAnchorPos, FVector2D ScreenPos, float Distance, float TanHalfHOR, float AspectRatio, const FRotator & AssumedRot, FVector & OutCamPos)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:99

---

#### SolveLookAtAnchorRotation { #solvelookatanchorrotation }

```cpp
FRotator SolveLookAtAnchorRotation(const FVector & CamPos, const FVector & AimAnchorPos, const FVector2D & AimScreenPosition, float RollRad, float TanHalfHOR, float AspectRatio)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:108

---

#### SolveAnchorAtScreenLookAtJointSeed { #solveanchoratscreenlookatjointseed }

```cpp
bool SolveAnchorAtScreenLookAtJointSeed(const FVector & PlacementAnchorPos, const FVector & AimAnchorPos, FVector2D PlacementScreenPos, const FVector2D & AimScreenPos, float Distance, float EffectiveRollDeg, float TanHalfHOR, float AspectRatio, const FRotator & InitialAssumedRot, FVector & OutCamPos, FRotator & OutCamRot)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:116

---

#### SolvePlacement { #solveplacement }

```cpp
bool SolvePlacement(const FComposableCameraShot & Shot, float EffectiveDistance, float TanHalfHOR, float AspectRatio, FVector & OutCamPos)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:129

---

#### SolveAim { #solveaim }

```cpp
bool SolveAim(const FComposableCameraShot & Shot, const FVector & CamPos, const FVector2D & EffectiveAimScreenPos, float EffectiveRollDeg, float TanHalfHOR, float AspectRatio, FRotator & OutRot)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:136

---

#### SolvePerceptualUnionBoxFOV { #solveperceptualunionboxfov }

```cpp
float SolvePerceptualUnionBoxFOV(const FVector & CameraPos, const FRotator & CameraRot, TConstArrayView< FComposableCameraShotTarget > Targets, float DesiredViewportFillRatio, float CurrentFOVDeg, float AspectRatio, const FFloatInterval & FOVClamp)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:145

---

#### SolveLens { #solvelens }

```cpp
float SolveLens(const FComposableCameraShot & Shot, const FVector & CamPos, const FRotator & CamRot, const FShotSolveContext & Context)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:154

---

#### SolveFocus { #solvefocus }

```cpp
float SolveFocus(const FComposableCameraShot & Shot, const FVector & CamPos, const FRotator & CamRot)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:160

---

#### SolveShot { #solveshot }

```cpp
FShotSolveResult SolveShot(const FComposableCameraShot & Shot, const FShotSolveContext & Context, const FShotPriorPose * PriorPose = nullptr, float DeltaTime = 0.f)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:165

### Variables

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`ShotSolverScreenClampLimit`](#shotsolverscreenclamplimit) `constexpr` |  |

---

#### ShotSolverScreenClampLimit { #shotsolverscreenclamplimit }

`constexpr`

```cpp
float ShotSolverScreenClampLimit = 0.49f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:43
