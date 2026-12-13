
# UComposableCameraVolumeConstraintNode { #ucomposablecameravolumeconstraintnode }

```cpp
#include <ComposableCameraVolumeConstraintNode.h>
```

```cpp
class UComposableCameraVolumeConstraintNode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:87

> **Inherits:** [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase)

Constrains the camera to stay inside a single world-space volume. When the upstream camera position is outside the volume, it is projected to the nearest point on the volume's boundary. When it is inside, the node is a no-op and passes the pose through untouched.

Single volume only (MVP). Multiple-volume setups with priority / blend radius (PostProcessVolume-style) are not supported; swap cameras via transitions to change the active volume. Only the "keep inside" semantic is implemented; "keep outside" (forbidden region) is not.

The clamp is a hard projection by default. An optional ClampInterpolator adds per-axis temporal smoothing so three discontinuity modes stop reading as visible snaps:

1. **Release snap**. Upstream crosses from outside to inside in one frame. Without smoothing the output jumps from the boundary point back to the freely-moving upstream position.
1. **Corner face switch**. Upstream orbits past a corner where the nearest-point face flips (e.g. +X face->corner ->+Y face). Position is still Lipschitz continuous but the tangent direction can change abruptly, reading as a crease.
1. **Teleport / warp**. Any scripted camera jump across the boundary.

When ClampInterpolator is null, the node is fully stateless and the pose is deterministic given the upstream input. When it is set, per-axis smoothing introduces controllable lag.

Position formula each tick: 
```
let Volume = Resolve(VolumeSource)
if IsInside(OutPose.Position, Volume):
    OutPose.Position unchanged
else:
    OutPose.Position = NearestPointInsideVolume(OutPose.Position, Volume)
