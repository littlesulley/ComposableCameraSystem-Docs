
# UComposableCameraCompositionFramingNode { #ucomposablecameracompositionframingnode }

```cpp
#include <ComposableCameraCompositionFramingNode.h>
```

```cpp
class UComposableCameraCompositionFramingNode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:71

> **Inherits:** [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase)

Camera node that wraps the Composition Solver. Produces a complete camera pose (Position + Rotation + FOV + Focus + Aperture) from an authored [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) each tick.

Author the Shot in Details or supply it from a [Sequencer Camera Instance](../../sequencer-camera-instances.md). The Shot includes a target array and has no graph pin.

Pose-overwriting node. Position + Rotation + FieldOfView + Aperture + FocusDistance are unconditionally written from the solver result when it succeeds. If you want upstream nodes to contribute, place them DOWNSTREAM (after the Composition node), not upstream.

`PhysicalCameraBlendWeight` is forced to 1.0 so the Aperture + FocusDistance written by the solver are actually consumed by the renderer's DoF system. If you don't want physical-camera DoF, follow this node with a downstream node (e.g. a custom one) that sets `PhysicalCameraBlendWeight` back to 0.

`FocalLength` is set to -1 to put the pose in "FOV is authoritative" mode (matches `LensNode::bOverrideFieldOfViewFromFocalLength = true` semantics). Downstream `LensNode` may override.

When `Shot.Placement.PlacementAnchor` or `Shot.Aim.AimAnchor` is unresolvable (invalid index, all weights zero, etc.), the node passes the upstream pose through unmodified and the solver logs a warning. Camera doesn't snap; previous frame's pose effectively persists.

&ndash; Patch compatibility ----------------------------------------------&mdash;

`Incompatible`. The node's whole purpose is to overwrite the pose; layering a Patch on top of it has no defined semantics. Same classification as `RelativeFixedPoseNode` / `MixingCameraNode`.

&ndash; Bounds-cache lifecycle -------------------------------------------&mdash;

[`OnInitialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1) refreshes the AutoFromComponentBounds cache for every target with that BoundsShape. Covers `StaticSnapshot` policy entirely and seeds Periodic / Live so their first tick uses fresh data.

[`OnTickNode`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode) then refreshes per-target according to policy:

