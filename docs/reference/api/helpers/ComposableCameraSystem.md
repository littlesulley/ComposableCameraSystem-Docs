
# ComposableCameraSystem { #composablecamerasystem }

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`ComputeLockOnAimPoint`](#computelockonaimpoint)  |  |
| `float` | [`SmoothStep`](#smoothstep) `inline` |  |
| `float` | [`SmootherStep`](#smootherstep) `inline` |  |
| `double` | [`SimpleExpDamp`](#simpleexpdamp) `inline` |  |
| `double` | [`NormalizeYaw`](#normalizeyaw) `inline` |  |
| `FVector4` | [`NormalizeVector4`](#normalizevector4) `inline` |  |
| `FVector` | [`SlerpNormalized`](#slerpnormalized) `inline` | Apply Slerp to two normalized vectors. |
| `FVector` | [`Slerp`](#slerp) `inline` | Apply Slerp to two vectors, no normalization is needed. |
| `std::pair< float, float >` | [`SolveCameraRotationForScreenTarget`](#solvecamerarotationforscreentarget) `inline` | Closed-form solver for (Pitch X, Yaw Y) rotation (Roll = 0) such that the world-space ray `Direction` (from camera origin) projects onto the normalized screen coords `(ScreenX, ScreenY)` in [-0.5, 0.5]. Returns { Pitch, Yaw } in degrees, UE convention (positive pitch = up, positive yaw = right). Replaces the iterative Newton solver formerly duplicated inside ScreenSpacePivotNode and ScreenSpaceConstraintsNode. |
| `bool` | [`ProjectWorldPointToScreen`](#projectworldpointtoscreen) `inline` | Forward projection: a world point ->normalized screen coords [-0.5, 0.5], matching the convention used by SafeZoneCenter on ScreenSpacePivotNode and Placement.ScreenPosition / Aim.ScreenPosition on the Shot data structs. |
| `FVector4` | [`FindEigenVectorByPowerIteration`](#findeigenvectorbypoweriteration) `inline` | Power iteration to find eigenvector. Ref [https://en.wikipedia.org/wiki/Power_iteration](https://en.wikipedia.org/wiki/Power_iteration) Rayleigh quotient iteration converges faster, but involving computing matrix inverse. Ref [https://en.wikipedia.org/wiki/Rayleigh_quotient_iteration](https://en.wikipedia.org/wiki/Rayleigh_quotient_iteration) |
| `std::pair< FRotator, FVector4 >` | [`MatrixInterpRotation`](#matrixinterprotation) `inline` |  |
| `FRotator` | [`CircularInterpRotation`](#circularinterprotation) `inline` |  |
| `FRotator` | [`QuaternionInterpRotation`](#quaternioninterprotation) `inline` |  |
| `FRotator` | [`AngleInterpRotation`](#angleinterprotation) `inline` |  |
| `float` | [`GetClosestAngleDegree`](#getclosestangledegree) `inline` `requires (std::is_floating_point_v<Args> && ...)` |  |
| `AActor *` | [`ResolveActorInput`](#resolveactorinput)  |  |

---

#### ComputeLockOnAimPoint { #computelockonaimpoint }

```cpp
FVector ComputeLockOnAimPoint(const FVector & FollowPosition, const FVector & AimPosition, const FVector & CameraPosition, const FVector & CameraForward, float Radius, const FVector & Weights, const FVector2D & PitchRange, FComposableCameraLockOnAimPointState & State, float DeltaTime = 0.f, float BlendOutTime = 0.f)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraLockOnAimPoint.h:19

---

#### SmoothStep { #smoothstep }

`inline`

```cpp
inline float SmoothStep(float T)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:15

---

#### SmootherStep { #smootherstep }

`inline`

```cpp
inline float SmootherStep(float T)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:20

---

#### SimpleExpDamp { #simpleexpdamp }

`inline`

```cpp
inline double SimpleExpDamp(float DeltaTime, float DampTime, float Input)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:25

---

#### NormalizeYaw { #normalizeyaw }

`inline`

```cpp
inline double NormalizeYaw(double InYaw)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:41

---

#### NormalizeVector4 { #normalizevector4 }

`inline`

```cpp
inline FVector4 NormalizeVector4(const FVector4 & V, float Tolerance = UE_KINDA_SMALL_NUMBER)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:46

---

#### SlerpNormalized { #slerpnormalized }

`inline`

```cpp
inline FVector SlerpNormalized(const FVector & Start, const FVector & End, float Alpha)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:60

Apply Slerp to two normalized vectors.

---

#### Slerp { #slerp }

`inline`

```cpp
inline FVector Slerp(const FVector & Start, const FVector & End, float Alpha)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:84

Apply Slerp to two vectors, no normalization is needed.

---

#### SolveCameraRotationForScreenTarget { #solvecamerarotationforscreentarget }

`inline`

```cpp
inline std::pair< float, float > SolveCameraRotationForScreenTarget(float TanHalfHOR, float AspectRatio, const FVector & Direction, float ScreenX, float ScreenY)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:182

Closed-form solver for (Pitch X, Yaw Y) rotation (Roll = 0) such that the world-space ray `Direction` (from camera origin) projects onto the normalized screen coords `(ScreenX, ScreenY)` in [-0.5, 0.5]. Returns { Pitch, Yaw } in degrees, UE convention (positive pitch = up, positive yaw = right). Replaces the iterative Newton solver formerly duplicated inside ScreenSpacePivotNode and ScreenSpaceConstraintsNode.

&ndash; Derivation ----------------------------------------------------&mdash;

Camera basis under (Pitch X, Yaw Y, Roll 0), expressed in world frame: 
```
F = ( cos X cos Y,  cos X sin Y,  sin X)        // forward (cam +X)
R = (-sin Y,        cos Y,        0    )        // right   (cam +Y)
U = (-sin X cos Y,. Sin X sin Y,  cos X)        // up      (cam +Z)
```

Direction in camera space is Px = F*D, Py = R*D, Pz = U*D, with D = (A, B, C) = Direction.

Screen mapping is Py / (2*m*Px) and Pz / (2*n*Px) where m = TanHalfHOR and n = TanHalfHOR / AspectRatio. Letting u = 2*ScreenX*m, v = 2*ScreenY*n, the constraint is 
```
Py = u*Px,    Pz = v*Px                                   (?
```

(? means(Px, Py, Pz) in(1, u, v). Geometrically: the pivot must lie on the ray from camera origin through the screen-plane point (1, u, v). The unit direction in camera space is therefore 
```
d_cam = (1, u, v) / s,    s = in1 + u + v)
```

The same physical ray in world frame is d_world = D / L, with L = - With R the camera-to-world rotation matrix (whose columns are F, R, U), 
```
R * (1, u, v)- = K * (A, B, C)-        where K <=s / L
```

Component-wise: 
```
cos X cos Y - u sin Y - v sin X cos Y = K*A           (I)
cos X sin Y + u cos Y - v sin X sin Y = K*B           (II)
sin X            + v cos X            = K*C           (III)
```

(III) contains only X. That is why the system decouples.

Solve X. By the harmonic identity sin X + v cos X = in1+v) * sin(X + arctan v), (III) becomes X = arcsin(K*C / in1+v)) - arctan v &mdash; (X) The other branch X = - arcsin(...) - arctan v corresponds to a back-facing camera and is discarded.

Solve Y. With X known, let = cos X - v sin X. (I)+(II) become a 2x2 linear system in (cos Y, sin Y): 
```
[ . U] [cos Y]     [A]
[u   ] [sin Y] = K [B]
```

Determinant + u > 0 generically, Cramer gives a Y where K cancels: 
```
Y = atan2(*B - u*A,  *A + u*B)                   --- (Y)
```

Y is independent of &ndash;depends only on the direction of D.

Consistency. (X)+(III) automatically imply + u = K(A + B), i.e. (cos Y, sin Y) lies on the unit circle. No extra check required in the regular regime.

&ndash; Edge cases ----------------------------------------------------&mdash;

|T| > 1, T <=K*C / in1+v) The pivot cannot be placed at (ScreenX, ScreenY) without exceeding the FOV cone. Clamped to 1 so the pivot lands at the closest reachable on-FOV pitch. EnsureWithinBoundsRotation callers usually pre-clamp to a safe zone, so this hits only when the pivot direction itself is outside the FOV.

A + B ->0 Direction parallel to world Z (gimbal lock). Yaw is genuinely indeterminate at this configuration. A property of the Pitch+Yaw parameterization, not of the algorithm. Returns Yaw = 0 as the stable choice.

L < Zero-length Direction (pivot at camera position). Returns (0, 0); upstream code should guard before calling here.

---

#### ProjectWorldPointToScreen { #projectworldpointtoscreen }

`inline`

```cpp
inline bool ProjectWorldPointToScreen(const FVector & WorldPoint, const FVector & CameraPos, const FRotator & CameraRot, float TanHalfHOR, float AspectRatio, FVector2D & OutScreenCoord)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:271

Forward projection: a world point ->normalized screen coords [-0.5, 0.5], matching the convention used by SafeZoneCenter on ScreenSpacePivotNode and Placement.ScreenPosition / Aim.ScreenPosition on the Shot data structs.

Companion to SolveCameraRotationForScreenTarget (which goes the other direction). Both use the same projection model and the same screen-coord convention so callers can round-trip cleanly.

1. Transform WorldPoint into camera space: P_cam = R?* (WorldPoint - CameraPos) where R is the camera-to-world rotation. Px = depth (forward), Py = right, Pz = up.
1. If Px <= 0, the point is behind the camera or on the near plane - no valid screen projection. Returns false; OutScreenCoord left unchanged.
1. Apply the perspective division using the screen-coord convention (Py / (2m*Px), Pz / (2n*Px)) where m = tan(FOV_h/2), n = m / AspectRatio.

**Returns**

True iff the point is in front of the camera (Px > 0).

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldPoint` | `const FVector &` | Point to project. |
| `CameraPos` | `const FVector &` | Camera world position. |
| `CameraRot` | `const FRotator &` | Camera world rotation (Pitch, Yaw, Roll allowed). |
| `TanHalfHOR` | `float` | tan(FOV_horizontal / 2). Same input convention as SolveCameraRotationForScreenTarget. |
| `AspectRatio` | `float` | Viewport aspect ratio (width / height). |
| `OutScreenCoord` | `FVector2D &` | Normalized screen coords in [-0.5, 0.5] when the point is on screen. But values OUTSIDE that range are returned for off-screen points (no clamping). The Composition Solver's micro-refinement pass uses the unclamped values as a gradient signal. |

---

#### FindEigenVectorByPowerIteration { #findeigenvectorbypoweriteration }

`inline`

```cpp
inline FVector4 FindEigenVectorByPowerIteration(const FMatrix & M, const FVector4 & V, const int Steps, const float Epsilon = UE_SMALL_NUMBER)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:294

Power iteration to find eigenvector. Ref [https://en.wikipedia.org/wiki/Power_iteration](https://en.wikipedia.org/wiki/Power_iteration) Rayleigh quotient iteration converges faster, but involving computing matrix inverse. Ref [https://en.wikipedia.org/wiki/Rayleigh_quotient_iteration](https://en.wikipedia.org/wiki/Rayleigh_quotient_iteration)

---

#### MatrixInterpRotation { #matrixinterprotation }

`inline`

```cpp
inline std::pair< FRotator, FVector4 > MatrixInterpRotation(const TArray< FRotator > & Rotations, const TArray< float > & Weights, FVector4 InitialEigenVector = FVector4{ 0, 0, 0, 1})
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:317

---

#### CircularInterpRotation { #circularinterprotation }

`inline`

```cpp
inline FRotator CircularInterpRotation(const TArray< FRotator > & Rotations, const TArray< float > & Weights, float Epsilon)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:350

---

#### QuaternionInterpRotation { #quaternioninterprotation }

`inline`

```cpp
inline FRotator QuaternionInterpRotation(const TArray< FRotator > & Rotations, const TArray< float > & Weights)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:375

---

#### AngleInterpRotation { #angleinterprotation }

`inline`

```cpp
inline FRotator AngleInterpRotation(const TArray< FRotator > & Rotations, const TArray< float > & Weights)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:396

---

#### GetClosestAngleDegree { #getclosestangledegree }

`inline` `requires (std::is_floating_point_v<Args> && ...)`

```cpp
template<typename... Args> inline float GetClosestAngleDegree(float InAngle, Args... Angles) requires (std::is_floating_point_v<Args> && ...)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraMath.h:440

---

#### ResolveActorInput { #resolveactorinput }

```cpp
AActor * ResolveActorInput(EComposableCameraActorInputSource Source, AActor * ExplicitActor, const AComposableCameraPlayerCameraManager * PlayerCameraManager, const UObject * WorldContextObject = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraActorInputSource.h:25