```

For a Box volume (OBB), "nearest point" is computed in the volume's local space by per-axis clamping against the half-extents, then transformed back to world. For a Sphere, it is `Center + (Pos - Center).SafeNormal * Radius`.

Chain placement: runs on the camera's position, so put it after `CameraOffsetNode` / `LookAtNode` / any position-writing node that produces the "desired" position, and before `CollisionPushNode` so the collision push operates on the already-clamped input.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`VolumeSource`](#volumesource) | `variable` | Declared here |
| [`VolumeActor`](#volumeactor) | `variable` | Declared here |
| [`Shape`](#shape) | `variable` | Declared here |
| [`VolumeCenter`](#volumecenter) | `variable` | Declared here |
| [`VolumeRotation`](#volumerotation) | `variable` | Declared here |
| [`BoxExtents`](#boxextents) | `variable` | Declared here |
| [`SphereRadius`](#sphereradius) | `variable` | Declared here |
| [`ClampInterpolator`](#clampinterpolator) | `variable` | Declared here |
| [`UComposableCameraVolumeConstraintNode`](#ucomposablecameravolumeconstraintnode-1) | `function` | Declared here |
| [`OnInitialize_Implementation`](#oninitialize_implementation-23) | `function` | Declared here |
| [`OnTickNode_Implementation`](#onticknode_implementation-49) | `function` | Declared here |
| [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-49) | `function` | Declared here |
| [`DrawNodeDebug`](#drawnodedebug-13) | `function` | Declared here |
| [`ClampInterpolatorX_T`](#clampinterpolatorx_t) | `variable` | Declared here |
| [`ClampInterpolatorY_T`](#clampinterpolatory_t) | `variable` | Declared here |
| [`ClampInterpolatorZ_T`](#clampinterpolatorz_t) | `variable` | Declared here |
| [`LastSmoothedPosition`](#lastsmoothedposition) | `variable` | Declared here |
| [`bHasSeededSmoothing`](#bhasseededsmoothing-1) | `variable` | Declared here |
| [`bSmoothingActive`](#bsmoothingactive) | `variable` | Declared here |
| [`bLoggedInvalidVolume`](#bloggedinvalidvolume) | `variable` | Declared here |
| [`DebugResolvedVolume`](#debugresolvedvolume) | `variable` | Declared here |
| [`DebugHasResolvedVolume`](#debughasresolvedvolume) | `variable` | Declared here |
| [`DebugIsClamping`](#debugisclamping) | `variable` | Declared here |
| [`DebugClampedPosition`](#debugclampedposition) | `variable` | Declared here |
| [`ResolveVolume`](#resolvevolume) | `function` | Declared here |
| [`NearestPointInVolume`](#nearestpointinvolume) | `function` | Declared here |
| [`FLegacyUObjectCameraNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#flegacyuobjectcameranodeevaluator) | `friend` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`PaletteCategory`](../uobjects-other/UComposableCameraCameraNodeBase.md#palettecategory) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bIsMuted`](../uobjects-other/UComposableCameraCameraNodeBase.md#bismuted) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DebugPoseBeforeTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#debugposebeforetick-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DebugPoseAfterTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#debugposeaftertick-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bDebugWasTickedThisFrame`](../uobjects-other/UComposableCameraCameraNodeBase.md#bdebugwastickedthisframe-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`PostInitProperties`](../uobjects-other/UComposableCameraCameraNodeBase.md#postinitproperties) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetWorld`](../uobjects-other/UComposableCameraCameraNodeBase.md#getworld-3) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`UsesBlueprintNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#usesblueprintnodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`HasNativeNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#hasnativenodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetNodeEvaluatorSizeInfo`](../uobjects-other/UComposableCameraCameraNodeBase.md#getnodeevaluatorsizeinfo) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`BuildNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#buildnodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`Initialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#initialize-5) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`InitializeForEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#initializeforevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`TickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#ticknode) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`WantsPreTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#wantspretick) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`WantsPostTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#wantsposttick) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnEvaluationStopped`](../uobjects-other/UComposableCameraCameraNodeBase.md#onevaluationstopped-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnTeardown`](../uobjects-other/UComposableCameraCameraNodeBase.md#onteardown-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningCameraTag`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningcameratag) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningCameraTags`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningcameratags-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningcamera-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetEvaluatedCameraPose`](../uobjects-other/UComposableCameraCameraNodeBase.md#getevaluatedcamerapose-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetEvaluatedCameraPosePosition`](../uobjects-other/UComposableCameraCameraNodeBase.md#setevaluatedcameraposeposition-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetEvaluatedInitialRotation`](../uobjects-other/UComposableCameraCameraNodeBase.md#setevaluatedinitialrotation-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetLastTickFramingFailed`](../uobjects-other/UComposableCameraCameraNodeBase.md#setlasttickframingfailed-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetEvaluationContextOwner`](../uobjects-other/UComposableCameraCameraNodeBase.md#getevaluationcontextowner-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetLensViewConfig`](../uobjects-other/UComposableCameraCameraNodeBase.md#getlensviewconfig-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetLensViewConfig`](../uobjects-other/UComposableCameraCameraNodeBase.md#setlensviewconfig-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningPlayerCameraManager`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningplayercameramanager-3) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetLevelSequenceCompatibility`](../uobjects-other/UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetLevelSequenceCompatibility_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility_implementation-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPatchCompatibility`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpatchcompatibility) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPatchCompatibility_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpatchcompatibility_implementation-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPinDeclarations`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPinDeclarations_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetRuntimeDataBlock`](../uobjects-other/UComposableCameraCameraNodeBase.md#setruntimedatablock) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetRuntimeDataBlock`](../uobjects-other/UComposableCameraCameraNodeBase.md#getruntimedatablock) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetRuntimeNodeIndex`](../uobjects-other/UComposableCameraCameraNodeBase.md#getruntimenodeindex-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningevaluator-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearcompiledpinslices) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`HasCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#hascompiledpinslices) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`BindContextForModifierScratch`](../uobjects-other/UComposableCameraCameraNodeBase.md#bindcontextformodifierscratch) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearEvaluatorContext`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearevaluatorcontext) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearContextForModifierScratch`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearcontextformodifierscratch) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RevalidateInPlaceModifierOverrides`](../uobjects-other/UComposableCameraCameraNodeBase.md#revalidateinplacemodifieroverrides) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GatherAllPinDeclarations`](../uobjects-other/UComposableCameraCameraNodeBase.md#gatherallpindeclarations) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ResolveAllInputPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#resolveallinputpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ApplyCustomModifierWithPinOwnership`](../uobjects-other/UComposableCameraCameraNodeBase.md#applycustommodifierwithpinownership) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RegisterModifierOverrideFieldOffset`](../uobjects-other/UComposableCameraCameraNodeBase.md#registermodifieroverridefieldoffset) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`HasModifierOverrideFieldOffset`](../uobjects-other/UComposableCameraCameraNodeBase.md#hasmodifieroverridefieldoffset) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearModifierOverrideFieldOffsets`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearmodifieroverridefieldoffsets) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RegisterInPlaceModifierOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#registerinplacemodifieroverride) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`UnregisterInPlaceModifierOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#unregisterinplacemodifieroverride) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`FindInputPinForModifierProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#findinputpinformodifierproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`TryCopyUnderlyingInputPinToProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#trycopyunderlyinginputpintoproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SupportsInPlaceModifierProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#supportsinplacemodifierproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`NotifyModifierPropertyChanged`](../uobjects-other/UComposableCameraCameraNodeBase.md#notifymodifierpropertychanged-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOrBuildPinBindings`](../uobjects-other/UComposableCameraCameraNodeBase.md#getorbuildpinbindings) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#setcompiledpinslices) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValue`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalue) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`TryResolveUnderlyingInputPin`](../uobjects-other/UComposableCameraCameraNodeBase.md#tryresolveunderlyinginputpin) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValue`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalue) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariable`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariable) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariable`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariable) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueBool`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluebool) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueInt32`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalueint32) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueDouble`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluedouble) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueRotator`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluerotator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueTransform`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluetransform) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueActor`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalueactor) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueName`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalueenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueBool`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluebool) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueInt32`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalueint32) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueDouble`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluedouble) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueRotator`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluerotator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueTransform`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluetransform) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueActor`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalueactor) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueName`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalueenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariablefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariablevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableName`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariablename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariableenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function-2) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariablefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariablevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableName`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariablename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariableenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function-3) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnPreTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#onpretick-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnPostTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#onposttick-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DrawNodeDebug`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug-4) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DrawNodeDebug2D`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug2d) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AddReferencedObjects`](../uobjects-other/UComposableCameraCameraNodeBase.md#addreferencedobjects-7) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ComputeStructChainLayoutHash`](../uobjects-other/UComposableCameraCameraNodeBase.md#computestructchainlayouthash) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ComputeClassChainLayoutHash`](../uobjects-other/UComposableCameraCameraNodeBase.md#computeclasschainlayouthash) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningcamera) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OwningEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningevaluator-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OwningPlayerCameraManager`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningplayercameramanager) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RuntimeDataBlock`](../uobjects-other/UComposableCameraCameraNodeBase.md#runtimedatablock) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RuntimeNodeIndex`](../uobjects-other/UComposableCameraCameraNodeBase.md#runtimenodeindex-2) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ShouldAutoResolveInputPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#shouldautoresolveinputpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnModifierPropertyChanged`](../uobjects-other/UComposableCameraCameraNodeBase.md#onmodifierpropertychanged-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`EnsureStandaloneNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#ensurestandalonenodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnInitialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnInitialize_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize_implementation-5) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnFirstTickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#onfirstticknode) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnFirstTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onfirstticknode_implementation) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnTickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode_implementation-15) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasHadFirstTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhashadfirsttick-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasInitializedLegacyUObject`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasinitializedlegacyuobject) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasBlueprintInitOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasblueprintinitoverride) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasBlueprintFirstTickOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasblueprintfirsttickoverride) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasBlueprintTickOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasblueprinttickoverride) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`StandaloneEvaluatorStorage`](../uobjects-other/UComposableCameraCameraNodeBase.md#standaloneevaluatorstorage) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`StandaloneNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#standalonenodeevaluator) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ModifierOverrideFieldOffsets`](../uobjects-other/UComposableCameraCameraNodeBase.md#modifieroverridefieldoffsets) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`InPlaceModifierPinOverrides`](../uobjects-other/UComposableCameraCameraNodeBase.md#inplacemodifierpinoverrides) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CachedActiveSubobjectPinBindings`](../uobjects-other/UComposableCameraCameraNodeBase.md#cachedactivesubobjectpinbindings) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CompiledPinLayoutOwner`](../uobjects-other/UComposableCameraCameraNodeBase.md#compiledpinlayoutowner) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CompiledPinCopyOps`](../uobjects-other/UComposableCameraCameraNodeBase.md#compiledpincopyops) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CompiledOutputPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#compiledoutputpins) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhascompiledpinslices) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CachedNativePinBindings`](../uobjects-other/UComposableCameraCameraNodeBase.md#cachednativepinbindings) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CacheBlueprintDispatchFlags`](../uobjects-other/UComposableCameraCameraNodeBase.md#cacheblueprintdispatchflags) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AutoDeclareBlueprintPropertyPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#autodeclareblueprintpropertypins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AutoDeclareSubobjectPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#autodeclaresubobjectpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DeclareSubobjectPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#declaresubobjectpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AutoApplySubobjectPinValues`](../uobjects-other/UComposableCameraCameraNodeBase.md#autoapplysubobjectpinvalues) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ApplySubobjectPinValues`](../uobjects-other/UComposableCameraCameraNodeBase.md#applysubobjectpinvalues) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ApplySubobjectPinValuesAndCache`](../uobjects-other/UComposableCameraCameraNodeBase.md#applysubobjectpinvaluesandcache) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ResolveCachedSubobjectPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#resolvecachedsubobjectpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`StepBPEnumThunkInput`](../uobjects-other/UComposableCameraCameraNodeBase.md#stepbpenumthunkinput) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ReadBPEnumPropertyAsInt64`](../uobjects-other/UComposableCameraCameraNodeBase.md#readbpenumpropertyasint64) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`WriteEnumInt64ToBPProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#writeenumint64tobpproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |

