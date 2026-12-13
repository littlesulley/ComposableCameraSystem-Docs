
# UComposableCameraCollisionPushNode { #ucomposablecameracollisionpushnode }

```cpp
#include <ComposableCameraCollisionPushNode.h>
```

```cpp
class UComposableCameraCollisionPushNode
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:29

> **Inherits:** [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase)

Node for resolving collision using self-spherical collision and trace collision.<br/>
This node does two things for collision: <br/>
(1) Casts a trace (either line or sphere) from camera to the target point and resolves any occlusion in-between; <br/>
(2) Carries a sphere around the camera and only resolves occlusion when the sphere collides with objects. <br/>
The first we call it TraceCollision, and the second SelfCollision, both dealt with collision channels. <br/>

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`PivotActorSource`](#pivotactorsource-3) | `variable` | Declared here |
| [`PivotActor`](#pivotactor-3) | `variable` | Declared here |
| [`TraceCollisionChannel`](#tracecollisionchannel) | `variable` | Declared here |
| [`bTraceUseSphere`](#btraceusesphere) | `variable` | Declared here |
| [`TraceSphereRadius`](#tracesphereradius) | `variable` | Declared here |
| [`TraceOcclusionExemptionTime`](#traceocclusionexemptiontime) | `variable` | Declared here |
| [`SelfCollisionChannel`](#selfcollisionchannel) | `variable` | Declared here |
| [`SelfSphereRadius`](#selfsphereradius) | `variable` | Declared here |
| [`SelfSphereDistanceOffsetFromCenter`](#selfspheredistanceoffsetfromcenter) | `variable` | Declared here |
| [`ActorTypesToIgnore`](#actortypestoignore) | `variable` | Declared here |
| [`ExtraPushDistance`](#extrapushdistance) | `variable` | Declared here |
| [`PushInterpolator`](#pushinterpolator) | `variable` | Declared here |
| [`PullInterpolator`](#pullinterpolator) | `variable` | Declared here |
| [`PullOutDelay`](#pulloutdelay) | `variable` | Declared here |
| [`bEnableWhiskerRays`](#benablewhiskerrays) | `variable` | Declared here |
| [`WhiskerAngleDegrees`](#whiskerangledegrees) | `variable` | Declared here |
| [`WhiskerDistanceRatio`](#whiskerdistanceratio) | `variable` | Declared here |
| [`WhiskerPullInWeight`](#whiskerpullinweight) | `variable` | Declared here |
| [`CollisionCompressionAlpha`](#collisioncompressionalpha) | `variable` | Declared here |
| [`PivotZOffset`](#pivotzoffset-1) | `variable` | Declared here |
| [`bUseBoneForDetection`](#busebonefordetection-1) | `variable` | Declared here |
| [`BoneName`](#bonename-2) | `variable` | Declared here |
| [`UComposableCameraCollisionPushNode`](#ucomposablecameracollisionpushnode-1) | `function` | Declared here |
| [`WantsPreTick`](#wantspretick-1) | `function` | Declared here |
| [`OnPreTick`](#onpretick-3) | `function` | Declared here |
| [`OnInitialize_Implementation`](#oninitialize_implementation-15) | `function` | Declared here |
| [`OnTickNode_Implementation`](#onticknode_implementation-36) | `function` | Declared here |
| [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-37) | `function` | Declared here |
| [`DrawNodeDebug`](#drawnodedebug-7) | `function` | Declared here |
| [`PushInterpolator_T`](#pushinterpolator_t) | `variable` | Declared here |
| [`PullInterpolator_T`](#pullinterpolator_t) | `variable` | Declared here |
| [`SkeletalMeshComponentForPivotActor`](#skeletalmeshcomponentforpivotactor) | `variable` | Declared here |
| [`LastResolvedPivotActor`](#lastresolvedpivotactor) | `variable` | Declared here |
| [`ActorsToIgnoreWeak`](#actorstoignoreweak) | `variable` | Declared here |
| [`ResolvedActorsToIgnore`](#resolvedactorstoignore) | `variable` | Declared here |
| [`SelfHitResultsScratch`](#selfhitresultsscratch) | `variable` | Declared here |
| [`ElapsedExemptionTime`](#elapsedexemptiontime) | `variable` | Declared here |
| [`ElapsedPullOutDelay`](#elapsedpulloutdelay) | `variable` | Declared here |
| [`CurrentDistanceFromCamera`](#currentdistancefromcamera) | `variable` | Declared here |
| [`OriginalCameraPosition`](#originalcameraposition) | `variable` | Declared here |
| [`LastOutputCameraPosition`](#lastoutputcameraposition) | `variable` | Declared here |
| [`bHasOriginalCameraPosition`](#bhasoriginalcameraposition) | `variable` | Declared here |
| [`bHasWarnedMissingPivot`](#bhaswarnedmissingpivot) | `variable` | Declared here |
| [`LastTraceStart`](#lasttracestart) | `variable` | Declared here |
| [`LastTraceEnd`](#lasttraceend) | `variable` | Declared here |
| [`LastTraceHitLocation`](#lasttracehitlocation) | `variable` | Declared here |
| [`LastSelfSphereCenter`](#lastselfspherecenter) | `variable` | Declared here |
| [`bLastTraceBlocked`](#blasttraceblocked) | `variable` | Declared here |
| [`FindCollisionPoint`](#findcollisionpoint) | `function` | Declared here |
| [`ResolveArmCompression`](#resolvearmcompression) | `function` | Declared here |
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
| [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource) | [`PivotActorSource`](#pivotactorsource-3)  |  |
| `TObjectPtr< AActor >` | [`PivotActor`](#pivotactor-3)  |  |
| `TEnumAsByte< ETraceTypeQuery >` | [`TraceCollisionChannel`](#tracecollisionchannel)  |  |
| `bool` | [`bTraceUseSphere`](#btraceusesphere)  |  |
| `double` | [`TraceSphereRadius`](#tracesphereradius)  |  |
| `double` | [`TraceOcclusionExemptionTime`](#traceocclusionexemptiontime)  |  |
| `TEnumAsByte< ETraceTypeQuery >` | [`SelfCollisionChannel`](#selfcollisionchannel)  |  |
| `double` | [`SelfSphereRadius`](#selfsphereradius)  |  |
| `double` | [`SelfSphereDistanceOffsetFromCenter`](#selfspheredistanceoffsetfromcenter)  |  |
| `TArray< TSoftClassPtr< AActor > >` | [`ActorTypesToIgnore`](#actortypestoignore)  |  |
| `double` | [`ExtraPushDistance`](#extrapushdistance)  |  |
| TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) > | [`PushInterpolator`](#pushinterpolator)  |  |
| TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) > | [`PullInterpolator`](#pullinterpolator)  |  |
| `double` | [`PullOutDelay`](#pulloutdelay)  | Optional hold delay (seconds) after an obstacle clears before pulling the camera back out (prevents rapid pumping behind pillars/railings). |
| `bool` | [`bEnableWhiskerRays`](#benablewhiskerrays)  | Enable predictive side whisker rays from the pivot to soften corner snaps before the main arm trace is blocked. |
| `double` | [`WhiskerAngleDegrees`](#whiskerangledegrees)  | Horizontal yaw spread angle (degrees) of left/right predictive whisker rays around the desired camera arm. |
| `double` | [`WhiskerDistanceRatio`](#whiskerdistanceratio)  | Fraction [0.05..1.0] of desired arm length probed by side whisker rays. |
| `double` | [`WhiskerPullInWeight`](#whiskerpullinweight)  | Blend weight [0..1] determining how strongly a side whisker hit pre-compresses the camera arm. |
| `float` | [`CollisionCompressionAlpha`](#collisioncompressionalpha)  | Normalized arm compression [0..1] (0 = full desired arm length, 1 = pushed all the way to pivot). Published as an output pin each tick. |
| `double` | [`PivotZOffset`](#pivotzoffset-1)  |  |
| `bool` | [`bUseBoneForDetection`](#busebonefordetection-1)  |  |
| `FName` | [`BoneName`](#bonename-2)  |  |

---

#### PivotActorSource { #pivotactorsource-3 }

```cpp
EComposableCameraActorInputSource PivotActorSource { EComposableCameraActorInputSource::ExplicitActor }
```

Type: [`EComposableCameraActorInputSource`](../enumerations/Enumerations.md#ecomposablecameraactorinputsource)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:55

---

#### PivotActor { #pivotactor-3 }

```cpp
TObjectPtr< AActor > PivotActor
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:62

