
# UComposableCameraRotationConstraints { #ucomposablecamerarotationconstraints }

```cpp
#include <ComposableCameraRotationConstraints.h>
```

```cpp
class UComposableCameraRotationConstraints
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:37

> **Inherits:** [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase)

Node for constraining rotation's yaw or pitch. <br/>
 @ InputParameter bConstrainYaw: Whether to enable yaw constraint. <br/>
 @ InputParameter ConstrainYawType: Constrain yaw type, choose between WorldSpace, ActorSpace and VectorSpace. <br/>
 @ InputParameter ActorForYawConstrain: Reference actor when ActorSpace is used. Its transform will be used as the reference frame. <br/>
 @ InputParameter VectorForYawConstrain: Reference vector when VectorSpace is used. It will serve as the forward vector of the reference frame. <br/>
 @ InputParameter YawRange: Yaw range in the reference frame. Use the world space, actor space or vector space as the reference frame. <br/>
 @ InputParameter bConstrainPitch: Whether to enable pitch constraint. <br/>
 @ InputParameter ConstrainPitchType: Constrain pitch type, choose between WorldSpace, ActorSpace and VectorSpace. <br/>
 @ InputParameter ActorForPitchConstrain: Reference actor when ActorSpace is used. Its transform will be used as the reference frame. <br/>
 @ InputParameter VectorForPitchConstrain: Reference vector when VectorSpace is used. It will serve as the forward vector of the reference frame. <br/>
 @ InputParameter PitchRange: Pitch range in the reference frame. Use the world space, actor space or vector space as the reference frame.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`bConstrainYaw`](#bconstrainyaw) | `variable` | Declared here |
| [`ConstrainYawType`](#constrainyawtype) | `variable` | Declared here |
| [`ActorForYawConstrainSource`](#actorforyawconstrainsource) | `variable` | Declared here |
| [`ActorForYawConstrain`](#actorforyawconstrain) | `variable` | Declared here |
| [`VectorForYawConstrain`](#vectorforyawconstrain) | `variable` | Declared here |
| [`YawRange`](#yawrange-1) | `variable` | Declared here |
| [`bConstrainPitch`](#bconstrainpitch) | `variable` | Declared here |
| [`ConstrainPitchType`](#constrainpitchtype) | `variable` | Declared here |
| [`ActorForPitchConstrainSource`](#actorforpitchconstrainsource) | `variable` | Declared here |
| [`ActorForPitchConstrain`](#actorforpitchconstrain) | `variable` | Declared here |
| [`VectorForPitchConstrain`](#vectorforpitchconstrain) | `variable` | Declared here |
| [`PitchRange`](#pitchrange-2) | `variable` | Declared here |
| [`UComposableCameraRotationConstraints`](#ucomposablecamerarotationconstraints-1) | `function` | Declared here |
| [`OnTickNode_Implementation`](#onticknode_implementation-46) | `function` | Declared here |
| [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-47) | `function` | Declared here |
| [`FindTargetYawInRange`](#findtargetyawinrange) | `function` | Declared here |
| [`FindTargetPitchInRange`](#findtargetpitchinrange) | `function` | Declared here |
| [`FLegacyUObjectCameraNodeEvaluator`](UComposableCameraCameraNodeBase.md#flegacyuobjectcameranodeevaluator) | `friend` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`PaletteCategory`](UComposableCameraCameraNodeBase.md#palettecategory) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bIsMuted`](UComposableCameraCameraNodeBase.md#bismuted) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DebugPoseBeforeTick`](UComposableCameraCameraNodeBase.md#debugposebeforetick-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DebugPoseAfterTick`](UComposableCameraCameraNodeBase.md#debugposeaftertick-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bDebugWasTickedThisFrame`](UComposableCameraCameraNodeBase.md#bdebugwastickedthisframe-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`PostInitProperties`](UComposableCameraCameraNodeBase.md#postinitproperties) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetWorld`](UComposableCameraCameraNodeBase.md#getworld-3) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`UsesBlueprintNodeEvaluator`](UComposableCameraCameraNodeBase.md#usesblueprintnodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`HasNativeNodeEvaluator`](UComposableCameraCameraNodeBase.md#hasnativenodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetNodeEvaluatorSizeInfo`](UComposableCameraCameraNodeBase.md#getnodeevaluatorsizeinfo) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`BuildNodeEvaluator`](UComposableCameraCameraNodeBase.md#buildnodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`Initialize`](UComposableCameraCameraNodeBase.md#initialize-5) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`InitializeForEvaluator`](UComposableCameraCameraNodeBase.md#initializeforevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`TickNode`](UComposableCameraCameraNodeBase.md#ticknode) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`WantsPreTick`](UComposableCameraCameraNodeBase.md#wantspretick) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`WantsPostTick`](UComposableCameraCameraNodeBase.md#wantsposttick) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnEvaluationStopped`](UComposableCameraCameraNodeBase.md#onevaluationstopped-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnTeardown`](UComposableCameraCameraNodeBase.md#onteardown-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningCameraTag`](UComposableCameraCameraNodeBase.md#getowningcameratag) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningCameraTags`](UComposableCameraCameraNodeBase.md#getowningcameratags-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningCamera`](UComposableCameraCameraNodeBase.md#getowningcamera-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetEvaluatedCameraPose`](UComposableCameraCameraNodeBase.md#getevaluatedcamerapose-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetEvaluatedCameraPosePosition`](UComposableCameraCameraNodeBase.md#setevaluatedcameraposeposition-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetEvaluatedInitialRotation`](UComposableCameraCameraNodeBase.md#setevaluatedinitialrotation-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetLastTickFramingFailed`](UComposableCameraCameraNodeBase.md#setlasttickframingfailed-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetEvaluationContextOwner`](UComposableCameraCameraNodeBase.md#getevaluationcontextowner-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetLensViewConfig`](UComposableCameraCameraNodeBase.md#getlensviewconfig-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetLensViewConfig`](UComposableCameraCameraNodeBase.md#setlensviewconfig-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningPlayerCameraManager`](UComposableCameraCameraNodeBase.md#getowningplayercameramanager-3) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetLevelSequenceCompatibility`](UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetLevelSequenceCompatibility_Implementation`](UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility_implementation-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPatchCompatibility`](UComposableCameraCameraNodeBase.md#getpatchcompatibility) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPatchCompatibility_Implementation`](UComposableCameraCameraNodeBase.md#getpatchcompatibility_implementation-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPinDeclarations`](UComposableCameraCameraNodeBase.md#getpindeclarations) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetPinDeclarations_Implementation`](UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetRuntimeDataBlock`](UComposableCameraCameraNodeBase.md#setruntimedatablock) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetRuntimeDataBlock`](UComposableCameraCameraNodeBase.md#getruntimedatablock) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetRuntimeNodeIndex`](UComposableCameraCameraNodeBase.md#getruntimenodeindex-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOwningEvaluator`](UComposableCameraCameraNodeBase.md#getowningevaluator-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearCompiledPinSlices`](UComposableCameraCameraNodeBase.md#clearcompiledpinslices) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`HasCompiledPinSlices`](UComposableCameraCameraNodeBase.md#hascompiledpinslices) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`BindContextForModifierScratch`](UComposableCameraCameraNodeBase.md#bindcontextformodifierscratch) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearEvaluatorContext`](UComposableCameraCameraNodeBase.md#clearevaluatorcontext) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearContextForModifierScratch`](UComposableCameraCameraNodeBase.md#clearcontextformodifierscratch) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RevalidateInPlaceModifierOverrides`](UComposableCameraCameraNodeBase.md#revalidateinplacemodifieroverrides) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GatherAllPinDeclarations`](UComposableCameraCameraNodeBase.md#gatherallpindeclarations) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ResolveAllInputPins`](UComposableCameraCameraNodeBase.md#resolveallinputpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ApplyCustomModifierWithPinOwnership`](UComposableCameraCameraNodeBase.md#applycustommodifierwithpinownership) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RegisterModifierOverrideFieldOffset`](UComposableCameraCameraNodeBase.md#registermodifieroverridefieldoffset) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`HasModifierOverrideFieldOffset`](UComposableCameraCameraNodeBase.md#hasmodifieroverridefieldoffset) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ClearModifierOverrideFieldOffsets`](UComposableCameraCameraNodeBase.md#clearmodifieroverridefieldoffsets) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RegisterInPlaceModifierOverride`](UComposableCameraCameraNodeBase.md#registerinplacemodifieroverride) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`UnregisterInPlaceModifierOverride`](UComposableCameraCameraNodeBase.md#unregisterinplacemodifieroverride) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`FindInputPinForModifierProperty`](UComposableCameraCameraNodeBase.md#findinputpinformodifierproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`TryCopyUnderlyingInputPinToProperty`](UComposableCameraCameraNodeBase.md#trycopyunderlyinginputpintoproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SupportsInPlaceModifierProperty`](UComposableCameraCameraNodeBase.md#supportsinplacemodifierproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`NotifyModifierPropertyChanged`](UComposableCameraCameraNodeBase.md#notifymodifierpropertychanged-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetOrBuildPinBindings`](UComposableCameraCameraNodeBase.md#getorbuildpinbindings) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetCompiledPinSlices`](UComposableCameraCameraNodeBase.md#setcompiledpinslices) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValue`](UComposableCameraCameraNodeBase.md#getinputpinvalue) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`TryResolveUnderlyingInputPin`](UComposableCameraCameraNodeBase.md#tryresolveunderlyinginputpin) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValue`](UComposableCameraCameraNodeBase.md#setoutputpinvalue) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariable`](UComposableCameraCameraNodeBase.md#getinternalvariable) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariable`](UComposableCameraCameraNodeBase.md#setinternalvariable) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueBool`](UComposableCameraCameraNodeBase.md#getinputpinvaluebool) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueInt32`](UComposableCameraCameraNodeBase.md#getinputpinvalueint32) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueFloat`](UComposableCameraCameraNodeBase.md#getinputpinvaluefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueDouble`](UComposableCameraCameraNodeBase.md#getinputpinvaluedouble) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueVector`](UComposableCameraCameraNodeBase.md#getinputpinvaluevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueRotator`](UComposableCameraCameraNodeBase.md#getinputpinvaluerotator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueTransform`](UComposableCameraCameraNodeBase.md#getinputpinvaluetransform) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueActor`](UComposableCameraCameraNodeBase.md#getinputpinvalueactor) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueName`](UComposableCameraCameraNodeBase.md#getinputpinvaluename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInputPinValueEnum`](UComposableCameraCameraNodeBase.md#getinputpinvalueenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueBool`](UComposableCameraCameraNodeBase.md#setoutputpinvaluebool) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueInt32`](UComposableCameraCameraNodeBase.md#setoutputpinvalueint32) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueFloat`](UComposableCameraCameraNodeBase.md#setoutputpinvaluefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueDouble`](UComposableCameraCameraNodeBase.md#setoutputpinvaluedouble) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueVector`](UComposableCameraCameraNodeBase.md#setoutputpinvaluevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueRotator`](UComposableCameraCameraNodeBase.md#setoutputpinvaluerotator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueTransform`](UComposableCameraCameraNodeBase.md#setoutputpinvaluetransform) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueActor`](UComposableCameraCameraNodeBase.md#setoutputpinvalueactor) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueName`](UComposableCameraCameraNodeBase.md#setoutputpinvaluename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetOutputPinValueEnum`](UComposableCameraCameraNodeBase.md#setoutputpinvalueenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableFloat`](UComposableCameraCameraNodeBase.md#getinternalvariablefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableVector`](UComposableCameraCameraNodeBase.md#getinternalvariablevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableName`](UComposableCameraCameraNodeBase.md#getinternalvariablename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`GetInternalVariableEnum`](UComposableCameraCameraNodeBase.md#getinternalvariableenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function-2) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableFloat`](UComposableCameraCameraNodeBase.md#setinternalvariablefloat) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableVector`](UComposableCameraCameraNodeBase.md#setinternalvariablevector) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableName`](UComposableCameraCameraNodeBase.md#setinternalvariablename) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`SetInternalVariableEnum`](UComposableCameraCameraNodeBase.md#setinternalvariableenum) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function-3) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnPreTick`](UComposableCameraCameraNodeBase.md#onpretick-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnPostTick`](UComposableCameraCameraNodeBase.md#onposttick-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DrawNodeDebug`](UComposableCameraCameraNodeBase.md#drawnodedebug-4) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DrawNodeDebug2D`](UComposableCameraCameraNodeBase.md#drawnodedebug2d) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AddReferencedObjects`](UComposableCameraCameraNodeBase.md#addreferencedobjects-7) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ComputeStructChainLayoutHash`](UComposableCameraCameraNodeBase.md#computestructchainlayouthash) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ComputeClassChainLayoutHash`](UComposableCameraCameraNodeBase.md#computeclasschainlayouthash) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OwningCamera`](UComposableCameraCameraNodeBase.md#owningcamera) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OwningEvaluator`](UComposableCameraCameraNodeBase.md#owningevaluator-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OwningPlayerCameraManager`](UComposableCameraCameraNodeBase.md#owningplayercameramanager) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RuntimeDataBlock`](UComposableCameraCameraNodeBase.md#runtimedatablock) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`RuntimeNodeIndex`](UComposableCameraCameraNodeBase.md#runtimenodeindex-2) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ShouldAutoResolveInputPins`](UComposableCameraCameraNodeBase.md#shouldautoresolveinputpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnModifierPropertyChanged`](UComposableCameraCameraNodeBase.md#onmodifierpropertychanged-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`EnsureStandaloneNodeEvaluator`](UComposableCameraCameraNodeBase.md#ensurestandalonenodeevaluator) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnInitialize`](UComposableCameraCameraNodeBase.md#oninitialize-1) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnInitialize_Implementation`](UComposableCameraCameraNodeBase.md#oninitialize_implementation-5) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnFirstTickNode`](UComposableCameraCameraNodeBase.md#onfirstticknode) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnFirstTickNode_Implementation`](UComposableCameraCameraNodeBase.md#onfirstticknode_implementation) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnTickNode`](UComposableCameraCameraNodeBase.md#onticknode) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`OnTickNode_Implementation`](UComposableCameraCameraNodeBase.md#onticknode_implementation-15) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasHadFirstTick`](UComposableCameraCameraNodeBase.md#bhashadfirsttick-1) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasInitializedLegacyUObject`](UComposableCameraCameraNodeBase.md#bhasinitializedlegacyuobject) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasBlueprintInitOverride`](UComposableCameraCameraNodeBase.md#bhasblueprintinitoverride) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasBlueprintFirstTickOverride`](UComposableCameraCameraNodeBase.md#bhasblueprintfirsttickoverride) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasBlueprintTickOverride`](UComposableCameraCameraNodeBase.md#bhasblueprinttickoverride) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`StandaloneEvaluatorStorage`](UComposableCameraCameraNodeBase.md#standaloneevaluatorstorage) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`StandaloneNodeEvaluator`](UComposableCameraCameraNodeBase.md#standalonenodeevaluator) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ModifierOverrideFieldOffsets`](UComposableCameraCameraNodeBase.md#modifieroverridefieldoffsets) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`InPlaceModifierPinOverrides`](UComposableCameraCameraNodeBase.md#inplacemodifierpinoverrides) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CachedActiveSubobjectPinBindings`](UComposableCameraCameraNodeBase.md#cachedactivesubobjectpinbindings) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CompiledPinLayoutOwner`](UComposableCameraCameraNodeBase.md#compiledpinlayoutowner) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CompiledPinCopyOps`](UComposableCameraCameraNodeBase.md#compiledpincopyops) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CompiledOutputPins`](UComposableCameraCameraNodeBase.md#compiledoutputpins) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`bHasCompiledPinSlices`](UComposableCameraCameraNodeBase.md#bhascompiledpinslices) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CachedNativePinBindings`](UComposableCameraCameraNodeBase.md#cachednativepinbindings) | `variable` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`CacheBlueprintDispatchFlags`](UComposableCameraCameraNodeBase.md#cacheblueprintdispatchflags) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AutoDeclareBlueprintPropertyPins`](UComposableCameraCameraNodeBase.md#autodeclareblueprintpropertypins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AutoDeclareSubobjectPins`](UComposableCameraCameraNodeBase.md#autodeclaresubobjectpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`DeclareSubobjectPins`](UComposableCameraCameraNodeBase.md#declaresubobjectpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`AutoApplySubobjectPinValues`](UComposableCameraCameraNodeBase.md#autoapplysubobjectpinvalues) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ApplySubobjectPinValues`](UComposableCameraCameraNodeBase.md#applysubobjectpinvalues) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ApplySubobjectPinValuesAndCache`](UComposableCameraCameraNodeBase.md#applysubobjectpinvaluesandcache) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ResolveCachedSubobjectPins`](UComposableCameraCameraNodeBase.md#resolvecachedsubobjectpins) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`StepBPEnumThunkInput`](UComposableCameraCameraNodeBase.md#stepbpenumthunkinput) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`ReadBPEnumPropertyAsInt64`](UComposableCameraCameraNodeBase.md#readbpenumpropertyasint64) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |
| [`WriteEnumInt64ToBPProperty`](UComposableCameraCameraNodeBase.md#writeenumint64tobpproperty) | `function` | Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) |

### Inherited from [`UComposableCameraCameraNodeBase`](UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase)

| Kind | Name | Description |
|------|------|-------------|
| `friend` | [`FLegacyUObjectCameraNodeEvaluator`](UComposableCameraCameraNodeBase.md#flegacyuobjectcameranodeevaluator)  |  |
| `variable` | [`PaletteCategory`](UComposableCameraCameraNodeBase.md#palettecategory)  | Palette category in the camera-editor "Add Node" context menu. The schema reads this off the CDO and nests it under the existing "Camera Nodes" / "Compute Nodes" root via UE's "\|"-separated category path, so a value of "Rotation" surfaces as Camera Nodes->Rotation. C++ nodes set this in their constructor; Blueprint nodes (subclasses of [UComposableCameraBlueprintCameraNode](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode)) set it in Class Defaults. Default "Misc" is intentional. Unset nodes still appear, but they cluster in one bucket so the author notices and assigns a real category. Stored as FName for POD comparison and pool reuse; mapped to FText at palette-build time via FText::FromName. |
| `variable` | [`bIsMuted`](UComposableCameraCameraNodeBase.md#bismuted)  | When true, this node is bypassed (muted) during evaluation; upstream pose passes through unchanged. |
| `variable` | [`DebugPoseBeforeTick`](UComposableCameraCameraNodeBase.md#debugposebeforetick-1)  | Snapshot of the camera pose captured immediately before and after this node's TickNode completed. Written by TickNode's debug wrapper; read by the runtime debug panel / dump commands and the editor's debug ticker. Zero-cost in shipping builds (compiled out). |
| `variable` | [`DebugPoseAfterTick`](UComposableCameraCameraNodeBase.md#debugposeaftertick-1)  |  |
| `variable` | [`bDebugWasTickedThisFrame`](UComposableCameraCameraNodeBase.md#bdebugwastickedthisframe-1)  | Set to true each frame this node is ticked, cleared at the start of TickCamera so debug surfaces can distinguish active vs. skipped nodes. |
| `function` | [`PostInitProperties`](UComposableCameraCameraNodeBase.md#postinitproperties) `virtual` `override` |  |
| `function` | [`GetWorld`](UComposableCameraCameraNodeBase.md#getworld-3) `virtual` `const` `override` |  |
| `function` | [`UsesBlueprintNodeEvaluator`](UComposableCameraCameraNodeBase.md#usesblueprintnodeevaluator) `const` `inline` | True when this node instance is a Blueprint subclass overriding lifecycle hooks and therefore requires [FLegacyUObjectCameraNodeEvaluator](../structs/FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1). |
| `function` | [`HasNativeNodeEvaluator`](UComposableCameraCameraNodeBase.md#hasnativenodeevaluator) `virtual` `const` `inline` | Overridden to true on native C++ node classes migrated to [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator). |
| `function` | [`GetNodeEvaluatorSizeInfo`](UComposableCameraCameraNodeBase.md#getnodeevaluatorsizeinfo) `virtual` `const` | Byte size and alignment required to construct this node's [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) in Arena storage. |
| `function` | [`BuildNodeEvaluator`](UComposableCameraCameraNodeBase.md#buildnodeevaluator) `virtual` `const` | Construct this node's runtime evaluator inside Builder.Storage (zero UObject duplication for native C++ nodes). |
| `function` | [`Initialize`](UComposableCameraCameraNodeBase.md#initialize-5)  |  |
| `function` | [`InitializeForEvaluator`](UComposableCameraCameraNodeBase.md#initializeforevaluator)  |  |
| `function` | [`TickNode`](UComposableCameraCameraNodeBase.md#ticknode)  |  |
| `function` | [`WantsPreTick`](UComposableCameraCameraNodeBase.md#wantspretick) `virtual` `const` `inline` | Capability flags gating per-camera OnPreTick / OnPostTick multicast binding. Override to return true on C++ nodes that implement OnPreTick / OnPostTick. |
| `function` | [`WantsPostTick`](UComposableCameraCameraNodeBase.md#wantsposttick) `virtual` `const` `inline` |  |
| `function` | [`OnEvaluationStopped`](UComposableCameraCameraNodeBase.md#onevaluationstopped-1) `virtual` | Release reversible world effects when this camera stops evaluating or ends play. Must be idempotent; resuming evaluation reuses node state. |
| `function` | [`OnTeardown`](UComposableCameraCameraNodeBase.md#onteardown-1) `virtual` | Permanent teardown hook for the node when its evaluator is released. Destroy node-owned helper actors during teardown outside garbage collection. |
| `function` | [`GetOwningCameraTag`](UComposableCameraCameraNodeBase.md#getowningcameratag) `const` |  |
| `function` | [`GetOwningCameraTags`](UComposableCameraCameraNodeBase.md#getowningcameratags-1) `const` |  |
| `function` | [`GetOwningCamera`](UComposableCameraCameraNodeBase.md#getowningcamera-1) `const` `inline` |  |
| `function` | [`GetEvaluatedCameraPose`](UComposableCameraCameraNodeBase.md#getevaluatedcamerapose-1) `const` | Unified pose, framing, owner, and lens-config accessors backed by [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator). |
| `function` | [`SetEvaluatedCameraPosePosition`](UComposableCameraCameraNodeBase.md#setevaluatedcameraposeposition-1)  |  |
| `function` | [`SetEvaluatedInitialRotation`](UComposableCameraCameraNodeBase.md#setevaluatedinitialrotation-1)  |  |
| `function` | [`SetLastTickFramingFailed`](UComposableCameraCameraNodeBase.md#setlasttickframingfailed-1)  |  |
| `function` | [`GetEvaluationContextOwner`](UComposableCameraCameraNodeBase.md#getevaluationcontextowner-1) `const` |  |
| `function` | [`GetLensViewConfig`](UComposableCameraCameraNodeBase.md#getlensviewconfig-1) `const` |  |
| `function` | [`SetLensViewConfig`](UComposableCameraCameraNodeBase.md#setlensviewconfig-1)  |  |
| `function` | [`GetOwningPlayerCameraManager`](UComposableCameraCameraNodeBase.md#getowningplayercameramanager-3) `const` `inline` |  |
| `function` | [`GetLevelSequenceCompatibility`](UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility) `const` | Declare how this node behaves when evaluated without a PCM (Level Sequence path). Default: Compatible. Override on nodes that need the viewport / player controller / HUD, or that spawn new cameras through the PCM. See the enum comment. |
| `function` | [`GetLevelSequenceCompatibility_Implementation`](UComposableCameraCameraNodeBase.md#getlevelsequencecompatibility_implementation-1) `virtual` `const` `inline` |  |
| `function` | [`GetPatchCompatibility`](UComposableCameraCameraNodeBase.md#getpatchcompatibility) `const` | Declare how this node behaves when placed in a Camera Patch graph (PatchSystemProposal Section 11). Default: Compatible. Override on nodes that synthesize pose from scratch (Incompatible) or have surprising semantics when reading from an upstream pose (CompatibleWithCaveat). |
| `function` | [`GetPatchCompatibility_Implementation`](UComposableCameraCameraNodeBase.md#getpatchcompatibility_implementation-1) `virtual` `const` `inline` |  |
| `function` | [`GetPinDeclarations`](UComposableCameraCameraNodeBase.md#getpindeclarations) `const` | Declare this node's input and output data pins. Override in subclasses to define pins. The editor reads these to generate visual pins, and the runtime uses them to allocate the RuntimeDataBlock. |
| `function` | [`GetPinDeclarations_Implementation`](UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15) `virtual` `const` `inline` |  |
| `function` | [`SetRuntimeDataBlock`](UComposableCameraCameraNodeBase.md#setruntimedatablock) `inline` | Set the runtime data block for this node. Called during camera instantiation from type assets. |
| `function` | [`GetRuntimeDataBlock`](UComposableCameraCameraNodeBase.md#getruntimedatablock) `const` `inline` |  |
| `function` | [`GetRuntimeNodeIndex`](UComposableCameraCameraNodeBase.md#getruntimenodeindex-1) `const` `inline` |  |
| `function` | [`GetOwningEvaluator`](UComposableCameraCameraNodeBase.md#getowningevaluator-1) `const` `inline` |  |
| `function` | [`ClearCompiledPinSlices`](UComposableCameraCameraNodeBase.md#clearcompiledpinslices) `inline` |  |
| `function` | [`HasCompiledPinSlices`](UComposableCameraCameraNodeBase.md#hascompiledpinslices) `const` `inline` |  |
| `function` | [`BindContextForModifierScratch`](UComposableCameraCameraNodeBase.md#bindcontextformodifierscratch) `inline` | Bind evaluator/camera/PCM/DataBlock context onto a transient scratch node without running [OnInitialize()](UComposableCameraCameraNodeBase.md#oninitialize-1). |
| `function` | [`ClearEvaluatorContext`](UComposableCameraCameraNodeBase.md#clearevaluatorcontext) `inline` | A retained Blueprint node can outlive the evaluator and its runtime data block. |
| `function` | [`ClearContextForModifierScratch`](UComposableCameraCameraNodeBase.md#clearcontextformodifierscratch) `inline` |  |
| `function` | [`RevalidateInPlaceModifierOverrides`](UComposableCameraCameraNodeBase.md#revalidateinplacemodifieroverrides)  | Re-resolve cached raw FProperty* entries in InPlaceModifierPinOverrides after a class layout change. |
| `function` | [`GatherAllPinDeclarations`](UComposableCameraCameraNodeBase.md#gatherallpindeclarations) `const` | Gather ALL pin declarations: calls [GetPinDeclarations()](UComposableCameraCameraNodeBase.md#getpindeclarations) (the virtual chain), then auto-appends pins for every Instanced subobject UPROPERTY on this node. |
| `function` | [`ResolveAllInputPins`](UComposableCameraCameraNodeBase.md#resolveallinputpins)  | Re-resolve every declared top-level input pin into its matching UPROPERTY field on this node. Called automatically by [TickNode()](UComposableCameraCameraNodeBase.md#ticknode) before [OnTickNode()](UComposableCameraCameraNodeBase.md#onticknode) when [ShouldAutoResolveInputPins()](UComposableCameraCameraNodeBase.md#shouldautoresolveinputpins) returns true. |
| `function` | [`ApplyCustomModifierWithPinOwnership`](UComposableCameraCameraNodeBase.md#applycustommodifierwithpinownership)  | Run a one-shot Custom Modifier after initialization and retain only the non-wired pin-backed properties it actually changes. Wired inputs may still be waiting for BeginPlay compute output and stay live. Called at camera activation, never from the evaluation hot path. |
| `function` | [`RegisterModifierOverrideFieldOffset`](UComposableCameraCameraNodeBase.md#registermodifieroverridefieldoffset)  | Marks one top-level property as a PCM modifier override. Matching input pins no longer write this field during initialization or tick, so the modifier remains higher priority than authored wires and parameters. Called only while a camera is constructed / reactivated. |
| `function` | [`HasModifierOverrideFieldOffset`](UComposableCameraCameraNodeBase.md#hasmodifieroverridefieldoffset) `const` | Returns true when a PCM modifier already owns this field for this camera instance. |
| `function` | [`ClearModifierOverrideFieldOffsets`](UComposableCameraCameraNodeBase.md#clearmodifieroverridefieldoffsets) `inline` | Clear one-shot and in-place modifier ownership records when resetting node properties back to template defaults. |
| `function` | [`RegisterInPlaceModifierOverride`](UComposableCameraCameraNodeBase.md#registerinplacemodifieroverride)  | Register a modifier override with both property and pin identity. In-place values and changed one-shot Custom fields use the same lookup so explicit GetInputPinValue calls honor their ownership. |
| `function` | [`UnregisterInPlaceModifierOverride`](UComposableCameraCameraNodeBase.md#unregisterinplacemodifieroverride)  | Release an in-place override so the live lower pin layer is visible again. |
| `function` | [`FindInputPinForModifierProperty`](UComposableCameraCameraNodeBase.md#findinputpinformodifierproperty) `const` | Event-time lookup used while a Modifier binding plan is built. Returns the exact top-level input pin whose name matches Property. |
| `function` | [`TryCopyUnderlyingInputPinToProperty`](UComposableCameraCameraNodeBase.md#trycopyunderlyinginputpintoproperty) `const` | Copy the lower RuntimeDataBlock value into Property on Destination. Modifier state uses this for discrete values and live exit targets. |
| `function` | [`SupportsInPlaceModifierProperty`](UComposableCameraCameraNodeBase.md#supportsinplacemodifierproperty) `virtual` `const` `inline` | Non-pin properties are rejected by default. A node can opt a specific live-read or reconfigurable property into in-place Modifier ownership. Called only when building a binding plan, never per frame. |
| `function` | [`NotifyModifierPropertyChanged`](UComposableCameraCameraNodeBase.md#notifymodifierpropertychanged-1) `inline` | Notify a node after an in-place value write. Default: live-read property, no cache work. |
| `function` | [`GetOrBuildPinBindings`](UComposableCameraCameraNodeBase.md#getorbuildpinbindings) `const` | Get or lazily build the pin binding table for this node's concrete UClass. Editor lookups validate every class's field-layout serial in the inheritance chain. The returned owner keeps a table alive across cache replacement; it does not keep reflected fields alive across Blueprint compilation. Consumers must finish before recompiling. UObject evaluation/compilation remains game-thread-only. |
| `function` | [`SetCompiledPinSlices`](UComposableCameraCameraNodeBase.md#setcompiledpinslices)  |  |
| `function` | [`GetInputPinValue`](UComposableCameraCameraNodeBase.md#getinputpinvalue) `const` | Read PIE trial -> Modifier -> wired -> exposed -> default. |
| `function` | [`TryResolveUnderlyingInputPin`](UComposableCameraCameraNodeBase.md#tryresolveunderlyinginputpin) `const` `inline` | Read only the lower pin layer, ignoring active in-place Modifier ownership. |
| `function` | [`SetOutputPinValue`](UComposableCameraCameraNodeBase.md#setoutputpinvalue)  | Write an output pin's value to the RuntimeDataBlock. |
| `function` | [`GetInternalVariable`](UComposableCameraCameraNodeBase.md#getinternalvariable) `const` | Read a camera-level internal variable. |
| `function` | [`SetInternalVariable`](UComposableCameraCameraNodeBase.md#setinternalvariable)  | Write a camera-level internal variable. |
| `function` | [`GetInputPinValueBool`](UComposableCameraCameraNodeBase.md#getinputpinvaluebool) `const` |  |
| `function` | [`GetInputPinValueInt32`](UComposableCameraCameraNodeBase.md#getinputpinvalueint32) `const` |  |
| `function` | [`GetInputPinValueFloat`](UComposableCameraCameraNodeBase.md#getinputpinvaluefloat) `const` |  |
| `function` | [`GetInputPinValueDouble`](UComposableCameraCameraNodeBase.md#getinputpinvaluedouble) `const` |  |
| `function` | [`GetInputPinValueVector`](UComposableCameraCameraNodeBase.md#getinputpinvaluevector) `const` |  |
| `function` | [`GetInputPinValueRotator`](UComposableCameraCameraNodeBase.md#getinputpinvaluerotator) `const` |  |
| `function` | [`GetInputPinValueTransform`](UComposableCameraCameraNodeBase.md#getinputpinvaluetransform) `const` |  |
| `function` | [`GetInputPinValueActor`](UComposableCameraCameraNodeBase.md#getinputpinvalueactor) `const` |  |
| `function` | [`GetInputPinValueName`](UComposableCameraCameraNodeBase.md#getinputpinvaluename) `const` |  |
| `function` | [`GetInputPinValueEnum`](UComposableCameraCameraNodeBase.md#getinputpinvalueenum) `const` | Read an enum input pin's resolved value into a wildcard enum out parameter. The runtime data block stores enum slots as a normalized int64 (see GetPinTypeSize / WriteEnumInt64ToProperty). The Blueprint-facing property bound to OutValue may be FEnumProperty (underlying numeric width may be uint8/int32/int64) or FByteProperty (always uint8). We narrow-cast the int64 into the caller's property at execution time to keep the BP thunk symmetric with SetParameterBlockValue in ComposableCameraBlueprintLibrary. |
| `function` | [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function) `inline` |  |
| `function` | [`SetOutputPinValueBool`](UComposableCameraCameraNodeBase.md#setoutputpinvaluebool)  |  |
| `function` | [`SetOutputPinValueInt32`](UComposableCameraCameraNodeBase.md#setoutputpinvalueint32)  |  |
| `function` | [`SetOutputPinValueFloat`](UComposableCameraCameraNodeBase.md#setoutputpinvaluefloat)  |  |
| `function` | [`SetOutputPinValueDouble`](UComposableCameraCameraNodeBase.md#setoutputpinvaluedouble)  |  |
| `function` | [`SetOutputPinValueVector`](UComposableCameraCameraNodeBase.md#setoutputpinvaluevector)  |  |
| `function` | [`SetOutputPinValueRotator`](UComposableCameraCameraNodeBase.md#setoutputpinvaluerotator)  |  |
| `function` | [`SetOutputPinValueTransform`](UComposableCameraCameraNodeBase.md#setoutputpinvaluetransform)  |  |
| `function` | [`SetOutputPinValueActor`](UComposableCameraCameraNodeBase.md#setoutputpinvalueactor)  |  |
| `function` | [`SetOutputPinValueName`](UComposableCameraCameraNodeBase.md#setoutputpinvaluename)  |  |
| `function` | [`SetOutputPinValueEnum`](UComposableCameraCameraNodeBase.md#setoutputpinvalueenum)  | Write a wildcard enum value to an output pin. Mirrors GetInputPinValueEnum - reads the enum from the caller's property (FEnumProperty or FByteProperty) via the numeric-property API, normalizes to int64, and stores it in the data block slot. Callers on the consumer side read it back through the same int64 channel (see ResolveAllInputPins). |
| `function` | [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function-1) `inline` |  |
| `function` | [`GetInternalVariableFloat`](UComposableCameraCameraNodeBase.md#getinternalvariablefloat) `const` |  |
| `function` | [`GetInternalVariableVector`](UComposableCameraCameraNodeBase.md#getinternalvariablevector) `const` |  |
| `function` | [`GetInternalVariableName`](UComposableCameraCameraNodeBase.md#getinternalvariablename) `const` |  |
| `function` | [`GetInternalVariableEnum`](UComposableCameraCameraNodeBase.md#getinternalvariableenum) `const` | Read an enum internal variable into a wildcard enum out parameter. Storage is a normalized int64; the thunk narrow-casts into the caller's property width. See GetInputPinValueEnum for the same pattern on the pin surface. |
| `function` | [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function-2) `inline` |  |
| `function` | [`SetInternalVariableFloat`](UComposableCameraCameraNodeBase.md#setinternalvariablefloat)  |  |
| `function` | [`SetInternalVariableVector`](UComposableCameraCameraNodeBase.md#setinternalvariablevector)  |  |
| `function` | [`SetInternalVariableName`](UComposableCameraCameraNodeBase.md#setinternalvariablename)  |  |
| `function` | [`SetInternalVariableEnum`](UComposableCameraCameraNodeBase.md#setinternalvariableenum)  | Write a wildcard enum value to an internal variable. Normalizes to int64 via the caller's FEnumProperty/FByteProperty and stores in the data block slot. The same representation every other enum consumer reads. |
| `function` | [`DECLARE_FUNCTION`](UComposableCameraCameraNodeBase.md#declare_function-3) `inline` |  |
| `function` | [`OnPreTick`](UComposableCameraCameraNodeBase.md#onpretick-1) `virtual` |  |
| `function` | [`OnPostTick`](UComposableCameraCameraNodeBase.md#onposttick-1) `virtual` |  |
| `function` | [`DrawNodeDebug`](UComposableCameraCameraNodeBase.md#drawnodedebug-4) `virtual` `const` `inline` | Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode. |
| `function` | [`DrawNodeDebug2D`](UComposableCameraCameraNodeBase.md#drawnodedebug2d) `virtual` `const` `inline` | 2D counterpart to DrawNodeDebug. Fires from a separate UDebugDrawService hook on the "Game" channel. Which means it runs during PIE-possessed play (and standalone), NOT during F8 eject (editor viewport doesn't route through the game channel). That lines up with what 2D overlays are good for: screen-space debug that the player-eye perspective answers and an external view cannot (safe-zone rectangles, projected pivot markers, HUD-space gizmos). |
| `function` | [`AddReferencedObjects`](UComposableCameraCameraNodeBase.md#addreferencedobjects-7) `static` |  |
| `function` | [`ComputeStructChainLayoutHash`](UComposableCameraCameraNodeBase.md#computestructchainlayouthash) `static` | Layout hash across a UStruct/UClass inheritance chain (pointer + FieldPathSerialNumber in editor builds). |
| `function` | [`ComputeClassChainLayoutHash`](UComposableCameraCameraNodeBase.md#computeclasschainlayouthash) `static` |  |
| `variable` | [`OwningCamera`](UComposableCameraCameraNodeBase.md#owningcamera)  |  |
| `variable` | [`OwningEvaluator`](UComposableCameraCameraNodeBase.md#owningevaluator-1)  | Non-Actor evaluator owning this node when running outside [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase). |
| `variable` | [`OwningPlayerCameraManager`](UComposableCameraCameraNodeBase.md#owningplayercameramanager)  |  |
| `variable` | [`RuntimeDataBlock`](UComposableCameraCameraNodeBase.md#runtimedatablock)  | Runtime data block for the pin system. Set when running from a camera type asset. |
| `variable` | [`RuntimeNodeIndex`](UComposableCameraCameraNodeBase.md#runtimenodeindex-2)  | This node's index in the camera type asset's NodeTemplates array. |
| `function` | [`ShouldAutoResolveInputPins`](UComposableCameraCameraNodeBase.md#shouldautoresolveinputpins) `virtual` `const` `inline` | Opt-out hook for the auto-resolve-before-tick behavior. Override and return false on nodes that manage their own pin reads (e.g. nodes whose UPROPERTYs must survive across frames or are written by external actors mid-tick). |
| `function` | [`OnModifierPropertyChanged`](UComposableCameraCameraNodeBase.md#onmodifierpropertychanged-1) `virtual` `inline` | Override when a supported Modifier property owns derived runtime caches. |
| `function` | [`EnsureStandaloneNodeEvaluator`](UComposableCameraCameraNodeBase.md#ensurestandalonenodeevaluator)  |  |
| `function` | [`OnInitialize`](UComposableCameraCameraNodeBase.md#oninitialize-1)  | Per-activation one-shot initialization. Called exactly once per camera activation, after OwningCamera / OwningPlayerCameraManager / RuntimeDataBlock have all been wired. This is the hook for caching refs, instantiating internal objects, reading exposed parameters, and seeding any per-activation state the node needs before the first Tick. |
| `function` | [`OnInitialize_Implementation`](UComposableCameraCameraNodeBase.md#oninitialize_implementation-5) `virtual` `inline` |  |
| `function` | [`OnFirstTickNode`](UComposableCameraCameraNodeBase.md#onfirstticknode)  | Called exactly once on the first TickNode after activation, immediately after [ResolveAllInputPins()](UComposableCameraCameraNodeBase.md#resolveallinputpins) and immediately before [OnTickNode()](UComposableCameraCameraNodeBase.md#onticknode). |
| `function` | [`OnFirstTickNode_Implementation`](UComposableCameraCameraNodeBase.md#onfirstticknode_implementation) `virtual` `inline` |  |
| `function` | [`OnTickNode`](UComposableCameraCameraNodeBase.md#onticknode)  | Main node logic implemented here. This node can read/write pin values and/or CameraPose. |
| `function` | [`OnTickNode_Implementation`](UComposableCameraCameraNodeBase.md#onticknode_implementation-15) `virtual` `inline` |  |
| `variable` | [`bHasHadFirstTick`](UComposableCameraCameraNodeBase.md#bhashadfirsttick-1)  | Set to true after the first TickNode call. Cleared by [Initialize()](UComposableCameraCameraNodeBase.md#initialize-5) so re-activation re-triggers OnFirstTickNode on the new first frame. |
| `variable` | [`bHasInitializedLegacyUObject`](UComposableCameraCameraNodeBase.md#bhasinitializedlegacyuobject)  | True after [OnInitialize()](UComposableCameraCameraNodeBase.md#oninitialize-1) ran for the legacy UObject tick path. Ensures native nodes falling back to the legacy path (due to legacy UObject overrides) always run [OnInitialize()](UComposableCameraCameraNodeBase.md#oninitialize-1) before their first [OnTickNode()](UComposableCameraCameraNodeBase.md#onticknode). |
| `variable` | [`bHasBlueprintInitOverride`](UComposableCameraCameraNodeBase.md#bhasblueprintinitoverride)  | Cached once at construction/init so native C++ nodes call _Implementation directly via vtable instead of UHT's per-frame FindFunctionChecked + ProcessEvent. |
| `variable` | [`bHasBlueprintFirstTickOverride`](UComposableCameraCameraNodeBase.md#bhasblueprintfirsttickoverride)  |  |
| `variable` | [`bHasBlueprintTickOverride`](UComposableCameraCameraNodeBase.md#bhasblueprinttickoverride)  |  |
| `variable` | [`StandaloneEvaluatorStorage`](UComposableCameraCameraNodeBase.md#standaloneevaluatorstorage)  | Lazy standalone evaluator allocated ONLY when unit-test / legacy C++ code calls [TickNode()](UComposableCameraCameraNodeBase.md#ticknode) directly on a standalone UObject outside [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator). Null on all TypeAsset templates. |
| `variable` | [`StandaloneNodeEvaluator`](UComposableCameraCameraNodeBase.md#standalonenodeevaluator)  |  |
| `variable` | [`ModifierOverrideFieldOffsets`](UComposableCameraCameraNodeBase.md#modifieroverridefieldoffsets)  | Field offsets protected from per-frame pin auto-resolution by the active PCM modifier. Inline storage covers normal modifier sizes without a heap allocation; populated only during camera construction. |
| `variable` | [`InPlaceModifierPinOverrides`](UComposableCameraCameraNodeBase.md#inplacemodifierpinoverrides)  | Explicit pin reader cache shared by in-place and one-shot Custom modifiers. |
| `variable` | [`CachedActiveSubobjectPinBindings`](UComposableCameraCameraNodeBase.md#cachedactivesubobjectpinbindings)  |  |
| `variable` | [`CompiledPinLayoutOwner`](UComposableCameraCameraNodeBase.md#compiledpinlayoutowner)  | Strong lifetime anchor for CompiledPinCopyOps / CompiledOutputPins views so they can never dangle if OwningEvaluator drops CompiledLayout. |
| `variable` | [`CompiledPinCopyOps`](UComposableCameraCameraNodeBase.md#compiledpincopyops)  |  |
| `variable` | [`CompiledOutputPins`](UComposableCameraCameraNodeBase.md#compiledoutputpins)  |  |
| `variable` | [`bHasCompiledPinSlices`](UComposableCameraCameraNodeBase.md#bhascompiledpinslices)  |  |
| `variable` | [`CachedNativePinBindings`](UComposableCameraCameraNodeBase.md#cachednativepinbindings)  |  |
| `function` | [`CacheBlueprintDispatchFlags`](UComposableCameraCameraNodeBase.md#cacheblueprintdispatchflags)  |  |
| `function` | [`AutoDeclareBlueprintPropertyPins`](UComposableCameraCameraNodeBase.md#autodeclareblueprintpropertypins) `const` | Auto-iterate all Instanced UPROPERTY fields and declare their child pins. |
| `function` | [`AutoDeclareSubobjectPins`](UComposableCameraCameraNodeBase.md#autodeclaresubobjectpins) `const` |  |
| `function` | [`DeclareSubobjectPins`](UComposableCameraCameraNodeBase.md#declaresubobjectpins) `const` |  |
| `function` | [`AutoApplySubobjectPinValues`](UComposableCameraCameraNodeBase.md#autoapplysubobjectpinvalues)  | Auto-iterate all Instanced UPROPERTY fields and apply resolved pin values. |
| `function` | [`ApplySubobjectPinValues`](UComposableCameraCameraNodeBase.md#applysubobjectpinvalues)  |  |
| `function` | [`ApplySubobjectPinValuesAndCache`](UComposableCameraCameraNodeBase.md#applysubobjectpinvaluesandcache)  |  |
| `function` | [`ResolveCachedSubobjectPins`](UComposableCameraCameraNodeBase.md#resolvecachedsubobjectpins)  |  |
| `function` | [`StepBPEnumThunkInput`](UComposableCameraCameraNodeBase.md#stepbpenumthunkinput) `const` | Step the wildcard `Value` argument off `Stack` safely without ever passing `nullptr` to literal-constant Kismet VM opcodes (which write unconditionally to RESULT_PARAM). |
| `function` | [`ReadBPEnumPropertyAsInt64`](UComposableCameraCameraNodeBase.md#readbpenumpropertyasint64) `const` | Shared helper used by all enum CustomThunks to normalize a Blueprint-side enum property (FEnumProperty or FByteProperty) into the data block's canonical int64 representation. Returns false if the property is not an enum-backed numeric type. |
| `function` | [`WriteEnumInt64ToBPProperty`](UComposableCameraCameraNodeBase.md#writeenumint64tobpproperty) `const` | Inverse of ReadBPEnumPropertyAsInt64: narrow-cast a normalized int64 into the caller's enum property (FEnumProperty underlying numeric width, or FByteProperty uint8). No-op on unknown kinds. Non-const because DECLARE_FUNCTION inline thunks need a matching this-pointer. The write itself is into the caller's memory, not the node. |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bConstrainYaw`](#bconstrainyaw)  |  |
| [`EComposableCameraRotationConstrainType`](../enumerations/Enumerations.md#ecomposablecamerarotationconstraintype) | [`ConstrainYawType`](#constrainyawtype)  |  |
| [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource) | [`ActorForYawConstrainSource`](#actorforyawconstrainsource)  |  |
| `TObjectPtr< AActor >` | [`ActorForYawConstrain`](#actorforyawconstrain)  |  |
| `FVector` | [`VectorForYawConstrain`](#vectorforyawconstrain)  |  |
| `FVector2D` | [`YawRange`](#yawrange-1)  |  |
| `bool` | [`bConstrainPitch`](#bconstrainpitch)  |  |
| [`EComposableCameraRotationConstrainType`](../enumerations/Enumerations.md#ecomposablecamerarotationconstraintype) | [`ConstrainPitchType`](#constrainpitchtype)  |  |
| [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource) | [`ActorForPitchConstrainSource`](#actorforpitchconstrainsource)  |  |
| `TObjectPtr< AActor >` | [`ActorForPitchConstrain`](#actorforpitchconstrain)  |  |
| `FVector` | [`VectorForPitchConstrain`](#vectorforpitchconstrain)  |  |
| `FVector2D` | [`PitchRange`](#pitchrange-2)  |  |

---

#### bConstrainYaw { #bconstrainyaw }

```cpp
bool bConstrainYaw { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:54

---

#### ConstrainYawType { #constrainyawtype }

```cpp
EComposableCameraRotationConstrainType ConstrainYawType { EComposableCameraRotationConstrainType::WorldSpace }
```

Type: [`EComposableCameraRotationConstrainType`](../enumerations/Enumerations.md#ecomposablecamerarotationconstraintype)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:58

---

#### ActorForYawConstrainSource { #actorforyawconstrainsource }

```cpp
EComposableCameraActorInputSource ActorForYawConstrainSource { EComposableCameraActorInputSource::ExplicitActor }
```

Type: [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:62

---

#### ActorForYawConstrain { #actorforyawconstrain }

```cpp
TObjectPtr< AActor > ActorForYawConstrain { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:66

---

#### VectorForYawConstrain { #vectorforyawconstrain }

```cpp
FVector VectorForYawConstrain { FVector::ForwardVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:70

---

#### YawRange { #yawrange-1 }

```cpp
FVector2D YawRange { FVector2D {-180., 180.} }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:74

---

#### bConstrainPitch { #bconstrainpitch }

```cpp
bool bConstrainPitch { true }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:78

---

#### ConstrainPitchType { #constrainpitchtype }

```cpp
EComposableCameraRotationConstrainType ConstrainPitchType { EComposableCameraRotationConstrainType::WorldSpace }
```

Type: [`EComposableCameraRotationConstrainType`](../enumerations/Enumerations.md#ecomposablecamerarotationconstraintype)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:82

---

#### ActorForPitchConstrainSource { #actorforpitchconstrainsource }

```cpp
EComposableCameraActorInputSource ActorForPitchConstrainSource { EComposableCameraActorInputSource::ExplicitActor }
```

Type: [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:86

---

#### ActorForPitchConstrain { #actorforpitchconstrain }

```cpp
TObjectPtr< AActor > ActorForPitchConstrain { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:90

---

#### VectorForPitchConstrain { #vectorforpitchconstrain }

```cpp
FVector VectorForPitchConstrain { FVector::ForwardVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:94

---

#### PitchRange { #pitchrange-2 }

```cpp
FVector2D PitchRange { FVector2D {-70., 70.} }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:98

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraRotationConstraints`](#ucomposablecamerarotationconstraints-1) `inline` |  |
| `void` | [`OnTickNode_Implementation`](#onticknode_implementation-46) `virtual` `override` |  |
| `void` | [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-47) `virtual` `const` `override` |  |

---

#### UComposableCameraRotationConstraints { #ucomposablecamerarotationconstraints-1 }

`inline`

```cpp
inline UComposableCameraRotationConstraints()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:42

---

#### OnTickNode_Implementation { #onticknode_implementation-46 }

`virtual` `override`

```cpp
virtual void OnTickNode_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:46

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnTickNode_Implementation`](UComposableCameraCameraNodeBase.md#onticknode_implementation-15)

---

#### GetPinDeclarations_Implementation { #getpindeclarations_implementation-47 }

`virtual` `const` `override`

```cpp
virtual void GetPinDeclarations_Implementation(TArray< FComposableCameraNodePinDeclaration > & OutPins) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:47

##### Reimplements

- [`UComposableCameraCameraNodeBase::GetPinDeclarations_Implementation`](UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15)

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`FindTargetYawInRange`](#findtargetyawinrange)  |  |
| `double` | [`FindTargetPitchInRange`](#findtargetpitchinrange)  |  |

---

#### FindTargetYawInRange { #findtargetyawinrange }

```cpp
double FindTargetYawInRange(double WorldCurrentYaw, double WorldPivotYaw, const FVector2D & PivotSpaceYawRange)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:101

---

#### FindTargetPitchInRange { #findtargetpitchinrange }

```cpp
double FindTargetPitchInRange(const double WorldCurrentPitch, const FVector2D & Vector2)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraRotationConstraints.h:102