### Inherited from [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase)

| Kind | Name | Description |
|------|------|-------------|
| `friend` | [`FLegacyUObjectCameraNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#flegacyuobjectcameranodeevaluator)  |  |
| `variable` | [`PaletteCategory`](../uobjects-other/UComposableCameraCameraNodeBase.md#palettecategory)  | Palette category in the camera-editor "Add Node" context menu. The schema reads this off the CDO and nests it under the existing "Camera Nodes" / "Compute Nodes" root via UE's "\|"-separated category path, so a value of "Rotation" surfaces as Camera Nodes->Rotation. C++ nodes set this in their constructor; Blueprint nodes (subclasses of [UComposableCameraBlueprintCameraNode](UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode)) set it in Class Defaults. Default "Misc" is intentional. Unset nodes still appear, but they cluster in one bucket so the author notices and assigns a real category. Stored as FName for POD comparison and pool reuse; mapped to FText at palette-build time via FText::FromName. |
| `variable` | [`bIsMuted`](../uobjects-other/UComposableCameraCameraNodeBase.md#bismuted)  | When true, this node is bypassed (muted) during evaluation; upstream pose passes through unchanged. |
| `variable` | [`DebugPoseBeforeTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#debugposebeforetick-1)  | Snapshot of the camera pose captured immediately before and after this node's TickNode completed. Written by TickNode's debug wrapper; read by the runtime debug panel / dump commands and the editor's debug ticker. Zero-cost in shipping builds (compiled out). |
| `variable` | [`DebugPoseAfterTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#debugposeaftertick-1)  |  |
| `variable` | [`bDebugWasTickedThisFrame`](../uobjects-other/UComposableCameraCameraNodeBase.md#bdebugwastickedthisframe-1)  | Set to true each frame this node is ticked, cleared at the start of TickCamera so debug surfaces can distinguish active vs. skipped nodes. |
| `function` | [`PostInitProperties`](../uobjects-other/UComposableCameraCameraNodeBase.md#postinitproperties) `virtual` `override` |  |
| `function` | [`GetWorld`](../uobjects-other/UComposableCameraCameraNodeBase.md#getworld-3) `virtual` `const` `override` |  |
| `function` | [`UsesBlueprintNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#usesblueprintnodeevaluator) `const` `inline` | True when this node instance is a Blueprint subclass overriding lifecycle hooks and therefore requires [FLegacyUObjectCameraNodeEvaluator](../structs/FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1). |
| `function` | [`HasNativeNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#hasnativenodeevaluator) `virtual` `const` `inline` | Overridden to true on native C++ node classes migrated to [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator). |
| `function` | [`GetNodeEvaluatorSizeInfo`](../uobjects-other/UComposableCameraCameraNodeBase.md#getnodeevaluatorsizeinfo) `virtual` `const` | Byte size and alignment required to construct this node's [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) in Arena storage. |
| `function` | [`BuildNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#buildnodeevaluator) `virtual` `const` | Construct this node's runtime evaluator inside Builder.Storage (zero UObject duplication for native C++ nodes). |
| `function` | [`Initialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#initialize-5)  |  |
| `function` | [`InitializeForEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#initializeforevaluator)  |  |
| `function` | [`TickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#ticknode)  |  |
| `function` | [`WantsPreTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#wantspretick) `virtual` `const` `inline` | Capability flags gating per-camera OnPreTick / OnPostTick multicast binding. Override to return true on C++ nodes that implement OnPreTick / OnPostTick. |
| `function` | [`WantsPostTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#wantsposttick) `virtual` `const` `inline` |  |
| `function` | [`OnEvaluationStopped`](../uobjects-other/UComposableCameraCameraNodeBase.md#onevaluationstopped-1) `virtual` | Release reversible world effects when this camera stops evaluating or ends play. Must be idempotent; resuming evaluation reuses node state. |
| `function` | [`OnTeardown`](../uobjects-other/UComposableCameraCameraNodeBase.md#onteardown-1) `virtual` | Permanent teardown hook for the node when its evaluator is released. Destroy node-owned helper actors during teardown outside garbage collection. |
| `function` | [`GetOwningCameraTag`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningcameratag) `const` |  |
| `function` | [`GetOwningCameraTags`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningcameratags-1) `const` |  |
| `function` | [`GetOwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningcamera-1) `const` `inline` |  |
| `function` | [`GetEvaluatedCameraPose`](../uobjects-other/UComposableCameraCameraNodeBase.md#getevaluatedcamerapose-1) `const` | Unified pose, framing, owner, and lens-config accessors backed by [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator). |
| `function` | [`SetEvaluatedCameraPosePosition`](../uobjects-other/UComposableCameraCameraNodeBase.md#setevaluatedcameraposeposition-1)  |  |
| `function` | [`SetEvaluatedInitialRotation`](../uobjects-other/UComposableCameraCameraNodeBase.md#setevaluatedinitialrotation-1)  |  |
| `function` | [`SetLastTickFramingFailed`](../uobjects-other/UComposableCameraCameraNodeBase.md#setlasttickframingfailed-1)  |  |
| `function` | [`GetEvaluationContextOwner`](../uobjects-other/UComposableCameraCameraNodeBase.md#getevaluationcontextowner-1) `const` |  |
| `function` | [`GetLensViewConfig`](../uobjects-other/UComposableCameraCameraNodeBase.md#getlensviewconfig-1) `const` |  |
| `function` | [`SetLensViewConfig`](../uobjects-other/UComposableCameraCameraNodeBase.md#setlensviewconfig-1)  |  |
| `function` | [`GetOwningPlayerCameraManager`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningplayercameramanager-3) `const` `inline` |  |
| `function` | [`GetLevelSequenceCompatibility`](../uobjects-other/UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility) `const` | Declare how this node behaves when evaluated without a PCM (Level Sequence path). Default: Compatible. Override on nodes that need the viewport / player controller / HUD, or that spawn new cameras through the PCM. See the enum comment. |
| `function` | [`GetLevelSequenceCompatibility_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility_implementation-1) `virtual` `const` `inline` |  |
| `function` | [`GetPatchCompatibility`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpatchcompatibility) `const` | Declare how this node behaves when placed in a Camera Patch graph (PatchSystemProposal Section 11). Default: Compatible. Override on nodes that synthesize pose from scratch (Incompatible) or have surprising semantics when reading from an upstream pose (CompatibleWithCaveat). |
| `function` | [`GetPatchCompatibility_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpatchcompatibility_implementation-1) `virtual` `const` `inline` |  |
| `function` | [`GetPinDeclarations`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations) `const` | Declare this node's input and output data pins. Override in subclasses to define pins. The editor reads these to generate visual pins, and the runtime uses them to allocate the RuntimeDataBlock. |
| `function` | [`GetPinDeclarations_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15) `virtual` `const` `inline` |  |
| `function` | [`SetRuntimeDataBlock`](../uobjects-other/UComposableCameraCameraNodeBase.md#setruntimedatablock) `inline` | Set the runtime data block for this node. Called during camera instantiation from type assets. |
| `function` | [`GetRuntimeDataBlock`](../uobjects-other/UComposableCameraCameraNodeBase.md#getruntimedatablock) `const` `inline` |  |
| `function` | [`GetRuntimeNodeIndex`](../uobjects-other/UComposableCameraCameraNodeBase.md#getruntimenodeindex-1) `const` `inline` |  |
| `function` | [`GetOwningEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#getowningevaluator-1) `const` `inline` |  |
| `function` | [`ClearCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearcompiledpinslices) `inline` |  |
| `function` | [`HasCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#hascompiledpinslices) `const` `inline` |  |
| `function` | [`BindContextForModifierScratch`](../uobjects-other/UComposableCameraCameraNodeBase.md#bindcontextformodifierscratch) `inline` | Bind evaluator/camera/PCM/DataBlock context onto a transient scratch node without running [OnInitialize()](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1). |
| `function` | [`ClearEvaluatorContext`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearevaluatorcontext) `inline` | A retained Blueprint node can outlive the evaluator and its runtime data block. |
| `function` | [`ClearContextForModifierScratch`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearcontextformodifierscratch) `inline` |  |
| `function` | [`RevalidateInPlaceModifierOverrides`](../uobjects-other/UComposableCameraCameraNodeBase.md#revalidateinplacemodifieroverrides)  | Re-resolve cached raw FProperty* entries in InPlaceModifierPinOverrides after a class layout change. |
| `function` | [`GatherAllPinDeclarations`](../uobjects-other/UComposableCameraCameraNodeBase.md#gatherallpindeclarations) `const` | Gather ALL pin declarations: calls [GetPinDeclarations()](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations) (the virtual chain), then auto-appends pins for every Instanced subobject UPROPERTY on this node. |
| `function` | [`ResolveAllInputPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#resolveallinputpins)  | Re-resolve every declared top-level input pin into its matching UPROPERTY field on this node. Called automatically by [TickNode()](../uobjects-other/UComposableCameraCameraNodeBase.md#ticknode) before [OnTickNode()](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode) when [ShouldAutoResolveInputPins()](../uobjects-other/UComposableCameraCameraNodeBase.md#shouldautoresolveinputpins) returns true. |
| `function` | [`ApplyCustomModifierWithPinOwnership`](../uobjects-other/UComposableCameraCameraNodeBase.md#applycustommodifierwithpinownership)  | Run a one-shot Custom Modifier after initialization and retain only the non-wired pin-backed properties it actually changes. Wired inputs may still be waiting for BeginPlay compute output and stay live. Called at camera activation, never from the evaluation hot path. |
| `function` | [`RegisterModifierOverrideFieldOffset`](../uobjects-other/UComposableCameraCameraNodeBase.md#registermodifieroverridefieldoffset)  | Marks one top-level property as a PCM modifier override. Matching input pins no longer write this field during initialization or tick, so the modifier remains higher priority than authored wires and parameters. Called only while a camera is constructed / reactivated. |
| `function` | [`HasModifierOverrideFieldOffset`](../uobjects-other/UComposableCameraCameraNodeBase.md#hasmodifieroverridefieldoffset) `const` | Returns true when a PCM modifier already owns this field for this camera instance. |
| `function` | [`ClearModifierOverrideFieldOffsets`](../uobjects-other/UComposableCameraCameraNodeBase.md#clearmodifieroverridefieldoffsets) `inline` | Clear one-shot and in-place modifier ownership records when resetting node properties back to template defaults. |
| `function` | [`RegisterInPlaceModifierOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#registerinplacemodifieroverride)  | Register a modifier override with both property and pin identity. In-place values and changed one-shot Custom fields use the same lookup so explicit GetInputPinValue calls honor their ownership. |
| `function` | [`UnregisterInPlaceModifierOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#unregisterinplacemodifieroverride)  | Release an in-place override so the live lower pin layer is visible again. |
| `function` | [`FindInputPinForModifierProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#findinputpinformodifierproperty) `const` | Event-time lookup used while a Modifier binding plan is built. Returns the exact top-level input pin whose name matches Property. |
| `function` | [`TryCopyUnderlyingInputPinToProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#trycopyunderlyinginputpintoproperty) `const` | Copy the lower RuntimeDataBlock value into Property on Destination. Modifier state uses this for discrete values and live exit targets. |
| `function` | [`SupportsInPlaceModifierProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#supportsinplacemodifierproperty) `virtual` `const` `inline` | Non-pin properties are rejected by default. A node can opt a specific live-read or reconfigurable property into in-place Modifier ownership. Called only when building a binding plan, never per frame. |
| `function` | [`NotifyModifierPropertyChanged`](../uobjects-other/UComposableCameraCameraNodeBase.md#notifymodifierpropertychanged-1) `inline` | Notify a node after an in-place value write. Default: live-read property, no cache work. |
| `function` | [`GetOrBuildPinBindings`](../uobjects-other/UComposableCameraCameraNodeBase.md#getorbuildpinbindings) `const` | Get or lazily build the pin binding table for this node's concrete UClass. Editor lookups validate every class's field-layout serial in the inheritance chain. The returned owner keeps a table alive across cache replacement; it does not keep reflected fields alive across Blueprint compilation. Consumers must finish before recompiling. UObject evaluation/compilation remains game-thread-only. |
| `function` | [`SetCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#setcompiledpinslices)  |  |
| `function` | [`GetInputPinValue`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalue) `const` | Read PIE trial -> Modifier -> wired -> exposed -> default. |
| `function` | [`TryResolveUnderlyingInputPin`](../uobjects-other/UComposableCameraCameraNodeBase.md#tryresolveunderlyinginputpin) `const` `inline` | Read only the lower pin layer, ignoring active in-place Modifier ownership. |
| `function` | [`SetOutputPinValue`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalue)  | Write an output pin's value to the RuntimeDataBlock. |
| `function` | [`GetInternalVariable`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariable) `const` | Read a camera-level internal variable. |
| `function` | [`SetInternalVariable`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariable)  | Write a camera-level internal variable. |
| `function` | [`GetInputPinValueBool`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluebool) `const` |  |
| `function` | [`GetInputPinValueInt32`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalueint32) `const` |  |
| `function` | [`GetInputPinValueFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluefloat) `const` |  |
| `function` | [`GetInputPinValueDouble`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluedouble) `const` |  |
| `function` | [`GetInputPinValueVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluevector) `const` |  |
| `function` | [`GetInputPinValueRotator`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluerotator) `const` |  |
| `function` | [`GetInputPinValueTransform`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluetransform) `const` |  |
| `function` | [`GetInputPinValueActor`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalueactor) `const` |  |
| `function` | [`GetInputPinValueName`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvaluename) `const` |  |
| `function` | [`GetInputPinValueEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinputpinvalueenum) `const` | Read an enum input pin's resolved value into a wildcard enum out parameter. The runtime data block stores enum slots as a normalized int64 (see GetPinTypeSize / WriteEnumInt64ToProperty). The Blueprint-facing property bound to OutValue may be FEnumProperty (underlying numeric width may be uint8/int32/int64) or FByteProperty (always uint8). We narrow-cast the int64 into the caller's property at execution time to keep the BP thunk symmetric with SetParameterBlockValue in ComposableCameraBlueprintLibrary. |
| `function` | [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function) `inline` |  |
| `function` | [`SetOutputPinValueBool`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluebool)  |  |
| `function` | [`SetOutputPinValueInt32`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalueint32)  |  |
| `function` | [`SetOutputPinValueFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluefloat)  |  |
| `function` | [`SetOutputPinValueDouble`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluedouble)  |  |
| `function` | [`SetOutputPinValueVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluevector)  |  |
| `function` | [`SetOutputPinValueRotator`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluerotator)  |  |
| `function` | [`SetOutputPinValueTransform`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluetransform)  |  |
| `function` | [`SetOutputPinValueActor`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalueactor)  |  |
| `function` | [`SetOutputPinValueName`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvaluename)  |  |
| `function` | [`SetOutputPinValueEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#setoutputpinvalueenum)  | Write a wildcard enum value to an output pin. Mirrors GetInputPinValueEnum - reads the enum from the caller's property (FEnumProperty or FByteProperty) via the numeric-property API, normalizes to int64, and stores it in the data block slot. Callers on the consumer side read it back through the same int64 channel (see ResolveAllInputPins). |
| `function` | [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function-1) `inline` |  |
| `function` | [`GetInternalVariableFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariablefloat) `const` |  |
| `function` | [`GetInternalVariableVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariablevector) `const` |  |
| `function` | [`GetInternalVariableName`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariablename) `const` |  |
| `function` | [`GetInternalVariableEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#getinternalvariableenum) `const` | Read an enum internal variable into a wildcard enum out parameter. Storage is a normalized int64; the thunk narrow-casts into the caller's property width. See GetInputPinValueEnum for the same pattern on the pin surface. |
| `function` | [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function-2) `inline` |  |
| `function` | [`SetInternalVariableFloat`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariablefloat)  |  |
| `function` | [`SetInternalVariableVector`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariablevector)  |  |
| `function` | [`SetInternalVariableName`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariablename)  |  |
| `function` | [`SetInternalVariableEnum`](../uobjects-other/UComposableCameraCameraNodeBase.md#setinternalvariableenum)  | Write a wildcard enum value to an internal variable. Normalizes to int64 via the caller's FEnumProperty/FByteProperty and stores in the data block slot. The same representation every other enum consumer reads. |
| `function` | [`DECLARE_FUNCTION`](../uobjects-other/UComposableCameraCameraNodeBase.md#declare_function-3) `inline` |  |
| `function` | [`OnPreTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#onpretick-1) `virtual` |  |
| `function` | [`OnPostTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#onposttick-1) `virtual` |  |
| `function` | [`DrawNodeDebug`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug-4) `virtual` `const` `inline` | Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode. |
| `function` | [`DrawNodeDebug2D`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug2d) `virtual` `const` `inline` | 2D counterpart to DrawNodeDebug. Fires from a separate UDebugDrawService hook on the "Game" channel. Which means it runs during PIE-possessed play (and standalone), NOT during F8 eject (editor viewport doesn't route through the game channel). That lines up with what 2D overlays are good for: screen-space debug that the player-eye perspective answers and an external view cannot (safe-zone rectangles, projected pivot markers, HUD-space gizmos). |
| `function` | [`AddReferencedObjects`](../uobjects-other/UComposableCameraCameraNodeBase.md#addreferencedobjects-7) `static` |  |
| `function` | [`ComputeStructChainLayoutHash`](../uobjects-other/UComposableCameraCameraNodeBase.md#computestructchainlayouthash) `static` | Layout hash across a UStruct/UClass inheritance chain (pointer + FieldPathSerialNumber in editor builds). |
| `function` | [`ComputeClassChainLayoutHash`](../uobjects-other/UComposableCameraCameraNodeBase.md#computeclasschainlayouthash) `static` |  |
| `variable` | [`OwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningcamera)  |  |
| `variable` | [`OwningEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningevaluator-1)  | Non-Actor evaluator owning this node when running outside [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase). |
| `variable` | [`OwningPlayerCameraManager`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningplayercameramanager)  |  |
| `variable` | [`RuntimeDataBlock`](../uobjects-other/UComposableCameraCameraNodeBase.md#runtimedatablock)  | Runtime data block for the pin system. Set when running from a camera type asset. |
| `variable` | [`RuntimeNodeIndex`](../uobjects-other/UComposableCameraCameraNodeBase.md#runtimenodeindex-2)  | This node's index in the camera type asset's NodeTemplates array. |
| `function` | [`ShouldAutoResolveInputPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#shouldautoresolveinputpins) `virtual` `const` `inline` | Opt-out hook for the auto-resolve-before-tick behavior. Override and return false on nodes that manage their own pin reads (e.g. nodes whose UPROPERTYs must survive across frames or are written by external actors mid-tick). |
| `function` | [`OnModifierPropertyChanged`](../uobjects-other/UComposableCameraCameraNodeBase.md#onmodifierpropertychanged-1) `virtual` `inline` | Override when a supported Modifier property owns derived runtime caches. |
| `function` | [`EnsureStandaloneNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#ensurestandalonenodeevaluator)  |  |
| `function` | [`OnInitialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1)  | Per-activation one-shot initialization. Called exactly once per camera activation, after OwningCamera / OwningPlayerCameraManager / RuntimeDataBlock have all been wired. This is the hook for caching refs, instantiating internal objects, reading exposed parameters, and seeding any per-activation state the node needs before the first Tick. |
| `function` | [`OnInitialize_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize_implementation-5) `virtual` `inline` |  |
| `function` | [`OnFirstTickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#onfirstticknode)  | Called exactly once on the first TickNode after activation, immediately after [ResolveAllInputPins()](../uobjects-other/UComposableCameraCameraNodeBase.md#resolveallinputpins) and immediately before [OnTickNode()](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode). |
| `function` | [`OnFirstTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onfirstticknode_implementation) `virtual` `inline` |  |
| `function` | [`OnTickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode)  | Main node logic implemented here. This node can read/write pin values and/or CameraPose. |
| `function` | [`OnTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode_implementation-15) `virtual` `inline` |  |
| `variable` | [`bHasHadFirstTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhashadfirsttick-1)  | Set to true after the first TickNode call. Cleared by [Initialize()](../uobjects-other/UComposableCameraCameraNodeBase.md#initialize-5) so re-activation re-triggers OnFirstTickNode on the new first frame. |
| `variable` | [`bHasInitializedLegacyUObject`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasinitializedlegacyuobject)  | True after [OnInitialize()](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1) ran for the legacy UObject tick path. Ensures native nodes falling back to the legacy path (due to legacy UObject overrides) always run [OnInitialize()](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1) before their first [OnTickNode()](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode). |
| `variable` | [`bHasBlueprintInitOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasblueprintinitoverride)  | Cached once at construction/init so native C++ nodes call _Implementation directly via vtable instead of UHT's per-frame FindFunctionChecked + ProcessEvent. |
| `variable` | [`bHasBlueprintFirstTickOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasblueprintfirsttickoverride)  |  |
| `variable` | [`bHasBlueprintTickOverride`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhasblueprinttickoverride)  |  |
| `variable` | [`StandaloneEvaluatorStorage`](../uobjects-other/UComposableCameraCameraNodeBase.md#standaloneevaluatorstorage)  | Lazy standalone evaluator allocated ONLY when unit-test / legacy C++ code calls [TickNode()](../uobjects-other/UComposableCameraCameraNodeBase.md#ticknode) directly on a standalone UObject outside [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator). Null on all TypeAsset templates. |
| `variable` | [`StandaloneNodeEvaluator`](../uobjects-other/UComposableCameraCameraNodeBase.md#standalonenodeevaluator)  |  |
| `variable` | [`ModifierOverrideFieldOffsets`](../uobjects-other/UComposableCameraCameraNodeBase.md#modifieroverridefieldoffsets)  | Field offsets protected from per-frame pin auto-resolution by the active PCM modifier. Inline storage covers normal modifier sizes without a heap allocation; populated only during camera construction. |
| `variable` | [`InPlaceModifierPinOverrides`](../uobjects-other/UComposableCameraCameraNodeBase.md#inplacemodifierpinoverrides)  | Explicit pin reader cache shared by in-place and one-shot Custom modifiers. |
| `variable` | [`CachedActiveSubobjectPinBindings`](../uobjects-other/UComposableCameraCameraNodeBase.md#cachedactivesubobjectpinbindings)  |  |
| `variable` | [`CompiledPinLayoutOwner`](../uobjects-other/UComposableCameraCameraNodeBase.md#compiledpinlayoutowner)  | Strong lifetime anchor for CompiledPinCopyOps / CompiledOutputPins views so they can never dangle if OwningEvaluator drops CompiledLayout. |
| `variable` | [`CompiledPinCopyOps`](../uobjects-other/UComposableCameraCameraNodeBase.md#compiledpincopyops)  |  |
| `variable` | [`CompiledOutputPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#compiledoutputpins)  |  |
| `variable` | [`bHasCompiledPinSlices`](../uobjects-other/UComposableCameraCameraNodeBase.md#bhascompiledpinslices)  |  |
| `variable` | [`CachedNativePinBindings`](../uobjects-other/UComposableCameraCameraNodeBase.md#cachednativepinbindings)  |  |
| `function` | [`CacheBlueprintDispatchFlags`](../uobjects-other/UComposableCameraCameraNodeBase.md#cacheblueprintdispatchflags)  |  |
| `function` | [`AutoDeclareBlueprintPropertyPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#autodeclareblueprintpropertypins) `const` | Auto-iterate all Instanced UPROPERTY fields and declare their child pins. |
| `function` | [`AutoDeclareSubobjectPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#autodeclaresubobjectpins) `const` |  |
| `function` | [`DeclareSubobjectPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#declaresubobjectpins) `const` |  |
| `function` | [`AutoApplySubobjectPinValues`](../uobjects-other/UComposableCameraCameraNodeBase.md#autoapplysubobjectpinvalues)  | Auto-iterate all Instanced UPROPERTY fields and apply resolved pin values. |
| `function` | [`ApplySubobjectPinValues`](../uobjects-other/UComposableCameraCameraNodeBase.md#applysubobjectpinvalues)  |  |
| `function` | [`ApplySubobjectPinValuesAndCache`](../uobjects-other/UComposableCameraCameraNodeBase.md#applysubobjectpinvaluesandcache)  |  |
| `function` | [`ResolveCachedSubobjectPins`](../uobjects-other/UComposableCameraCameraNodeBase.md#resolvecachedsubobjectpins)  |  |
| `function` | [`StepBPEnumThunkInput`](../uobjects-other/UComposableCameraCameraNodeBase.md#stepbpenumthunkinput) `const` | Step the wildcard `Value` argument off `Stack` safely without ever passing `nullptr` to literal-constant Kismet VM opcodes (which write unconditionally to RESULT_PARAM). |
| `function` | [`ReadBPEnumPropertyAsInt64`](../uobjects-other/UComposableCameraCameraNodeBase.md#readbpenumpropertyasint64) `const` | Shared helper used by all enum CustomThunks to normalize a Blueprint-side enum property (FEnumProperty or FByteProperty) into the data block's canonical int64 representation. Returns false if the property is not an enum-backed numeric type. |
| `function` | [`WriteEnumInt64ToBPProperty`](../uobjects-other/UComposableCameraCameraNodeBase.md#writeenumint64tobpproperty) `const` | Inverse of ReadBPEnumPropertyAsInt64: narrow-cast a normalized int64 into the caller's enum property (FEnumProperty underlying numeric width, or FByteProperty uint8). No-op on unknown kinds. Non-const because DECLARE_FUNCTION inline thunks need a matching this-pointer. The write itself is into the caller's memory, not the node. |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraVolumeSource`](../enumerations/Enumerations.md#ecomposablecameravolumesource) | [`VolumeSource`](#volumesource)  | Where the volume geometry comes from. |
| `TObjectPtr< AActor >` | [`VolumeActor`](#volumeactor)  | Actor with a `UShapeComponent` (UBoxComponent / USphereComponent) whose transform and scaled extents define the volume. The first shape component found via `GetComponents<UShapeComponent>` wins. Multiple shape components on one actor are not supported; use Inline mode or a dedicated actor with a single shape when precise control is needed. |
| [`EComposableCameraVolumeShape`](../enumerations/Enumerations.md#ecomposablecameravolumeshape) | [`Shape`](#shape)  | Inline-mode shape selector. Ignored in FromActor mode (the shape comes from the component's class). |
| `FVector` | [`VolumeCenter`](#volumecenter)  | Inline-mode volume center in world space. |
| `FRotator` | [`VolumeRotation`](#volumerotation)  | Inline-mode volume rotation (world space). Only affects the Box shape - an OBB is the difference from an AABB. Ignored for Sphere. |
| `FVector` | [`BoxExtents`](#boxextents)  | Inline-mode box half-extents in the volume's local space (pre-rotation). |
| `float` | [`SphereRadius`](#sphereradius)  | Inline-mode sphere radius in world units. |
| TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) > | [`ClampInterpolator`](#clampinterpolator)  | Optional interpolator applied per axis to the output position. When set, the node keeps a private `LastSmoothedPosition` and each tick smooths it toward the (clamp or pass-through) target using THREE independent 1D interpolator instances (one per world-space axis), preserving the filter's dynamics per axis. When null, the node is stateless and the output is a hard projection / pass-through. |

---

#### VolumeSource { #volumesource }

```cpp
EComposableCameraVolumeSource VolumeSource { EComposableCameraVolumeSource::FromActor }
```

Type: [`EComposableCameraVolumeSource`](../enumerations/Enumerations.md#ecomposablecameravolumesource)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:110

Where the volume geometry comes from.

---

#### VolumeActor { #volumeactor }

```cpp
TObjectPtr< AActor > VolumeActor { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:118

Actor with a `UShapeComponent` (UBoxComponent / USphereComponent) whose transform and scaled extents define the volume. The first shape component found via `GetComponents<UShapeComponent>` wins. Multiple shape components on one actor are not supported; use Inline mode or a dedicated actor with a single shape when precise control is needed.

---

#### Shape { #shape }

```cpp
EComposableCameraVolumeShape Shape { EComposableCameraVolumeShape::Box }
```

Type: [`EComposableCameraVolumeShape`](../enumerations/Enumerations.md#ecomposablecameravolumeshape)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:123

Inline-mode shape selector. Ignored in FromActor mode (the shape comes from the component's class).

---

#### VolumeCenter { #volumecenter }

```cpp
FVector VolumeCenter { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:127

Inline-mode volume center in world space.

---

#### VolumeRotation { #volumerotation }

```cpp
FRotator VolumeRotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:131

Inline-mode volume rotation (world space). Only affects the Box shape - an OBB is the difference from an AABB. Ignored for Sphere.

---

#### BoxExtents { #boxextents }

```cpp
FVector BoxExtents { FVector(500.f, 500.f, 300.f) }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:135

Inline-mode box half-extents in the volume's local space (pre-rotation).

---

#### SphereRadius { #sphereradius }

```cpp
float SphereRadius { 500.f }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:139

Inline-mode sphere radius in world units.

---

#### ClampInterpolator { #clampinterpolator }

```cpp
TObjectPtr< UComposableCameraInterpolatorBase > ClampInterpolator
```

Type: TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:154

Optional interpolator applied per axis to the output position. When set, the node keeps a private `LastSmoothedPosition` and each tick smooths it toward the (clamp or pass-through) target using THREE independent 1D interpolator instances (one per world-space axis), preserving the filter's dynamics per axis. When null, the node is stateless and the output is a hard projection / pass-through.

Picks the same UInterpolatorBase instanced subobject pattern that CollisionPush / PivotDamping use. Users choose between SpringDamper, IIR, SimpleSpring, etc.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraVolumeConstraintNode`](#ucomposablecameravolumeconstraintnode-1) `inline` |  |
| `void` | [`OnInitialize_Implementation`](#oninitialize_implementation-23) `virtual` `override` |  |
| `void` | [`OnTickNode_Implementation`](#onticknode_implementation-49) `virtual` `override` |  |
| `void` | [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-49) `virtual` `const` `override` |  |
| `void` | [`DrawNodeDebug`](#drawnodedebug-13) `virtual` `const` `override` | Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode. |

---

#### UComposableCameraVolumeConstraintNode { #ucomposablecameravolumeconstraintnode-1 }

`inline`

```cpp
inline UComposableCameraVolumeConstraintNode()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:93

---

#### OnInitialize_Implementation { #oninitialize_implementation-23 }

`virtual` `override`

```cpp
virtual void OnInitialize_Implementation() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:97

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnInitialize_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize_implementation-5)

---

#### OnTickNode_Implementation { #onticknode_implementation-49 }

`virtual` `override`

```cpp
virtual void OnTickNode_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:98

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode_implementation-15)

---

#### GetPinDeclarations_Implementation { #getpindeclarations_implementation-49 }

`virtual` `const` `override`

```cpp
virtual void GetPinDeclarations_Implementation(TArray< FComposableCameraNodePinDeclaration > & OutPins) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:99

##### Reimplements

- [`UComposableCameraCameraNodeBase::GetPinDeclarations_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15)

---

#### DrawNodeDebug { #drawnodedebug-13 }

`virtual` `const` `override`

```cpp
virtual void DrawNodeDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:102

Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode.

Access the owning camera via [`OwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningcamera) and current-frame pin values via the usual `GetInputPinValue<T>()` / member-read path. This hook fires AFTER TickNode, so pin-backed UPROPERTYs still hold the resolved values from the most recent evaluation.

`bViewerIsOutsideCamera` mirrors the ticker's frustum-draw flag: true when the viewer is observing the camera from outside (F8 eject, SIE, or `CCS.Debug.Viewport.AlwaysShow`), false when the player is looking through the camera. Most gizmos (pivot spheres at distant characters, lines to look-at targets, spline polylines far in the world) can ignore this and draw unconditionally. Gizmos that sit AT the camera's own position (e.g. `CollisionPushNode`'s self-collision sphere) should gate on this bool so they don't hermetically seal the player inside the wireframe during live gameplay.

Default implementation does nothing. Compiled out in shipping builds.

##### Reimplements

- [`UComposableCameraCameraNodeBase::DrawNodeDebug`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug-4)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > > | [`ClampInterpolatorX_T`](#clampinterpolatorx_t)  | Per-axis 1D interpolator instances built from ClampInterpolator in OnInitialize. Three independent filter states let the X/Y/Z smoothing dynamics stay decoupled. A spring overshoot on X shouldn't bleed into Y / Z. |
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > > | [`ClampInterpolatorY_T`](#clampinterpolatory_t)  |  |
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > > | [`ClampInterpolatorZ_T`](#clampinterpolatorz_t)  |  |
| `FVector` | [`LastSmoothedPosition`](#lastsmoothedposition)  | Persistent smoothed output. Seeded on the first tick from the upstream position so the first frame isn't a snap from origin. |
| `bool` | [`bHasSeededSmoothing`](#bhasseededsmoothing-1)  | Cleared in OnInitialize; set to true the first time OnTickNode runs so the seed happens against the live upstream pose. Re-activation resets this via OnInitialize. |
| `bool` | [`bSmoothingActive`](#bsmoothingactive)  |  |
| `bool` | [`bLoggedInvalidVolume`](#bloggedinvalidvolume)  |  |
| `FResolvedVolume` | [`DebugResolvedVolume`](#debugresolvedvolume)  |  |
| `bool` | [`DebugHasResolvedVolume`](#debughasresolvedvolume)  |  |
| `bool` | [`DebugIsClamping`](#debugisclamping)  |  |
| `FVector` | [`DebugClampedPosition`](#debugclampedposition)  |  |

---

#### ClampInterpolatorX_T { #clampinterpolatorx_t }

```cpp
TUniquePtr< TCameraInterpolator< TValueTypeWrapper< double > > > ClampInterpolatorX_T
```

Type: TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:184

Per-axis 1D interpolator instances built from ClampInterpolator in OnInitialize. Three independent filter states let the X/Y/Z smoothing dynamics stay decoupled. A spring overshoot on X shouldn't bleed into Y / Z.

---

#### ClampInterpolatorY_T { #clampinterpolatory_t }

```cpp
TUniquePtr< TCameraInterpolator< TValueTypeWrapper< double > > > ClampInterpolatorY_T
```

Type: TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:185

---

#### ClampInterpolatorZ_T { #clampinterpolatorz_t }

```cpp
TUniquePtr< TCameraInterpolator< TValueTypeWrapper< double > > > ClampInterpolatorZ_T
```

Type: TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:186

---

#### LastSmoothedPosition { #lastsmoothedposition }

```cpp
FVector LastSmoothedPosition { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:190

Persistent smoothed output. Seeded on the first tick from the upstream position so the first frame isn't a snap from origin.

---

#### bHasSeededSmoothing { #bhasseededsmoothing-1 }

```cpp
bool bHasSeededSmoothing { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:195

Cleared in OnInitialize; set to true the first time OnTickNode runs so the seed happens against the live upstream pose. Re-activation resets this via OnInitialize.

---

#### bSmoothingActive { #bsmoothingactive }

```cpp
bool bSmoothingActive { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:196

---

#### bLoggedInvalidVolume { #bloggedinvalidvolume }

```cpp
bool bLoggedInvalidVolume { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:197

---

#### DebugResolvedVolume { #debugresolvedvolume }

```cpp
FResolvedVolume DebugResolvedVolume
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:202

---

#### DebugHasResolvedVolume { #debughasresolvedvolume }

```cpp
bool DebugHasResolvedVolume { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:203

---

#### DebugIsClamping { #debugisclamping }

```cpp
bool DebugIsClamping { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:204

---

#### DebugClampedPosition { #debugclampedposition }

```cpp
FVector DebugClampedPosition { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:205

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`ResolveVolume`](#resolvevolume) `const` | Fill OutVolume from the current VolumeSource / VolumeActor / Inline properties. Returns false when the source can't provide a usable volume (e.g. FromActor with null actor, or no supported shape component). Logs the specific reason. |

---

#### ResolveVolume { #resolvevolume }

`const`

```cpp
bool ResolveVolume(FResolvedVolume & OutVolume) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:173

Fill OutVolume from the current VolumeSource / VolumeActor / Inline properties. Returns false when the source can't provide a usable volume (e.g. FromActor with null actor, or no supported shape component). Logs the specific reason.

### Private Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`NearestPointInVolume`](#nearestpointinvolume) `static` | Return the nearest point inside the volume to WorldPos. `OutIsAlreadyInside` is set to true when WorldPos was already inside (the returned point equals WorldPos in that case). |

---

#### NearestPointInVolume { #nearestpointinvolume }

`static`

```cpp
static FVector NearestPointInVolume(const FResolvedVolume & Volume, const FVector & WorldPos, bool & OutIsAlreadyInside)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:178

Return the nearest point inside the volume to WorldPos. `OutIsAlreadyInside` is set to true when WorldPos was already inside (the returned point equals WorldPos in that case).
