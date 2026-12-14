

# Enumerations

---

### EShotAnchorMode { #eshotanchormode }

```cpp
enum EShotAnchorMode
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:17

Selects how a Shot anchor. A single world-space point. Is resolved from the Shot's targets. Used by both the placement anchor (where the camera is placed relative to) and the aim anchor (where the camera is looking at). See [`FComposableCameraAnchorSpec`](../structs/FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec) below for the data-side.

| Value | Description |
|-------|-------------|
| `SingleTarget` | Anchor = Targets[TargetIndex].Target's resolved world pivot. |
| `WeightedWorldCentroid` | Anchor = weighted centroid of multiple targets' world pivots. WeightedTargets carries (TargetIndex, Weight) pairs; only entries with valid TargetIndex AND Weight > 0 contribute. |
| `FixedWorldPosition` | Anchor = an explicit world-space point (WorldPosition), independent of any target. |

---

### EShotPlacementMode { #eshotplacementmode }

```cpp
enum EShotPlacementMode
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:64

Selects how the camera's POSITION is determined.

* **AnchorOrbit**: pure spherical placement around the placement anchor. Camera = PlacementAnchor + Distance * BasisQuat * UnitDir(Yaw, Pitch). `ScreenPosition` is **unused**. Anchor projects to screen center under tentative look-at-anchor rotation. Recommended default; designers wanting an off-center anchor on screen should use `Aim.ScreenPosition` (rotation-realized) instead.
* **AnchorAtScreen**: AnchorOrbit's spherical placement THEN a lateral camera shift along basis-derived right / up axes to make the anchor project to `Placement.ScreenPosition` under tentative rotation. Useful for OTS-style framings where designer wants explicit control over the placement anchor's screen X / Y while Aim looks at a different anchor. **Caveat**: once the lateral shift is applied, the camera is no longer literally "at
    Yaw/Pitch around anchor". The effective spherical position drifts. The two parametrizations (Yaw/Pitch + ScreenPosition) over-specify the camera position; the result is the geometric composition of both, NOT a strict spherical interpretation of Yaw/Pitch.
* **FixedWorldPosition**: camera placed at an explicit world-space point. No orbit, no anchor required for position. Useful for "locked" cinematic shots (cranes, jib heads, surveillance cams).

Drives the Placement layer of the Composition Solver.

| Value | Description |
|-------|-------------|
| `AnchorOrbit` |  |
| `AnchorAtScreen` |  |
| `FixedWorldPosition` |  |

---

### EShotAimMode { #eshotaimmode }

```cpp
enum EShotAimMode
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:95

Selects how the camera's ROTATION is determined (after Position is set by the Placement layer).

* **LookAtAnchor**: camera rotates so the aim anchor lands at `Aim.ScreenPosition`. Closed-form via `SolveCameraRotationForScreenTarget`. The aim anchor may differ from the placement anchor. When it does, this is naturally an OTS / two-shot framing (camera placed near subject A, looking at subject B).
* **NoOp**: Aim layer does nothing. Output rotation = identity with `Shot.Roll` composed. `Aim.AimAnchor` and `Aim.ScreenPosition` are ignored. Useful when downstream nodes (or a FixedWorldPosition placement) should fully drive rotation; the editor hides the unused Aim screen handle. Note: in NoOp mode `SolvedFromBoundsFit` FOV and `FollowAnchor` Focus modes still consume the identity rotation. Projection / depth computations relative to that frame may not match designer intent; prefer `Manual` Lens + Focus modes when pairing with NoOp Aim.

Drives the Aim layer of the Composition Solver.

| Value | Description |
|-------|-------------|
| `LookAtAnchor` |  |
| `NoOp` |  |

---

### EShotFOVMode { #eshotfovmode }

```cpp
enum EShotFOVMode
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:105

Selects how FOV is computed. Drives the Lens layer.