---

#### TraceCollisionChannel { #tracecollisionchannel }

```cpp
TEnumAsByte< ETraceTypeQuery > TraceCollisionChannel
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:66

---

#### bTraceUseSphere { #btraceusesphere }

```cpp
bool bTraceUseSphere { true }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:70

---

#### TraceSphereRadius { #tracesphereradius }

```cpp
double TraceSphereRadius { 12. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:74

---

#### TraceOcclusionExemptionTime { #traceocclusionexemptiontime }

```cpp
double TraceOcclusionExemptionTime { 0. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:78

---

#### SelfCollisionChannel { #selfcollisionchannel }

```cpp
TEnumAsByte< ETraceTypeQuery > SelfCollisionChannel
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:82

---

#### SelfSphereRadius { #selfsphereradius }

```cpp
double SelfSphereRadius { 12. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:86

---

#### SelfSphereDistanceOffsetFromCenter { #selfspheredistanceoffsetfromcenter }

```cpp
double SelfSphereDistanceOffsetFromCenter { 10. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:90

---

#### ActorTypesToIgnore { #actortypestoignore }

```cpp
TArray< TSoftClassPtr< AActor > > ActorTypesToIgnore
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:94

---

#### ExtraPushDistance { #extrapushdistance }

```cpp
double ExtraPushDistance { 5. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:98

---

#### PushInterpolator { #pushinterpolator }

```cpp
TObjectPtr< UComposableCameraInterpolatorBase > PushInterpolator
```

Type: TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:102

---

#### PullInterpolator { #pullinterpolator }

```cpp
TObjectPtr< UComposableCameraInterpolatorBase > PullInterpolator
```

Type: TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:106

---

#### PullOutDelay { #pulloutdelay }

```cpp
double PullOutDelay { 0.0 }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:110

Optional hold delay (seconds) after an obstacle clears before pulling the camera back out (prevents rapid pumping behind pillars/railings).

---

#### bEnableWhiskerRays { #benablewhiskerrays }

```cpp
bool bEnableWhiskerRays { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:114

Enable predictive side whisker rays from the pivot to soften corner snaps before the main arm trace is blocked.

---

#### WhiskerAngleDegrees { #whiskerangledegrees }

```cpp
double WhiskerAngleDegrees { 25.0 }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:118

Horizontal yaw spread angle (degrees) of left/right predictive whisker rays around the desired camera arm.

---

#### WhiskerDistanceRatio { #whiskerdistanceratio }

```cpp
double WhiskerDistanceRatio { 0.65 }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:122

Fraction [0.05..1.0] of desired arm length probed by side whisker rays.

---

#### WhiskerPullInWeight { #whiskerpullinweight }

```cpp
double WhiskerPullInWeight { 0.5 }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:126

Blend weight [0..1] determining how strongly a side whisker hit pre-compresses the camera arm.

---

#### CollisionCompressionAlpha { #collisioncompressionalpha }

```cpp
float CollisionCompressionAlpha { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:130

Normalized arm compression [0..1] (0 = full desired arm length, 1 = pushed all the way to pivot). Published as an output pin each tick.

---

#### PivotZOffset { #pivotzoffset-1 }

```cpp
double PivotZOffset { 50. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:134

---

#### bUseBoneForDetection { #busebonefordetection-1 }

```cpp
bool bUseBoneForDetection { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:138

---

#### BoneName { #bonename-2 }

```cpp
FName BoneName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:142

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraCollisionPushNode`](#ucomposablecameracollisionpushnode-1) `inline` |  |
| `bool` | [`WantsPreTick`](#wantspretick-1) `virtual` `const` `inline` `override` | Capability flags gating per-camera OnPreTick / OnPostTick multicast binding. Override to return true on C++ nodes that implement OnPreTick / OnPostTick. |
| `void` | [`OnPreTick`](#onpretick-3) `virtual` `override` |  |
| `void` | [`OnInitialize_Implementation`](#oninitialize_implementation-15) `virtual` `override` |  |
| `void` | [`OnTickNode_Implementation`](#onticknode_implementation-36) `virtual` `override` |  |
| `void` | [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-37) `virtual` `const` `override` |  |
| `void` | [`DrawNodeDebug`](#drawnodedebug-7) `virtual` `const` `override` | Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode. |

---

#### UComposableCameraCollisionPushNode { #ucomposablecameracollisionpushnode-1 }

`inline`

```cpp
inline UComposableCameraCollisionPushNode()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:35

---

#### WantsPreTick { #wantspretick-1 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool WantsPreTick() const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:39

Capability flags gating per-camera OnPreTick / OnPostTick multicast binding. Override to return true on C++ nodes that implement OnPreTick / OnPostTick.

##### Reimplements

- [`UComposableCameraCameraNodeBase::WantsPreTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#wantspretick)

---

#### OnPreTick { #onpretick-3 }

`virtual` `override`

```cpp
virtual void OnPreTick(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:40

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnPreTick`](../uobjects-other/UComposableCameraCameraNodeBase.md#onpretick-1)

---

#### OnInitialize_Implementation { #oninitialize_implementation-15 }

`virtual` `override`

```cpp
virtual void OnInitialize_Implementation() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:41

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnInitialize_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#oninitialize_implementation-5)

---

#### OnTickNode_Implementation { #onticknode_implementation-36 }

`virtual` `override`

```cpp
virtual void OnTickNode_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:42

##### Reimplements

- [`UComposableCameraCameraNodeBase::OnTickNode_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#onticknode_implementation-15)

---

#### GetPinDeclarations_Implementation { #getpindeclarations_implementation-37 }

`virtual` `const` `override`

```cpp
virtual void GetPinDeclarations_Implementation(TArray< FComposableCameraNodePinDeclaration > & OutPins) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:43

##### Reimplements

- [`UComposableCameraCameraNodeBase::GetPinDeclarations_Implementation`](../uobjects-other/UComposableCameraCameraNodeBase.md#getpindeclarations_implementation-15)

---

#### DrawNodeDebug { #drawnodedebug-7 }

`virtual` `const` `override`

```cpp
virtual void DrawNodeDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:46

Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode.

Access the owning camera via [`OwningCamera`](../uobjects-other/UComposableCameraCameraNodeBase.md#owningcamera) and current-frame pin values via the usual `GetInputPinValue<T>()` / member-read path. This hook fires AFTER TickNode, so pin-backed UPROPERTYs still hold the resolved values from the most recent evaluation.

`bViewerIsOutsideCamera` mirrors the ticker's frustum-draw flag: true when the viewer is observing the camera from outside (F8 eject, SIE, or `CCS.Debug.Viewport.AlwaysShow`), false when the player is looking through the camera. Most gizmos (pivot spheres at distant characters, lines to look-at targets, spline polylines far in the world) can ignore this and draw unconditionally. Gizmos that sit AT the camera's own position (e.g. `CollisionPushNode`'s self-collision sphere) should gate on this bool so they don't hermetically seal the player inside the wireframe during live gameplay.

Default implementation does nothing. Compiled out in shipping builds.

##### Reimplements

- [`UComposableCameraCameraNodeBase::DrawNodeDebug`](../uobjects-other/UComposableCameraCameraNodeBase.md#drawnodedebug-4)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > > | [`PushInterpolator_T`](#pushinterpolator_t)  |  |
| TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > > | [`PullInterpolator_T`](#pullinterpolator_t)  |  |
| `TWeakObjectPtr< USkeletalMeshComponent >` | [`SkeletalMeshComponentForPivotActor`](#skeletalmeshcomponentforpivotactor)  |  |
| `TWeakObjectPtr< AActor >` | [`LastResolvedPivotActor`](#lastresolvedpivotactor)  |  |
| `TArray< TWeakObjectPtr< AActor > >` | [`ActorsToIgnoreWeak`](#actorstoignoreweak)  |  |
| `TArray< AActor * >` | [`ResolvedActorsToIgnore`](#resolvedactorstoignore)  |  |
| `TArray< FHitResult >` | [`SelfHitResultsScratch`](#selfhitresultsscratch)  |  |
| `double` | [`ElapsedExemptionTime`](#elapsedexemptiontime)  |  |
| `double` | [`ElapsedPullOutDelay`](#elapsedpulloutdelay)  |  |
| `double` | [`CurrentDistanceFromCamera`](#currentdistancefromcamera)  | Compression along the (DesiredCameraPosition - PivotPosition) arm, clamped to [0, DesiredArmLength]. |
| `FVector` | [`OriginalCameraPosition`](#originalcameraposition)  |  |
| `FVector` | [`LastOutputCameraPosition`](#lastoutputcameraposition)  |  |
| `bool` | [`bHasOriginalCameraPosition`](#bhasoriginalcameraposition)  |  |
| `bool` | [`bHasWarnedMissingPivot`](#bhaswarnedmissingpivot)  |  |
| `FVector` | [`LastTraceStart`](#lasttracestart)  | Cache populated in FindCollisionPoint each frame so DrawNodeDebug can repaint the trace + self-collision sphere without re-running the physics queries. All fields reset to ZeroVector / false each tick. |
| `FVector` | [`LastTraceEnd`](#lasttraceend)  |  |
| `FVector` | [`LastTraceHitLocation`](#lasttracehitlocation)  |  |
| `FVector` | [`LastSelfSphereCenter`](#lastselfspherecenter)  |  |
| `bool` | [`bLastTraceBlocked`](#blasttraceblocked)  |  |

---

#### PushInterpolator_T { #pushinterpolator_t }

```cpp
TUniquePtr< TCameraInterpolator< TValueTypeWrapper< double > > > PushInterpolator_T
```

Type: TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:149

---

#### PullInterpolator_T { #pullinterpolator_t }

```cpp
TUniquePtr< TCameraInterpolator< TValueTypeWrapper< double > > > PullInterpolator_T
```

Type: TUniquePtr< [`TCameraInterpolator`](../templates/TCameraInterpolator.md#tcamerainterpolator)< [`TValueTypeWrapper`](../templates/TValueTypeWrapper.md#tvaluetypewrapper)< double > > >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:150

---

#### SkeletalMeshComponentForPivotActor { #skeletalmeshcomponentforpivotactor }

```cpp
TWeakObjectPtr< USkeletalMeshComponent > SkeletalMeshComponentForPivotActor
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:160

---

#### LastResolvedPivotActor { #lastresolvedpivotactor }

```cpp
TWeakObjectPtr< AActor > LastResolvedPivotActor
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:161

---

#### ActorsToIgnoreWeak { #actorstoignoreweak }

```cpp
TArray< TWeakObjectPtr< AActor > > ActorsToIgnoreWeak
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:172

---

#### ResolvedActorsToIgnore { #resolvedactorstoignore }

```cpp
TArray< AActor * > ResolvedActorsToIgnore
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:173

---

#### SelfHitResultsScratch { #selfhitresultsscratch }

```cpp
TArray< FHitResult > SelfHitResultsScratch
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:174

---

#### ElapsedExemptionTime { #elapsedexemptiontime }

```cpp
double ElapsedExemptionTime { 0. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:176

---

#### ElapsedPullOutDelay { #elapsedpulloutdelay }

```cpp
double ElapsedPullOutDelay { 0. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:177

---

#### CurrentDistanceFromCamera { #currentdistancefromcamera }

```cpp
double CurrentDistanceFromCamera { 0. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:179

Compression along the (DesiredCameraPosition - PivotPosition) arm, clamped to [0, DesiredArmLength].

---

#### OriginalCameraPosition { #originalcameraposition }

```cpp
FVector OriginalCameraPosition { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:181

---

#### LastOutputCameraPosition { #lastoutputcameraposition }

```cpp
FVector LastOutputCameraPosition { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:182

---

#### bHasOriginalCameraPosition { #bhasoriginalcameraposition }

```cpp
bool bHasOriginalCameraPosition { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:183

---

#### bHasWarnedMissingPivot { #bhaswarnedmissingpivot }

```cpp
bool bHasWarnedMissingPivot { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:184

---

#### LastTraceStart { #lasttracestart }

```cpp
FVector LastTraceStart { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:190

Cache populated in FindCollisionPoint each frame so DrawNodeDebug can repaint the trace + self-collision sphere without re-running the physics queries. All fields reset to ZeroVector / false each tick.

---

#### LastTraceEnd { #lasttraceend }

```cpp
FVector LastTraceEnd { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:191

---

#### LastTraceHitLocation { #lasttracehitlocation }

```cpp
FVector LastTraceHitLocation { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:192

---

#### LastSelfSphereCenter { #lastselfspherecenter }

```cpp
FVector LastSelfSphereCenter { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:193

---

#### bLastTraceBlocked { #blasttraceblocked }

```cpp
bool bLastTraceBlocked { false }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:194

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraHitResult`](../structs/FComposableCameraHitResult.md#fcomposablecamerahitresult) | [`FindCollisionPoint`](#findcollisionpoint)  |  |
| `FVector` | [`ResolveArmCompression`](#resolvearmcompression)  |  |

---

#### FindCollisionPoint { #findcollisionpoint }

```cpp
FComposableCameraHitResult FindCollisionPoint(double DeltaTime, const FVector & Start, const FVector & End, const FRotator & CameraRotation, AActor * InPivotActor)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:145

---

#### ResolveArmCompression { #resolvearmcompression }

```cpp
FVector ResolveArmCompression(double DeltaTime, const FVector & PivotPosition, const FVector & DesiredCameraPosition, const FComposableCameraHitResult & HitResult)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCollisionPushNode.h:146