* `Live`: refresh every frame.
* `Periodic`: refresh when `LocalFrameCounter % Interval == 0`.
* `StaticSnapshot`: never refresh after OnInitialize.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`Shot`](#shot-3) | `variable` | Declared here |
| [`UComposableCameraCompositionFramingNode`](#ucomposablecameracompositionframingnode-1) | `function` | Declared here |
| [`OnInitialize_Implementation`](#oninitialize_implementation-27) | `function` | Declared here |
| [`OnEvaluationStopped`](#onevaluationstopped-6) | `function` | Declared here |
| [`OnTeardown`](#onteardown-6) | `function` | Declared here |
| [`OnTickNode_Implementation`](#onticknode_implementation-53) | `function` | Declared here |
| [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-53) | `function` | Declared here |
| [`GetPatchCompatibility_Implementation`](#getpatchcompatibility_implementation-8) | `function` | Declared here |
| [`DrawNodeDebug`](#drawnodedebug-16) | `function` | Declared here |
| [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer) | `function` | Declared here |
| [`SetExternalAspectRatioOverride`](#setexternalaspectratiooverride) | `function` | Declared here |
| [`GetActiveInstances`](#getactiveinstances) | `function` | Declared here |
| [`PruneStaleActiveInstances`](#prunestaleactiveinstances) | `function` | Declared here |
| [`LocalFrameCounter`](#localframecounter) | `variable` | Declared here |
| [`bLastTickWasUnresolved`](#blasttickwasunresolved) | `variable` | Declared here |
| [`LastUnresolvedTargetCount`](#lastunresolvedtargetcount) | `variable` | Declared here |
| [`bHasLastPrimaryOutputPose`](#bhaslastprimaryoutputpose) | `variable` | Declared here |
| [`LastPrimaryOutputPosition`](#lastprimaryoutputposition) | `variable` | Declared here |
| [`LastPrimaryOutputRotation`](#lastprimaryoutputrotation) | `variable` | Declared here |
| [`LastPrimaryDistance`](#lastprimarydistance) | `variable` | Declared here |
| [`LastPrimaryFOV`](#lastprimaryfov) | `variable` | Declared here |
| [`LastPrimaryRoll`](#lastprimaryroll) | `variable` | Declared here |
| [`bHasLastSecondaryOutputPose`](#bhaslastsecondaryoutputpose) | `variable` | Declared here |
| [`LastSecondaryOutputPosition`](#lastsecondaryoutputposition) | `variable` | Declared here |
| [`LastSecondaryOutputRotation`](#lastsecondaryoutputrotation) | `variable` | Declared here |
| [`LastSecondaryDistance`](#lastsecondarydistance) | `variable` | Declared here |
| [`LastSecondaryFOV`](#lastsecondaryfov) | `variable` | Declared here |
| [`LastSecondaryRoll`](#lastsecondaryroll) | `variable` | Declared here |
| [`bHasSecondaryShot`](#bhassecondaryshot) | `variable` | Declared here |
| [`SecondaryShot`](#secondaryshot) | `variable` | Declared here |
| [`ActiveBlendTransition`](#activeblendtransition) | `variable` | Declared here |
| [`ActiveBlendAlpha`](#activeblendalpha) | `variable` | Declared here |
| [`ExternalAspectRatioOverride`](#externalaspectratiooverride) | `variable` | Declared here |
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
| [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) | [`Shot`](#shot-3)  | Authored Shot. Drives the Composition Solver each tick. Edited in the node's Details panel. NOT pin-exposable: [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) contains a `TArray<FShotTarget>` which violates the pin data block's POD constraint. The active Camera Instance supplies its composition to the framing evaluator each frame. |

---

#### Shot { #shot-3 }

```cpp
FComposableCameraShot Shot
```

Type: [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:120

Authored Shot. Drives the Composition Solver each tick. Edited in the node's Details panel. NOT pin-exposable: [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) contains a `TArray<FShotTarget>` which violates the pin data block's POD constraint. The active Camera Instance supplies its composition to the framing evaluator each frame.

`BlueprintReadOnly` because Shot data is designer-authored content, not gameplay-controlled state.

During a two-Shot blend the field is treated as the *primary* (outgoing) Shot. The secondary Shot is held in `SecondaryShot` and active iff `bHasSecondaryShot` is true.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraCompositionFramingNode`](#ucomposablecameracompositionframingnode-1) `inline` |  |
| `void` | [`OnInitialize_Implementation`](#oninitialize_implementation-27) `virtual` `override` |  |
| `void` | [`OnEvaluationStopped`](#onevaluationstopped-6) `virtual` `override` | Release reversible world effects when this camera stops evaluating or ends play. Must be idempotent; resuming evaluation reuses node state. |
| `void` | [`OnTeardown`](#onteardown-6) `virtual` `override` | Permanent teardown hook for the node when its evaluator is released. Destroy node-owned helper actors during teardown outside garbage collection. |
| `void` | [`OnTickNode_Implementation`](#onticknode_implementation-53) `virtual` `override` |  |
| `void` | [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-53) `virtual` `const` `override` |  |
| [`EComposableCameraNodePatchCompatibility`](../enumerations/Enumerations.md#ecomposablecameranodepatchcompatibility) | [`GetPatchCompatibility_Implementation`](#getpatchcompatibility_implementation-8) `virtual` `const` `override` |  |
| `void` | [`DrawNodeDebug`](#drawnodedebug-16) `virtual` `const` `override` | Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode. |
| `void` | [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer)  | Supply the instance's active composition. |
| `void` | [`SetExternalAspectRatioOverride`](#setexternalaspectratiooverride) `inline` | Supply the effective output aspect ratio for framing. |

---

#### UComposableCameraCompositionFramingNode { #ucomposablecameracompositionframingnode-1 }

`inline`

```cpp
inline UComposableCameraCompositionFramingNode()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:77

---

#### OnInitialize_Implementation { #oninitialize_implementation-27 }

`virtual` `override`

```cpp
virtual void OnInitialize_Implementation() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:81

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnInitialize_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize_implementation-5)

---

#### OnEvaluationStopped { #onevaluationstopped-6 }

`virtual` `override`

```cpp
virtual void OnEvaluationStopped() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:82

Release reversible world effects when this camera stops evaluating or ends play. Must be idempotent; resuming evaluation reuses node state.

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnEvaluationStopped`](../uobjects-other/UComposableCameraCameraNodeBase.md#onevaluationstopped-1)

---

#### OnTeardown { #onteardown-6 }

`virtual` `override`

```cpp
virtual void OnTeardown() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:83

Permanent teardown hook for the node when its evaluator is released. Destroy node-owned helper actors during teardown outside garbage collection.

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnTeardown`](../uobjects-other/UComposableCameraCameraNodeBase.md#onteardown-1)

---

#### OnTickNode_Implementation { #onticknode_implementation-53 }

`virtual` `override`

```cpp
virtual void OnTickNode_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:84

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode_implementation-15)

---

#### GetPinDeclarations_Implementation { #getpindeclarations_implementation-53 }

`virtual` `const` `override`

```cpp
virtual void GetPinDeclarations_Implementation(TArray< FComposableCameraNodePinDeclaration > & OutPins) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:87

##### Reimplements

- [`UComposableCameraCameraNodeBase::GetPinDeclarations_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15)

---

#### GetPatchCompatibility_Implementation { #getpatchcompatibility_implementation-8 }

`virtual` `const` `override`

```cpp
virtual EComposableCameraNodePatchCompatibility GetPatchCompatibility_Implementation() const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:89

##### Reimplements

- [`UComposableCameraCameraNodeBase::GetPatchCompatibility_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpatchcompatibility_implementation-1)

---

#### DrawNodeDebug { #drawnodedebug-16 }

`virtual` `const` `override`

```cpp
virtual void DrawNodeDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:92

Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode.

Access the owning camera via [`OwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningcamera) and current-frame pin values via the usual `GetInputPinValue<T>()` / member-read path. This hook fires AFTER TickNode, so pin-backed UPROPERTYs still hold the resolved values from the most recent evaluation.

`bViewerIsOutsideCamera` mirrors the ticker's frustum-draw flag: true when the viewer is observing the camera from outside (F8 eject, SIE, or `CCS.Debug.Viewport.AlwaysShow`), false when the player is looking through the camera. Most gizmos (pivot spheres at distant characters, lines to look-at targets, spline polylines far in the world) can ignore this and draw unconditionally. Gizmos that sit AT the camera's own position (e.g. `CollisionPushNode`'s self-collision sphere) should gate on this bool so they don't hermetically seal the player inside the wireframe during live gameplay.

Default implementation does nothing. Compiled out in shipping builds.

##### Reimplements

- [`UComposableCameraCameraNodeBase::DrawNodeDebug`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug-4)

---

#### SetActiveShotsFromSequencer { #setactiveshotsfromsequencer }

```cpp
void SetActiveShotsFromSequencer(const FComposableCameraShot & InPrimaryShot, const FComposableCameraShot * InSecondaryShot, UComposableCameraTransitionDataAsset * InTransition, float InAlpha, bool bPrimaryChanged = false, bool bPrimaryWasPreviousSecondary = false, bool bSecondaryChanged = false)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:160

The Camera Instance path supplies one primary Shot and passes null for the secondary Shot and transition. To switch instance outputs in Sequencer, use Camera Cuts.

Direct callers may supply a second Shot and transition to blend both solutions by `InAlpha`. The change flags reset cached solver history or carry secondary state into the primary role.

---

#### SetExternalAspectRatioOverride { #setexternalaspectratiooverride }

`inline`

```cpp
inline void SetExternalAspectRatioOverride(float Aspect)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:185

Push the effective render aspect ratio for solver use. The node by default queries `GetEffectiveViewportAspectRatio` from [`OwningPlayerCameraManager`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningplayercameramanager), which is null in the LS Component path ->falls back to either GameViewport (PIE) or editor active viewport. That works for unconstrained CineCams, but with `bConstrainAspectRatio == true` the renderer letterboxes to the filmback-derived aspect regardless of viewport, and the solver needs to match. The LS Component computes the effective aspect via `GetEffectiveAspectRatioForCineCamera(OutputCineCameraComponent)` and pushes it here; OnTickNode prefers the override when > 0.

The Level Sequence component supplies the aspect ratio before invoking the solver. PCM-driven path doesn't call this. Falls back to the [`OwningPlayerCameraManager`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningplayercameramanager) query, which is correct for gameplay (PCM has access to PlayerController viewport).

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| const TSet< TWeakObjectPtr< [`UComposableCameraCompositionFramingNode`](#ucomposablecameracompositionframingnode) > > & | [`GetActiveInstances`](#getactiveinstances) `static` | Per-process registry of all currently-evaluating framing nodes - read by [`FComposableCameraShotZoneOverlay`](../structs/FComposableCameraShotZoneOverlay.md#fcomposablecamerashotzoneoverlay) (`CCS.Debug.Viewport.ShotZones` overlay). Each instance adds itself in [`OnInitialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1) and removes itself immediately in [`OnEvaluationStopped`](#onevaluationstopped-6) / [`OnTeardown`](#onteardown-6) while still a live UObject (never in `BeginDestroy`, where `TWeakObjectPtr(this)` hashes as null). |
| `void` | [`PruneStaleActiveInstances`](#prunestaleactiveinstances) `static` |  |

---

#### GetActiveInstances { #getactiveinstances }

`static`

```cpp
static const TSet< TWeakObjectPtr< UComposableCameraCompositionFramingNode > > & GetActiveInstances()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:100

Per-process registry of all currently-evaluating framing nodes - read by [`FComposableCameraShotZoneOverlay`](../structs/FComposableCameraShotZoneOverlay.md#fcomposablecamerashotzoneoverlay) (`CCS.Debug.Viewport.ShotZones` overlay). Each instance adds itself in [`OnInitialize`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize-1) and removes itself immediately in [`OnEvaluationStopped`](#onevaluationstopped-6) / [`OnTeardown`](#onteardown-6) while still a live UObject (never in `BeginDestroy`, where `TWeakObjectPtr(this)` hashes as null).

---

#### PruneStaleActiveInstances { #prunestaleactiveinstances }

`static`

```cpp
static void PruneStaleActiveInstances()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:101

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`LocalFrameCounter`](#localframecounter)  | Per-instance frame counter for the `Periodic` bounds-cache policy. Reset in OnInitialize, incremented at the end of every OnTickNode. [`EBoundsCachePolicy::Live`](../enumerations/Enumerations.md#eboundscachepolicy) ignores this; `StaticSnapshot` doesn't touch the cache after OnInitialize. |
| `bool` | [`bLastTickWasUnresolved`](#blasttickwasunresolved)  |  |
| `int32` | [`LastUnresolvedTargetCount`](#lastunresolvedtargetcount)  |  |
| `bool` | [`bHasLastPrimaryOutputPose`](#bhaslastprimaryoutputpose)  | True iff `LastPrimaryOutputPose` carries a valid prior solve. False = next tick performs a hard solve and seeds the cache. |
| `FVector` | [`LastPrimaryOutputPosition`](#lastprimaryoutputposition)  | Position + rotation produced by the most recent successful primary solve. Read by the next tick to project Aim/Placement anchors when the corresponding zones are enabled. Only Position + Rotation are cached because the Solver re-derives FOV / Focus from the current frame's context regardless. |
| `FRotator` | [`LastPrimaryOutputRotation`](#lastprimaryoutputrotation)  |  |
| `float` | [`LastPrimaryDistance`](#lastprimarydistance)  | Last frame's effective `Placement.Distance` (post-damping + post-clamp) for the primary shot. `< 0` means no prior. Solver skips Distance damping on the next tick and uses the authored value. Cached together with the pose because both share the same activation / Section-boundary lifecycle. |
| `float` | [`LastPrimaryFOV`](#lastprimaryfov)  | Last frame's effective FOV / Roll for the primary shot. Sentinel semantics match `FShotPriorPose::LastFOV` / `LastRoll`: `LastPrimaryFOV < 0` means no prior; `LastPrimaryRoll == FLT_MAX` means no prior. Solver skips the corresponding damping on the next tick when the prior is absent. |
| `float` | [`LastPrimaryRoll`](#lastprimaryroll)  |  |
| `bool` | [`bHasLastSecondaryOutputPose`](#bhaslastsecondaryoutputpose)  | Same as primary, but for the secondary (incoming) shot. Cleared whenever [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer) transitions out of the secondary-active state. |
| `FVector` | [`LastSecondaryOutputPosition`](#lastsecondaryoutputposition)  |  |
| `FRotator` | [`LastSecondaryOutputRotation`](#lastsecondaryoutputrotation)  |  |
| `float` | [`LastSecondaryDistance`](#lastsecondarydistance)  |  |
| `float` | [`LastSecondaryFOV`](#lastsecondaryfov)  |  |
| `float` | [`LastSecondaryRoll`](#lastsecondaryroll)  |  |
| `bool` | [`bHasSecondaryShot`](#bhassecondaryshot)  | True iff a secondary (incoming) Shot is currently active for blend. When false Shot is the sole solver input. |
| [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) | [`SecondaryShot`](#secondaryshot)  | Secondary Shot. Optional incoming composition for a two-Shot blend. Only consumed when `bHasSecondaryShot` is true and `ActiveBlendTransition` is non-null. |
| TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`ActiveBlendTransition`](#activeblendtransition)  | Resolved EnterTransition asset for the active two-Shot blend. Set by [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer). Null indicates hard cut: the node treats this as "secondary Shot is unused" and runs only the primary solver path. |
| `float` | [`ActiveBlendAlpha`](#activeblendalpha)  | Secondary's contribution weight in [0, 1] for the active blend. 0 = primary fully dominant; 1 = secondary fully dominant. |
| `float` | [`ExternalAspectRatioOverride`](#externalaspectratiooverride)  | Push-from-LSComponent override for the solver's `ViewportAspectRatio`. Honors CineCam's `bConstrainAspectRatio` (filmback-derived) vs unconstrained (live viewport size, including editor scrub via the [`FGetActiveEditorViewport`](../structs/FGetActiveEditorViewport.md#fgetactiveeditorviewport) hook). 0 = no override, fall back to `GetEffectiveViewportAspectRatio(OwningPlayerCameraManager)`. |

---

#### LocalFrameCounter { #localframecounter }

```cpp
int32 LocalFrameCounter = 0
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:197

Per-instance frame counter for the `Periodic` bounds-cache policy. Reset in OnInitialize, incremented at the end of every OnTickNode. [`EBoundsCachePolicy::Live`](../enumerations/Enumerations.md#eboundscachepolicy) ignores this; `StaticSnapshot` doesn't touch the cache after OnInitialize.

---

#### bLastTickWasUnresolved { #blasttickwasunresolved }

```cpp
bool bLastTickWasUnresolved = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:207

---

#### LastUnresolvedTargetCount { #lastunresolvedtargetcount }

```cpp
int32 LastUnresolvedTargetCount = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:208

---

#### bHasLastPrimaryOutputPose { #bhaslastprimaryoutputpose }

```cpp
bool bHasLastPrimaryOutputPose = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:241

True iff `LastPrimaryOutputPose` carries a valid prior solve. False = next tick performs a hard solve and seeds the cache.

---

#### LastPrimaryOutputPosition { #lastprimaryoutputposition }

```cpp
FVector LastPrimaryOutputPosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:248

Position + rotation produced by the most recent successful primary solve. Read by the next tick to project Aim/Placement anchors when the corresponding zones are enabled. Only Position + Rotation are cached because the Solver re-derives FOV / Focus from the current frame's context regardless.

---

#### LastPrimaryOutputRotation { #lastprimaryoutputrotation }

```cpp
FRotator LastPrimaryOutputRotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:249

---

#### LastPrimaryDistance { #lastprimarydistance }

```cpp
float LastPrimaryDistance = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:256

Last frame's effective `Placement.Distance` (post-damping + post-clamp) for the primary shot. `< 0` means no prior. Solver skips Distance damping on the next tick and uses the authored value. Cached together with the pose because both share the same activation / Section-boundary lifecycle.

---

#### LastPrimaryFOV { #lastprimaryfov }

```cpp
float LastPrimaryFOV = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:262

Last frame's effective FOV / Roll for the primary shot. Sentinel semantics match `FShotPriorPose::LastFOV` / `LastRoll`: `LastPrimaryFOV < 0` means no prior; `LastPrimaryRoll == FLT_MAX` means no prior. Solver skips the corresponding damping on the next tick when the prior is absent.

---

#### LastPrimaryRoll { #lastprimaryroll }

```cpp
float LastPrimaryRoll = TNumericLimits<float>::Max()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:263

---

#### bHasLastSecondaryOutputPose { #bhaslastsecondaryoutputpose }

```cpp
bool bHasLastSecondaryOutputPose = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:268

Same as primary, but for the secondary (incoming) shot. Cleared whenever [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer) transitions out of the secondary-active state.

---

#### LastSecondaryOutputPosition { #lastsecondaryoutputposition }

```cpp
FVector LastSecondaryOutputPosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:269

---

#### LastSecondaryOutputRotation { #lastsecondaryoutputrotation }

```cpp
FRotator LastSecondaryOutputRotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:270

---

#### LastSecondaryDistance { #lastsecondarydistance }

```cpp
float LastSecondaryDistance = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:271

---

#### LastSecondaryFOV { #lastsecondaryfov }

```cpp
float LastSecondaryFOV = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:272

---

#### LastSecondaryRoll { #lastsecondaryroll }

```cpp
float LastSecondaryRoll = TNumericLimits<float>::Max()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:273

---

#### bHasSecondaryShot { #bhassecondaryshot }

```cpp
bool bHasSecondaryShot = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:287

True iff a secondary (incoming) Shot is currently active for blend. When false Shot is the sole solver input.

---

#### SecondaryShot { #secondaryshot }

```cpp
FComposableCameraShot SecondaryShot
```

Type: [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:293

Secondary Shot. Optional incoming composition for a two-Shot blend. Only consumed when `bHasSecondaryShot` is true and `ActiveBlendTransition` is non-null.

---

#### ActiveBlendTransition { #activeblendtransition }

```cpp
TObjectPtr< UComposableCameraTransitionDataAsset > ActiveBlendTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:300

Resolved EnterTransition asset for the active two-Shot blend. Set by [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer). Null indicates hard cut: the node treats this as "secondary Shot is unused" and runs only the primary solver path.

---

#### ActiveBlendAlpha { #activeblendalpha }

```cpp
float ActiveBlendAlpha = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:304

Secondary's contribution weight in [0, 1] for the active blend. 0 = primary fully dominant; 1 = secondary fully dominant.

---

#### ExternalAspectRatioOverride { #externalaspectratiooverride }

```cpp
float ExternalAspectRatioOverride = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:311

Push-from-LSComponent override for the solver's `ViewportAspectRatio`. Honors CineCam's `bConstrainAspectRatio` (filmback-derived) vs unconstrained (live viewport size, including editor scrub via the [`FGetActiveEditorViewport`](../structs/FGetActiveEditorViewport.md#fgetactiveeditorviewport) hook). 0 = no override, fall back to `GetEffectiveViewportAspectRatio(OwningPlayerCameraManager)`.