| Value | Description |
|-------|-------------|
| `Manual` | Use [FShotLens::ManualFOV](../structs/FShotLens.md#manualfov) directly. |
| `SolvedFromBoundsFit` | Solve FOV from per-target bounds using the weight-scaled perceptual union box algorithm. |

---

### EShotFocusMode { #eshotfocusmode }

```cpp
enum EShotFocusMode
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:122

Selects what world point drives the focus distance. Independent of Position / Rotation / FOV.

| Value | Description |
|-------|-------------|
| `Manual` | Use [FShotFocus::ManualDistance](../structs/FShotFocus.md#manualdistance) directly. |
| `FollowPlacementAnchor` | Focus distance = camera-to-PlacementAnchor depth (along forward). |
| `FollowAimAnchor` | Focus distance = camera-to-AimAnchor depth (along forward). |
| `FollowCustomAnchor` | Focus distance = camera-to-FocusAnchor depth (along forward), where FocusAnchor is its own [`FComposableCameraAnchorSpec`](../structs/FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec) - letting the focus point follow a third world point independent of Placement / Aim. |

---

### EShotPlacementBasisFrame { #eshotplacementbasisframe }

```cpp
enum EShotPlacementBasisFrame
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:144

Reference-frame selector for AnchorOrbit's `LocalCameraDirection`. Lives at [`FShotPlacement::BasisFrame`](../structs/FShotPlacement.md#basisframe).

| Value | Description |
|-------|-------------|
| `World` | Use world axes for the LocalCameraDirection basis. Always valid. |
| `InheritFromActor` | Use the actor at [`FShotPlacement::BasisActorIndex`](../structs/FShotPlacement.md#basisactorindex) as the basis - its world quat (or its first SkelMeshComponent's quat when the target's `bUseSkeletalMeshForwardAsBasis` flag is set, see [`FComposableCameraTargetInfo::ResolveBasisQuat`](../structs/FComposableCameraTargetInfo.md#resolvebasisquat)). Falls back to World basis with a warning when the index is out of range or the actor is null. |
| `TwoTargetAxis` | Horizontal A-to-B axis with world up. Independent of either actor's facing. |

---

### EComposableCameraNoisePlaySpace { #ecomposablecameranoiseplayspace }

```cpp
enum EComposableCameraNoisePlaySpace
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:15

Coordinate space in which procedural camera noise and directional shake offsets are applied.

| Value | Description |
|-------|-------------|
| `CameraLocal` | Offsets apply along the current camera pose's local Forward / Right / Up and Pitch / Yaw / Roll axes. |
| `World` | Offsets apply along world X / Y / Z and world-space rotation axes. |
| `UserDefined` | Offsets apply in a caller- or pin-supplied world orientation frame (e.g. Epicenter -> Camera direction). |

---

### EComposableCameraNoiseWaveform { #ecomposablecameranoisewaveform }

```cpp
enum EComposableCameraNoiseWaveform
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:31

Periodic waveform shapes for [UComposableCameraWaveShakeNode](../nodes/UComposableCameraWaveShakeNode.md#ucomposablecamerawaveshakenode).

| Value | Description |
|-------|-------------|
| `Sine` |  |
| `Triangle` |  |
| `Sawtooth` |  |
| `Square` |  |

---

### EComposableCameraWaveInitialPhase { #ecomposablecamerawaveinitialphase }

```cpp
enum EComposableCameraWaveInitialPhase
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:43

Initial phase policy for individual harmonic wave axes.

| Value | Description |
|-------|-------------|
| `Zero` | Starts at 0 degrees (plus PhaseOffsetDegrees). |
| `Random` | Draws a random starting phase in [0, 360) on activation (deterministic when bDeterministicSeed is true). |
| `CustomDegrees` | Uses PhaseOffsetDegrees directly. |

---

### EComposableCameraTransitionRole { #ecomposablecameratransitionrole }

```cpp
enum EComposableCameraTransitionRole
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:12

Which binding received this event, even if its original camera has retired.

| Value | Description |
|-------|-------------|
| `Manager` | Player-wide binding on the owning camera manager. |
| `Source` | The outgoing instance when the blend started. |
| `Target` | The destination instance when the blend started. |
| `SourceAndTarget` | One instance fills both roles and receives one notification. |

---

### EComposableCameraQueuedEventKind { #ecomposablecameraqueuedeventkind }

```cpp
enum EComposableCameraQueuedEventKind
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:60

| Value | Description |
|-------|-------------|
| `Started` | The tree installed a blend with a usable source. |
| `Completed` | The blend finished. |
| `Interrupted` | The unfinished blend lost its source or its last path. |

---

### EComposableCameraBuildStatus { #ecomposablecamerabuildstatus }

```cpp
enum EComposableCameraBuildStatus
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:24

Build status for camera type asset validation.

| Value | Description |
|-------|-------------|
| `NotBuilt` |  |
| `Success` |  |
| `SuccessWithWarnings` |  |
| `Failed` |  |

---

### EComposableCameraScalarOperation { #ecomposablecamerascalaroperation }

```cpp
enum EComposableCameraScalarOperation
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMathNodes.h:11

| Value | Description |
|-------|-------------|
| `Add` |  |
| `Subtract` |  |
| `Multiply` |  |
| `Divide` |  |
| `Minimum` |  |
| `Maximum` |  |
| `Absolute` |  |

---

### EComposableCameraCompareOperation { #ecomposablecameracompareoperation }

```cpp
enum EComposableCameraCompareOperation
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMathNodes.h:178

| Value | Description |
|-------|-------------|
| `Greater` |  |
| `GreaterOrEqual` |  |
| `Less` |  |
| `LessOrEqual` |  |
| `NearlyEqual` |  |
| `NotEqual` |  |

---

### EComposableCameraBooleanOperation { #ecomposablecamerabooleanoperation }

```cpp
enum EComposableCameraBooleanOperation
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMathNodes.h:211

| Value | Description |
|-------|-------------|
| `AND` |  |
| `OR` |  |
| `XOR` |  |
| `NOT` |  |

---

### EComposableCameraVectorOperation { #ecomposablecameravectoroperation }

```cpp
enum EComposableCameraVectorOperation
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMathNodes.h:256

| Value | Description |
|-------|-------------|
| `Add` |  |
| `Subtract` |  |
| `Multiply` |  |
| `Scale` |  |
| `Lerp` |  |

---

### EComposableCameraActionExpirationType { #ecomposablecameraactionexpirationtype }

```cpp
enum EComposableCameraActionExpirationType
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:19

| Value | Description |
|-------|-------------|
| `None` |  |
| `Instant` |  |
| `Duration` |  |
| `Manual` |  |
| `Condition` |  |

---

### EComposableCameraActionExecutionType { #ecomposablecameraactionexecutiontype }

```cpp
enum EComposableCameraActionExecutionType
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:39

| Value | Description |
|-------|-------------|
| `PreCameraTick` |  |
| `PreNodeTick` |  |
| `PostNodeTick` |  |
| `PostCameraTick` |  |

---

### EShotTargetBoundsShape { #eshottargetboundsshape }

```cpp
enum EShotTargetBoundsShape
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:15

Selects how the bounding box around a shot target is determined. The bounding box drives the FOV solve when FOVMode == SolvedFromBoundsFit. See DesignDoc / TechDoc for the weight-scaled perceptual union box.

| Value | Description |
|-------|-------------|
| `None` | No bounding box. Target does not contribute to FOV solve. Most common. |
| `ManualExtent` | Author-supplied half-extent (ManualBoundsExtent). Always cheap. |
| `AutoFromComponentBounds` | Snapshot of Actor->GetComponentsBoundingBox() per BoundsCachePolicy. Walks the actor's component hierarchy each refresh. Never per-frame unless BoundsCachePolicy == Live. |

---

### EBoundsCachePolicy { #eboundscachepolicy }

```cpp
enum EBoundsCachePolicy
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTarget.h:36

Cache refresh policy for AutoFromComponentBounds bounds shape. Only meaningful when BoundsShape == AutoFromComponentBounds.

| Value | Description |
|-------|-------------|
| `StaticSnapshot` | Cache bounds at initialization. Use for non-deforming actors. This is the default. |
| `Periodic` | Re-cached every BoundsRefreshIntervalFrames frames. Right for slowly- deforming actors (vehicles with moving parts, characters whose pose changes slowly). |
| `Live` | Re-cached every frame. Most accurate, most expensive. Use sparingly, only for highly animated characters whose BB matters frame-to-frame. |

---

### EComposableCameraTraceSourceKind { #ecomposablecameratracesourcekind }

```cpp
enum EComposableCameraTraceSourceKind
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:9

| Value | Description |
|-------|-------------|
| `CCS_PCM` |  |
| `CCS_LevelSequence` |  |
| `Native_Camera` |  |
| `Unknown` |  |

---

### EComposableCameraTraceProjectionStatus { #ecomposablecameratraceprojectionstatus }

```cpp
enum EComposableCameraTraceProjectionStatus
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:17

| Value | Description |
|-------|-------------|
| `None` |  |
| `ProjectedToPCMCache` |  |
| `ProjectedToCineCamera` |  |
| `SkippedFramingFailed` |  |
| `SkippedMissingOutputComponent` |  |

---

### EComposableCameraDebugPrimitiveKind { #ecomposablecameradebugprimitivekind }

```cpp
enum EComposableCameraDebugPrimitiveKind
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:26

| Value | Description |
|-------|-------------|
| `Line` |  |
| `Point` |  |
| `Sphere` |  |
| `SolidSphere` |  |
| `Box` |  |
| `CameraFrustum` |  |
| `Plane` |  |

---

### EComposableCameraLookAtType { #ecomposablecameralookattype }

```cpp
enum EComposableCameraLookAtType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraLookAtNode.h:15

| Value | Description |
|-------|-------------|
| `ByPosition` |  |
| `ByActor` |  |

---

### EComposableCameraLookAtConstraintType { #ecomposablecameralookatconstrainttype }

```cpp
enum EComposableCameraLookAtConstraintType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraLookAtNode.h:25

| Value | Description |
|-------|-------------|
| `Hard` |  |
| `Soft` |  |

---

### EComposableCameraSpiralPivotSourceType { #ecomposablecameraspiralpivotsourcetype }

```cpp
enum EComposableCameraSpiralPivotSourceType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSpiralNode.h:24

Source of the pivot the spiral is built around.

FromActor - PivotActor->GetActorLocation() is sampled each frame. The actor's Up / Forward are also available as Spiral-Space axis sources. FromVector - PivotPosition is used directly. When this mode is active, RotationAxis = PivotActorUp and ReferenceDirection = PivotActorForward silently fall back to WorldUp / WorldX with a runtime warning because there is no actor to read from.

| Value | Description |
|-------|-------------|
| `FromActor` |  |
| `FromVector` |  |

---

### EComposableCameraSpiralRotationAxis { #ecomposablecameraspiralrotationaxis }

```cpp
enum EComposableCameraSpiralRotationAxis
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSpiralNode.h:34

Axis around which the camera orbits. Defines Spiral Space's Up direction.

| Value | Description |
|-------|-------------|
| `WorldUp` |  |
| `PivotActorUp` |  |
| `Custom` |  |

---

### EComposableCameraSpiralReferenceDirection { #ecomposablecameraspiralreferencedirection }

```cpp
enum EComposableCameraSpiralReferenceDirection
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSpiralNode.h:55

Direction that anchors theta = 0 in the plane perpendicular to the rotation axis. Defines Spiral Space's Forward direction after projection. The chosen direction is projected onto the plane perpendicular to the rotation axis and renormalized; it does not need to be pre-orthogonal to the axis.

CameraInitialForward captures the camera's forward vector on the first tick after activation and reuses it for the lifetime of the node, so the spiral starts seamlessly from the current camera orientation.

PivotActorInitialForward captures the resolved pivot actor's forward vector on the first tick where the actor is valid, then reuses it for the node lifetime.

| Value | Description |
|-------|-------------|
| `WorldX` |  |
| `PivotActorForward` |  |
| `CameraInitialForward` |  |
| `PivotActorInitialForward` |  |
| `Custom` |  |

---

### EComposableCameraSpiralPlayMode { #ecomposablecameraspiralplaymode }

```cpp
enum EComposableCameraSpiralPlayMode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSpiralNode.h:82

How the spiral evolves past Duration seconds. In every mode, theta / Radius / Height are direct curve evaluations at NormalizedTime; there is no per-frame integration and no accumulated state, so the pose at any arbitrary t is computable in O(1).

Once - NormalizedTime clamps at 1 after Duration; all three curves hold their Y at X=1. The pose freezes at the terminal frame. Loop - NormalizedTime = Fmod(Elapsed, Duration) / Duration. Theta visually wraps cleanly when AngleCurve's Y(1) - Y(0) is a multiple of 360 (trig periodicity absorbs the jump); non-multiples snap at the cycle seam, which is the author's explicit choice. PingPong - NormalizedTime oscillates 0 -> 1 -> 0 -> 1 every 2 * Duration seconds. All three curves are sampled at the mirrored time, so theta / Radius / Height naturally retrace on the return half. No sign flip is needed; the X mirror alone carries the symmetry.

| Value | Description |
|-------|-------------|
| `Once` |  |
| `Loop` |  |
| `PingPong` |  |

---

### EComposableCameraSplineNodeSplineType { #ecomposablecamerasplinenodesplinetype }

```cpp
enum EComposableCameraSplineNodeSplineType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSplineNode.h:15

| Value | Description |
|-------|-------------|
| `BuiltInSpline` |  |
| `Bezier` |  |
| `CubicHermite` |  |
| `BasicSpline` |  |
| `NURBS` |  |

---

### EComposableCameraSplineNodeMoveMethod { #ecomposablecamerasplinenodemovemethod }

```cpp
enum EComposableCameraSplineNodeMoveMethod
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSplineNode.h:34

| Value | Description |
|-------|-------------|
| `Automatic` |  |
| `ClosestPoint` |  |

---

### EComposableCameraPatchExpirationType { #ecomposablecamerapatchexpirationtype }

```cpp
enum EComposableCameraPatchExpirationType
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:21

Bitmask of expiration channels that may individually fire to retire a Patch.

Mirrors the spirit of [EComposableCameraActionExpirationType](#ecomposablecameraactionexpirationtype) but is tailored to Patch's "always has an enter/exit envelope" model. There is no Instant variant because every Patch ramps in and out via its envelope.

A Patch's effective expiration is the OR of its enabled channels: the first channel to fire flips Phase to Exiting. Bits are independent and stack additively. E.g. (Duration | Manual) means "expires after Duration seconds
OR when ExpirePatch is called, whichever comes first".

| Value | Description |
|-------|-------------|
| `None` |  |
| `Duration` | Expires after Duration seconds, counted from the moment the envelope reaches Active (alpha == 1). |
| `Manual` | Expires only when ExpirePatch(handle) is called. |
| `Condition` | Expires when the Patch asset's CanRemain() override returns false. |

---

### EComposableCameraPatchEase { #ecomposablecamerapatchease }

```cpp
enum EComposableCameraPatchEase
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:46

Easing curve applied symmetrically to the enter and exit alpha ramps.

Asset-only. There is no per-AddPatch override (an enum has no natural sentinel value, and adding a parallel bool would make the API noisier). If a runtime override is ever needed, add an explicit `Custom` member with a companion `FRuntimeFloatCurve` pin.

| Value | Description |
|-------|-------------|
| `Linear` |  |
| `EaseIn` |  |
| `EaseOut` |  |
| `EaseInOut` |  |
| `Smooth` |  |

---

### EComposableCameraPatchPhase { #ecomposablecamerapatchphase }

```cpp
enum EComposableCameraPatchPhase
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:65

Lifecycle phase of a Patch instance.

Entering : alpha ramping 0 ->1 over EnterDuration. Patch evaluator already ticks at full fidelity. Active : alpha == 1, expiration channels are evaluated each frame. Exiting : alpha ramping 1 ->0 over ExitDuration. Expired : terminal; instance is removed at the end of PatchManager::Apply.

| Value | Description |
|-------|-------------|
| `Entering` |  |
| `Active` |  |
| `Exiting` |  |
| `Expired` |  |

---

### EComposableCameraPatchSingleInstancePolicy { #ecomposablecamerapatchsingleinstancepolicy }

```cpp
enum EComposableCameraPatchSingleInstancePolicy
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchTypes.h:77

Concurrency policy when adding a Patch whose asset already has a live instance on the same PatchManager.

| Value | Description |
|-------|-------------|
| `AllowMultiple` | Multiple instances of the same Patch asset run and blend concurrently (default). |
| `RestartExisting` | Reuses the existing live instance, restarting its envelope and resetting node evaluators (zero new allocations). |
| `IgnoreIfActive` | Ignores the new request if an instance of the same Patch asset is currently Entering or Active. |
| `RefreshAndMaxScale` | Resets active duration elapsed time, promotes Scale to Max(ExistingScale, NewScale), and resumes Entering if mid-Exiting. |

---

### EComposableCameraImpulseBoxDistanceType { #ecomposablecameraimpulseboxdistancetype }

```cpp
enum EComposableCameraImpulseBoxDistanceType
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:14

| Value | Description |
|-------|-------------|
| `BoxOrigin` |  |
| `XAxis` |  |
| `YAxis` |  |
| `ZAxis` |  |
| `XYPlane` |  |
| `XZPlane` |  |
| `YZPlane` |  |

---

### EComposableCameraMeshProfileType { #ecomposablecamerameshprofiletype }

```cpp
enum EComposableCameraMeshProfileType
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:19

| Value | Description |
|-------|-------------|
| `CameraType` |  |
| `Modifier` |  |
| `Action` |  |
| `Patch` |  |

---

### EComposableCameraMeshParameterSource { #ecomposablecamerameshparametersource }

```cpp
enum EComposableCameraMeshParameterSource
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:29

Per-local-player source for inputs that would be wired on a K2 node.

| Value | Description |
|-------|-------------|
| `None` |  |
| `Pawn` |  |
| `PlayerController` |  |
| `CameraManager` |  |
| `StorageActor` |  |
| `RunningCamera` |  |

---

### EComposableCameraInstanceFieldType { #ecomposablecamerainstancefieldtype }

```cpp
enum EComposableCameraInstanceFieldType
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:15

| Value | Description |
|-------|-------------|
| `Number` |  |
| `Integer` |  |
| `Boolean` |  |
| `Object` |  |

---

### EComposableCameraPinDirection { #ecomposablecamerapindirection }

```cpp
enum EComposableCameraPinDirection
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:15

Direction of a camera node data pin.

| Value | Description |
|-------|-------------|
| `Input` |  |
| `Output` |  |

---

### EComposableCameraPinType { #ecomposablecamerapintype }

```cpp
enum EComposableCameraPinType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:25

Supported data types for camera node pins.

| Value | Description |
|-------|-------------|
| `Bool` |  |
| `Int32` |  |
| `Float` |  |
| `Double` |  |
| `Vector2D` |  |
| `Vector3D` |  |
| `Vector4` |  |
| `Rotator` |  |
| `Transform` |  |
| `Actor` |  |
| `Object` |  |
| `Struct` | Custom USTRUCT type. Currently rejected by runtime storage until typed ownership exists. |
| `Name` | FName value. Stored as FName in the data block (POD: NAME_INDEX + NAME_NUMBER). |
| `Enum` | UENUM value. Stored as a normalized int64 in the data block; the owning UEnum* is carried on the declaration and used to narrow-cast into the actual property's underlying width (uint8 / int32 / int64) at write time. When this is selected, EnumType must be set. |
| `Delegate` | Single-cast dynamic delegate (FScriptDelegate). NOT stored in the data block. Delegates carry heap-owned state and cannot be memcpy'd. Instead they are stored in a parallel map on [FComposableCameraParameterBlock](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) and applied at activation time via reflection (FDelegateProperty). Per-frame auto-resolve skips this type. When this is selected, SignatureFunction must be set to the UFunction defining the delegate's parameter/return signature. |

---

### EComposableCameraExecEntryType { #ecomposablecameraexecentrytype }

```cpp
enum EComposableCameraExecEntryType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:355

Tag for entries in the serialized execution chain.

The execution chain is a linear sequence of operations the camera runs each frame: camera nodes do the actual pose computation, and internal-variable Set operations write scratch values between camera nodes. See [FComposableCameraExecEntry](../structs/FComposableCameraExecEntry.md#fcomposablecameraexecentry).

| Value | Description |
|-------|-------------|
| `CameraNode` | Execute a camera node by its index in NodeTemplates. |
| `SetVariable` | Execute an internal-variable Set operation: copy the source camera node's output pin into the internal variable identified by VariableGuid. |

---

### EComposableCameraNodeEvaluatorFlags { #ecomposablecameranodeevaluatorflags }

```cpp
enum EComposableCameraNodeEvaluatorFlags
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:31

Capability & lifecycle flags declared on [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) subclasses.

| Value | Description |
|-------|-------------|
| `None` |  |
| `WantsPreTick` |  |
| `WantsPostTick` |  |
| `NeedsAddReferencedObjects` |  |
| `IsLegacyUObjectWrapper` |  |

---

### EComposableCameraCompiledStepKind { #ecomposablecameracompiledstepkind }

```cpp
enum EComposableCameraCompiledStepKind
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:145

| Value | Description |
|-------|-------------|
| `CameraNode` |  |
| `CopyPodSlot` |  |
| `CopyActorSlot` |  |
| `CopyObjectSlot` |  |
| `CopyStructSlot` |  |
| `MathScalar` |  |
| `MathClamp` |  |
| `MathRemap` |  |
| `MathLerp` |  |
| `MathSelect` |  |
| `MathFloatToDouble` |  |
| `MathDoubleToFloat` |  |
| `MathCompare` |  |
| `MathBooleanLogic` |  |
| `MathVector` |  |
| `MathMakeVector` |  |
| `MathBreakVector` |  |

---

### EComposableCameraTreeNodeKind { #ecomposablecameratreenodekind }

```cpp
enum EComposableCameraTreeNodeKind
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:31

Runtime debug snapshot structures consumed by [FComposableCameraDebugPanel](../structs/FComposableCameraDebugPanel.md#fcomposablecameradebugpanel).

These are distinct from the editor-side FComposableCameraDebugSnapshot (Core/ComposableCameraDebugSnapshot.h, WITH_EDITOR only). The editor one captures a SINGLE camera's per-node state for the Type Asset Editor's graph overlay. These structs capture the entire Tier-1 context stack + each context's Tier-2 evaluation tree, for the in-viewport debug panel (runtime, always available).

Design:

* Tree nodes are flattened DFS pre-order with a Depth field, so the renderer does not need recursion and can pick connector glyphs (vertical stem + elbow) from a single pass.
* All pointer data is resolved eagerly into display strings at snapshot time. Consumers never deref anything runtime-owned. This makes the snapshot safe to cache and freeze.
* Progress / lifetime fields are captured as floats, not pre-formatted strings, so the renderer can draw real progress bars instead of parsing text. Kind of an evaluation-tree node. Parallels the TVariant in [FComposableCameraEvaluationTreeNode](../structs/FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode).

| Value | Description |
|-------|-------------|
| `Leaf` |  |
| `ReferenceLeaf` |  |
| `InnerTransition` |  |

---

### EComposableCameraPatchSource { #ecomposablecamerapatchsource }

```cpp
enum EComposableCameraPatchSource
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:123

Where a patch entry was sourced from. Drives the row's prefix label so the designer can tell which path is producing each visible patch.

| Value | Description |
|-------|-------------|
| `BlueprintLibrary` | Patch owned by the active director. The panel labels this scope `CTX`. |
| `Sequencer` | Driven by a Sequencer [`UMovieSceneComposableCameraPatchTrack`](../uobjects-other/UMovieSceneComposableCameraPatchTrack.md#umoviescenecomposablecamerapatchtrack) section bound to an [`AComposableCameraLevelSequenceActor`](../actors/AComposableCameraLevelSequenceActor.md#acomposablecameralevelsequenceactor) via `TargetActorBinding`. Lives on the LS Component's overlay map; uses stateless envelope. |
| `Global` | Owned by the player's global PatchManager, including world shakes. |

---

### EComposableCameraAutoRotateDirectionMode { #ecomposablecameraautorotatedirectionmode }

```cpp
enum EComposableCameraAutoRotateDirectionMode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraAutoRotateNode.h:14

| Value | Description |
|-------|-------------|
| `Direction` |  |
| `ActorForward` |  |

---

### EComposableCameraNodeLevelSequenceCompatibility { #ecomposablecameranodelevelsequencecompatibility }

```cpp
enum EComposableCameraNodeLevelSequenceCompatibility
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:88

How a node class behaves when evaluated in a Level-Sequence context, where the camera is driven by a [UComposableCameraLevelSequenceComponent](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent) and no UComposableCameraPlayerCameraManager is present.

Queried by the LS Details-panel customization (to warn the designer) and by the LS component's tick path (to decide whether to evaluate the node at all).

Default is Compatible; override in node classes that cannot run without a PCM, or on compute-chain nodes that are never evaluated in LS by design.

| Value | Description |
|-------|-------------|
| `Compatible` | Node evaluates correctly without a PCM. Safe in Level Sequence. |
| `RequiresPCM` | Node requires a live PCM (viewport, player controller, HUD, spawn new cameras mid-init, etc.). In LS the node is a no-op and the Details panel warns. |
| `ComputeOnly` | Node lives on the BeginPlay compute chain and is never per-frame-evaluated in LS (LS skips the compute chain). Warning is informational. |

---

### EComposableCameraNodePatchCompatibility { #ecomposablecameranodepatchcompatibility }

```cpp
enum EComposableCameraNodePatchCompatibility
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:117

Declares how a node behaves when placed in a Camera Patch graph (per PatchSystemProposal Section 11). A Patch evaluator receives an upstream pose each frame and expects its nodes to read-modify-write that pose. Nodes that synthesize pose from scratch or delegate to external sources produce surprising results in a Patch context.

Queried by the Patch asset's editor-time validation (to warn the designer via Build messages) and by future runtime tooling (no current runtime gate, so Incompatible nodes do run. They just produce wrong output). The classification is authoring-side guidance, not a runtime safety net.

Default is Compatible; override in nodes that have surprising semantics.

| Value | Description |
|-------|-------------|
| `Compatible` | Reads upstream pose, mutates it. Safe in a Patch graph. |
| `Incompatible` | Initializes pose from scratch or delegates to external sources. Ignores InPose. Meaningless in a Patch context; editor emits an error build message. |
| `CompatibleWithCaveat` | Works but with surprising semantics (e.g. overrides a single pose field in a way that may discard useful upstream data). Editor emits a warning build message so the author can confirm intent. |

---

### ECameraPivotOffset { #ecamerapivotoffset }

```cpp
enum ECameraPivotOffset
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraPivotOffsetNode.h:11

| Value | Description |
|-------|-------------|
| `WorldSpace` |  |
| `ActorLocalSpace` |  |
| `CameraSpace` |  |

---

### EComposableCameraSetRotationSource { #ecomposablecamerasetrotationsource }

```cpp
enum EComposableCameraSetRotationSource
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraSetRotationNode.h:12

| Value | Description |
|-------|-------------|
| `FromActor` |  |
| `FromVector` |  |
| `FromRotator` |  |
| `FromTwoActors` |  |

---

### EComposableCameraMeshShapeType { #ecomposablecamerameshshapetype }

```cpp
enum EComposableCameraMeshShapeType
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:118

| Value | Description |
|-------|-------------|
| `Rectangle` |  |
| `Circle` |  |
| `Polygon` |  |

---

### EComposableCameraMixingCameraWeightNormalizationMethod { #ecomposablecameramixingcameraweightnormalizationmethod }

```cpp
enum EComposableCameraMixingCameraWeightNormalizationMethod
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMixingCameraNode.h:17

Weight normalization method.

| Value | Description |
|-------|-------------|
| `L1` |  |
| `L2` |  |
| `SoftMax` |  |

---

### EComposableCameraMixingCameraMode { #ecomposablecameramixingcameramode }

```cpp
enum EComposableCameraMixingCameraMode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMixingCameraNode.h:31

Mixing camera node mode.

| Value | Description |
|-------|-------------|
| `PositionOnly` |  |
| `RotationOnly` |  |
| `Both` |  |

---

### EComposableCameraMixingCameraRotationMethod { #ecomposablecameramixingcamerarotationmethod }

```cpp
enum EComposableCameraMixingCameraRotationMethod
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMixingCameraNode.h:40

Different methods to average rotations. Ref: [https://sulley.cc/2024/01/11/20/06/](https://sulley.cc/2024/01/11/20/06/).

| Value | Description |
|-------|-------------|
| `MatrixInterp` |  |
| `CircularInterp` |  |
| `QuaternionInterpolation` |  |
| `AngleInterpolation` |  |

---

### EComposableCameraSplineTransitionType { #ecomposablecamerasplinetransitiontype }

```cpp
enum EComposableCameraSplineTransitionType
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:10

| Value | Description |
|-------|-------------|
| `Hermite` |  |
| `Bezier` |  |
| `CatmullRom` |  |
| `Arc` |  |

---

### EComposableCameraSplineTransitionEvaluationCurveType { #ecomposablecamerasplinetransitionevaluationcurvetype }

```cpp
enum EComposableCameraSplineTransitionEvaluationCurveType
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraSplineTransition.h:26

| Value | Description |
|-------|-------------|
| `Smooth` |  |
| `Smoother` |  |
| `Linear` |  |
| `Cubic` |  |

---

### EComposableCameraActorInputSource { #ecomposablecameraactorinputsource }

```cpp
enum EComposableCameraActorInputSource
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraActorInputSource.h:17

Common actor-source selector for nodes that usually operate on the local controller's pawn but still need an explicit actor override.

| Value | Description |
|-------|-------------|
| `ExplicitActor` |  |
| `ControllerControlledPawn` |  |

---

### EComposableCameraModifierApplyMode { #ecomposablecameramodifierapplymode }

```cpp
enum EComposableCameraModifierApplyMode
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraModifierDataAsset.h:16

How runtime changes to this Modifier asset affect the current camera.

| Value | Description |
|-------|-------------|
| `ReactivateCamera` | Existing behavior. Reconstruct the current camera and pose-blend to it. |
| `ModifyExistingInstance` | Keep the camera instance and transition only the checked node values. |

---

### EComposableCameraInterpolatorKind { #ecomposablecamerainterpolatorkind }

```cpp
enum EComposableCameraInterpolatorKind
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:15

Runtime algorithm family for zero-heap, non-virtual inline interpolator states embedded directly inside [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) Arena memory.

| Value | Description |
|-------|-------------|
| `None` |  |
| `IIR` |  |
| `SimpleSpring` |  |
| `SpringDamper` |  |

---

### EComposableCameraHitchcockZoomDriver { #ecomposablecamerahitchcockzoomdriver }

```cpp
enum EComposableCameraHitchcockZoomDriver
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraHitchcockZoomNode.h:32

Which authored quantity the node drives. The other is solved from the frame-zero lock constant.

FromFOVDelta - author `FOVDeltaCurve`, derive camera distance. Natural when you think about the look of the effect ("background should distort to N degrees wider"). FromDistanceDelta - author `DistanceDeltaCurve`, derive FOV. Natural when you think about the physical move ("camera dollies back 3 metres").

Both paths preserve the same `distance * tan(FOV/2) = LockConstant` invariant captured on the first tick, so the two authoring styles are physically equivalent. The choice is purely about which curve is easier to shape in the project's authoring pipeline.

| Value | Description |
|-------|-------------|
| `FromFOVDelta` |  |
| `FromDistanceDelta` |  |

---

### EComposableCameraModifierBlendFunction { #ecomposablecameramodifierblendfunction }

```cpp
enum EComposableCameraModifierBlendFunction
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:13

Scalar timing functions supported by modifier-value transitions.

| Value | Description |
|-------|-------------|
| `Linear` |  |
| `SmoothStep` |  |
| `SmootherStep` |  |
| `EaseIn` |  |
| `EaseOut` |  |
| `EaseInOut` |  |
| `CustomCurve` |  |

---

### EComposableCameraLockOnAimPointSource { #ecomposablecameralockonaimpointsource }

```cpp
enum EComposableCameraLockOnAimPointSource
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraLockOnAimPointNode.h:14

| Value | Description |
|-------|-------------|
| `WorldPosition` |  |
| `ActorPosition` |  |

---

### EComposableCameraKickExcitationMode { #ecomposablecamerakickexcitationmode }

```cpp
enum EComposableCameraKickExcitationMode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraDirectionalKickNode.h:14

Initial excitation profile for [UComposableCameraDirectionalKickNode](../nodes/UComposableCameraDirectionalKickNode.md#ucomposablecameradirectionalkicknode).

| Value | Description |
|-------|-------------|
| `ImpulseWhip` | Starts at zero displacement on Frame 0 and injects a peak-calibrated initial velocity so the camera whips smoothly out to the authored Kick amplitude before springing back (ideal for impacts, explosions, and landings). |
| `InstantDisplacement` | Starts immediately at the authored Kick displacement and springs back toward zero (ideal for crisp firearm recoil snaps when paired with a very short Patch EnterDuration). |

---

### EComposableCameraRotationConstrainType { #ecomposablecamerarotationconstraintype }

```cpp
enum EComposableCameraRotationConstrainType
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:11

| Value | Description |
|-------|-------------|
| `WorldSpace` |  |
| `ActorSpace` |  |
| `VectorSpace` |  |

---

### EComposableCameraModifierPropertyPhase { #ecomposablecameramodifierpropertyphase }

```cpp
enum EComposableCameraModifierPropertyPhase
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:19

| Value | Description |
|-------|-------------|
| `Entering` |  |
| `Replacing` |  |
| `Active` |  |
| `Exiting` |  |

---

### EComposableCameraModifierValueKind { #ecomposablecameramodifiervaluekind }

```cpp
enum EComposableCameraModifierValueKind
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:29

Pre-classified property storage & blend category cached once when a binding is created.

| Value | Description |
|-------|-------------|
| `Float` |  |
| `Double` |  |
| `Vector2D` |  |
| `Vector3D` |  |
| `Vector4` |  |
| `Rotator` |  |
| `Transform` |  |
| `LinearColor` |  |
| `Bool` |  |
| `Object` |  |
| `InstancedObject` |  |
| `PodBytes` |  |
| `NonPodStruct` |  |
| `GenericProperty` |  |

---

### EComposableCameraScreenSpaceMethod { #ecomposablecamerascreenspacemethod }

```cpp
enum EComposableCameraScreenSpaceMethod
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:14

| Value | Description |
|-------|-------------|
| `Translate` |  |
| `Rotate` |  |

---

### EComposableCameraScreenSpacePivotSource { #ecomposablecamerascreenspacepivotsource }

```cpp
enum EComposableCameraScreenSpacePivotSource
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:24

| Value | Description |
|-------|-------------|
| `WorldPosition` |  |
| `ActorPosition` |  |

---

### EComposableCameraVolumeSource { #ecomposablecameravolumesource }

```cpp
enum EComposableCameraVolumeSource
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:24

How the constraint volume is sourced.

FromActor: Pull the shape from the first `UShapeComponent` on VolumeActor. UBoxComponent and USphereComponent are supported; the component's world transform + scaled extents drive the volume. Capsule and other shape subclasses are rejected with a warning. Inline: The node carries its own world-space volume definition via VolumeCenter / VolumeRotation / BoxExtents / SphereRadius.

| Value | Description |
|-------|-------------|
| `FromActor` |  |
| `Inline` |  |

---

### EComposableCameraVolumeShape { #ecomposablecameravolumeshape }

```cpp
enum EComposableCameraVolumeShape
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:35

Shape of the constraint volume in Inline mode. FromActor mode resolves the shape from the component's concrete class.

| Value | Description |
|-------|-------------|
| `Box` |  |
| `Sphere` |  |

---

### EComposableCameraPathGuidedTransitionType { #ecomposablecamerapathguidedtransitiontype }

```cpp
enum EComposableCameraPathGuidedTransitionType
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraPathGuidedTransition.h:16

| Value | Description |
|-------|-------------|
| `Inertialized` |  |
| `Auto` |  |

---

### EComposableCameraAutoDirectorContextPolicy { #ecomposablecameraautodirectorcontextpolicy }

```cpp
enum EComposableCameraAutoDirectorContextPolicy
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:24

Determines how [UComposableCameraAutoDirectorComponent](../uobjects-other/UComposableCameraAutoDirectorComponent.md#ucomposablecameraautodirectorcomponent) interacts with Tier-1 ContextStack.

| Value | Description |
|-------|-------------|
| `BaseContext` | Evaluates and activates rules inside the target gameplay context (defaults to the foundational base context). Mode switches blend smoothly in Tier-2 without pushing temporary contexts. If a modal context (e.g. Cutscene) sits above on ContextStack, updates the underlying context director in the background without pulling it to top or hijacking the modal camera. |
| `ManagedTemporaryContext` | Pushes a component-owned temporary context when any rule matches, inserting below any active external modal context (Cutscene) via FindLowestExternalContextAbove, and smoothly pops when no rule matches. |

---

### EComposableCameraAutoDirectorCameraSource { #ecomposablecameraautodirectorcamerasource }

```cpp
enum EComposableCameraAutoDirectorCameraSource
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:46

Selects how a rule specifies its target camera configuration.

| Value | Description |
|-------|-------------|
| `CameraTypeAsset` | Direct reference to a Camera Type Asset plus inline typed Exposed Parameter overrides. |
| `DataTableRow` | Row handle into a DataTable of [FComposableCameraParameterTableRow](../structs/FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow) presets. |

---

### EComposableCameraRelativeFixedPoseMethod { #ecomposablecamerarelativefixedposemethod }

```cpp
enum EComposableCameraRelativeFixedPoseMethod
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRelativeFixedPoseNode.h:13

| Value | Description |
|-------|-------------|
| `RelativeToTransform` |  |
| `RelativeToActor` |  |

---

### EComposableCameraTransitionResolutionSource { #ecomposablecameratransitionresolutionsource }

```cpp
enum EComposableCameraTransitionResolutionSource
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTransitionTableDataAsset.h:80

How a (Source, Target) camera pair resolved across the TransitionTable + asset fallback chain.

| Value | Description |
|-------|-------------|
| `ExplicitTableEntry` | Matched an explicit rule in [UComposableCameraTransitionTableDataAsset::Entries](../data-assets/UComposableCameraTransitionTableDataAsset.md#entries-1). |
| `SourceExitFallback` | No table rule matched; fell back to Source->ExitTransition. |
| `TargetEnterFallback` | No table rule or Source->ExitTransition; fell back to Target->EnterTransition. |
| `HardCut` | No transition matched anywhere; executes an immediate 0s hard cut. |
