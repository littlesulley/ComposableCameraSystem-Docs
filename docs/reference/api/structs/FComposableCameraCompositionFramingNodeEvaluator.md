
# FComposableCameraCompositionFramingNodeEvaluator { #fcomposablecameracompositionframingnodeevaluator }

```cpp
#include <ComposableCameraCompositionFramingNode.h>
```

```cpp
class FComposableCameraCompositionFramingNodeEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:319

> **Inherits:** [`TComposableCameraNodeEvaluator< UComposableCameraCompositionFramingNode >`](../templates/TComposableCameraNodeEvaluator.md#tcomposablecameranodeevaluator)

Native Arena-allocated node evaluator for [UComposableCameraCompositionFramingNode](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode) (zero DuplicateObject). Publicly exposed so [UComposableCameraLevelSequenceComponent](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent) and [FComposableCameraShotZoneOverlay](FComposableCameraShotZoneOverlay.md#fcomposablecamerashotzoneoverlay) can push/read Sequencer Shot overrides and aspect-ratio overrides directly.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`FComposableCameraCompositionFramingNodeEvaluator`](#fcomposablecameracompositionframingnodeevaluator-1) | `function` | Declared here |
| [`~FComposableCameraCompositionFramingNodeEvaluator`](#fcomposablecameracompositionframingnodeevaluator-2) | `function` | Declared here |
| [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer-1) | `function` | Declared here |
| [`SetExternalAspectRatioOverride`](#setexternalaspectratiooverride-1) | `function` | Declared here |
| [`GetPrimaryShot`](#getprimaryshot) | `function` | Declared here |
| [`GetActiveEvaluators`](#getactiveevaluators) | `function` | Declared here |
| [`OnInitialize`](#oninitialize-3) | `function` | Declared here |
| [`OnEvaluationStopped`](#onevaluationstopped-7) | `function` | Declared here |
| [`OnTeardown`](#onteardown-7) | `function` | Declared here |
| [`OnAddReferencedObjects`](#onaddreferencedobjects-2) | `function` | Declared here |
| [`OnTick`](#ontick-4) | `function` | Declared here |
| [`OnDrawDebug`](#ondrawdebug-2) | `function` | Declared here |
| [`PrimaryShot`](#primaryshot) | `variable` | Declared here |
| [`SecondaryShot`](#secondaryshot-1) | `variable` | Declared here |
| [`ActiveBlendTransition`](#activeblendtransition-1) | `variable` | Declared here |
| [`ActiveBlendAlpha`](#activeblendalpha-1) | `variable` | Declared here |
| [`ExternalAspectRatioOverride`](#externalaspectratiooverride-1) | `variable` | Declared here |
| [`LocalFrameCounter`](#localframecounter-1) | `variable` | Declared here |
| [`LastUnresolvedTargetCount`](#lastunresolvedtargetcount-1) | `variable` | Declared here |
| [`bHasSecondaryShot`](#bhassecondaryshot-1) | `variable` | Declared here |
| [`bDrivenBySequencer`](#bdrivenbysequencer) | `variable` | Declared here |
| [`bLastTickWasUnresolved`](#blasttickwasunresolved-1) | `variable` | Declared here |
| [`bHasLastPrimaryOutputPose`](#bhaslastprimaryoutputpose-1) | `variable` | Declared here |
| [`LastPrimaryOutputPosition`](#lastprimaryoutputposition-1) | `variable` | Declared here |
| [`LastPrimaryOutputRotation`](#lastprimaryoutputrotation-1) | `variable` | Declared here |
| [`LastPrimaryDistance`](#lastprimarydistance-1) | `variable` | Declared here |
| [`LastPrimaryFOV`](#lastprimaryfov-1) | `variable` | Declared here |
| [`LastPrimaryRoll`](#lastprimaryroll-1) | `variable` | Declared here |
| [`bHasLastSecondaryOutputPose`](#bhaslastsecondaryoutputpose-1) | `variable` | Declared here |
| [`LastSecondaryOutputPosition`](#lastsecondaryoutputposition-1) | `variable` | Declared here |
| [`LastSecondaryOutputRotation`](#lastsecondaryoutputrotation-1) | `variable` | Declared here |
| [`LastSecondaryDistance`](#lastsecondarydistance-1) | `variable` | Declared here |
| [`LastSecondaryFOV`](#lastsecondaryfov-1) | `variable` | Declared here |
| [`LastSecondaryRoll`](#lastsecondaryroll-1) | `variable` | Declared here |
| [`GetNodeTemplate`](../templates/TComposableCameraNodeEvaluator.md#getnodetemplate) | `function` | Inherited from [`TComposableCameraNodeEvaluator`](../templates/TComposableCameraNodeEvaluator.md#tcomposablecameranodeevaluator) |
| [`ResolveInterpolatorTemplate`](../templates/TComposableCameraNodeEvaluator.md#resolveinterpolatortemplate) | `function` | Inherited from [`TComposableCameraNodeEvaluator`](../templates/TComposableCameraNodeEvaluator.md#tcomposablecameranodeevaluator) |
| [`DebugPoseBeforeTick`](FComposableCameraNodeEvaluator.md#debugposebeforetick) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`DebugPoseAfterTick`](FComposableCameraNodeEvaluator.md#debugposeaftertick) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`bDebugWasTickedThisFrame`](FComposableCameraNodeEvaluator.md#bdebugwastickedthisframe) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`~FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-3) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`operator=`](FComposableCameraNodeEvaluator.md#operator-12) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AssignIdentity`](FComposableCameraNodeEvaluator.md#assignidentity) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`BindPins`](FComposableCameraNodeEvaluator.md#bindpins) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Initialize`](FComposableCameraNodeEvaluator.md#initialize-3) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`RestoreBaselineBeforeReset`](FComposableCameraNodeEvaluator.md#restorebaselinebeforereset) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Reset`](FComposableCameraNodeEvaluator.md#reset-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Tick`](FComposableCameraNodeEvaluator.md#tick-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`PreTick`](FComposableCameraNodeEvaluator.md#pretick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`PostTick`](FComposableCameraNodeEvaluator.md#posttick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ExecuteBeginPlay`](FComposableCameraNodeEvaluator.md#executebeginplay) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`StopEvaluation`](FComposableCameraNodeEvaluator.md#stopevaluation-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Teardown`](FComposableCameraNodeEvaluator.md#teardown) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`IsTornDown`](FComposableCameraNodeEvaluator.md#istorndown) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetStateTransferKey`](FComposableCameraNodeEvaluator.md#getstatetransferkey) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`StageStateTransfer`](FComposableCameraNodeEvaluator.md#stagestatetransfer) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AddReferencedObjects`](FComposableCameraNodeEvaluator.md#addreferencedobjects-5) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AddTemplateReference`](FComposableCameraNodeEvaluator.md#addtemplatereference) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`NotifyModifierPropertyChanged`](FComposableCameraNodeEvaluator.md#notifymodifierpropertychanged) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#setinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ClearInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ClearInstancedSubobjectOverrides`](FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverrides) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`TryFindInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#tryfindinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`FindInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#findinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEffectiveTemplateBase`](FComposableCameraNodeEvaluator.md#geteffectivetemplatebase) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetTemplateNode`](FComposableCameraNodeEvaluator.md#gettemplatenode) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetNodeClass`](FComposableCameraNodeEvaluator.md#getnodeclass) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetRuntimeNodeIndex`](FComposableCameraNodeEvaluator.md#getruntimenodeindex) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningEvaluator`](FComposableCameraNodeEvaluator.md#getowningevaluator) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEvaluatorFlags`](FComposableCameraNodeEvaluator.md#getevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`HasEvaluatorFlags`](FComposableCameraNodeEvaluator.md#hasevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetMutableUObjectNode`](FComposableCameraNodeEvaluator.md#getmutableuobjectnode) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetWorld`](FComposableCameraNodeEvaluator.md#getworld-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningPlayerCameraManager`](FComposableCameraNodeEvaluator.md#getowningplayercameramanager-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningCamera`](FComposableCameraNodeEvaluator.md#getowningcamera) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEvaluationContextOwner`](FComposableCameraNodeEvaluator.md#getevaluationcontextowner) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetDataBlock`](FComposableCameraNodeEvaluator.md#getdatablock) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEvaluatedCameraPose`](FComposableCameraNodeEvaluator.md#getevaluatedcamerapose) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetEvaluatedCameraPosePosition`](FComposableCameraNodeEvaluator.md#setevaluatedcameraposeposition) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetEvaluatedInitialRotation`](FComposableCameraNodeEvaluator.md#setevaluatedinitialrotation) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetLastTickFramingFailed`](FComposableCameraNodeEvaluator.md#setlasttickframingfailed) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetLensViewConfig`](FComposableCameraNodeEvaluator.md#getlensviewconfig) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetLensViewConfig`](FComposableCameraNodeEvaluator.md#setlensviewconfig) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningCameraTags`](FComposableCameraNodeEvaluator.md#getowningcameratags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`DrawDebug`](FComposableCameraNodeEvaluator.md#drawdebug-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`DrawDebug2D`](FComposableCameraNodeEvaluator.md#drawdebug2d-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`TemplateNode`](FComposableCameraNodeEvaluator.md#templatenode) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OwningEvaluator`](FComposableCameraNodeEvaluator.md#owningevaluator) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ExplicitDataBlock`](FComposableCameraNodeEvaluator.md#explicitdatablock) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`RuntimeNodeIndex`](FComposableCameraNodeEvaluator.md#runtimenodeindex) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`EvaluatorFlags`](FComposableCameraNodeEvaluator.md#evaluatorflags) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`bHasHadFirstTick`](FComposableCameraNodeEvaluator.md#bhashadfirsttick) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`bTornDown`](FComposableCameraNodeEvaluator.md#btorndown) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`InstancedSubobjectOverrides`](FComposableCameraNodeEvaluator.md#instancedsubobjectoverrides) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetEvaluatorFlags`](FComposableCameraNodeEvaluator.md#setevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AddEvaluatorFlags`](FComposableCameraNodeEvaluator.md#addevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnBindPins`](FComposableCameraNodeEvaluator.md#onbindpins) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnInitialize`](FComposableCameraNodeEvaluator.md#oninitialize) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnRestoreBaseline`](FComposableCameraNodeEvaluator.md#onrestorebaseline) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnReset`](FComposableCameraNodeEvaluator.md#onreset-3) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnStageStateTransfer`](FComposableCameraNodeEvaluator.md#onstagestatetransfer) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnFirstTick`](FComposableCameraNodeEvaluator.md#onfirsttick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnTick`](FComposableCameraNodeEvaluator.md#ontick-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnPreTick`](FComposableCameraNodeEvaluator.md#onpretick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnPostTick`](FComposableCameraNodeEvaluator.md#onposttick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnExecuteBeginPlay`](FComposableCameraNodeEvaluator.md#onexecutebeginplay) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnEvaluationStopped`](FComposableCameraNodeEvaluator.md#onevaluationstopped) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnTeardown`](FComposableCameraNodeEvaluator.md#onteardown) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnAddReferencedObjects`](FComposableCameraNodeEvaluator.md#onaddreferencedobjects) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnModifierPropertyChanged`](FComposableCameraNodeEvaluator.md#onmodifierpropertychanged) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnDrawDebug`](FComposableCameraNodeEvaluator.md#ondrawdebug) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnDrawDebug2D`](FComposableCameraNodeEvaluator.md#ondrawdebug2d) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |

### Inherited from [`TComposableCameraNodeEvaluator`](../templates/TComposableCameraNodeEvaluator.md#tcomposablecameranodeevaluator)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`GetNodeTemplate`](../templates/TComposableCameraNodeEvaluator.md#getnodetemplate) `const` `inline` |  |
| `function` | [`ResolveInterpolatorTemplate`](../templates/TComposableCameraNodeEvaluator.md#resolveinterpolatortemplate) `const` `inline` |  |

### Inherited from [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator)

| Kind | Name | Description |
|------|------|-------------|
| `variable` | [`DebugPoseBeforeTick`](FComposableCameraNodeEvaluator.md#debugposebeforetick)  |  |
| `variable` | [`DebugPoseAfterTick`](FComposableCameraNodeEvaluator.md#debugposeaftertick)  |  |
| `variable` | [`bDebugWasTickedThisFrame`](FComposableCameraNodeEvaluator.md#bdebugwastickedthisframe)  |  |
| `function` | [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-1)  |  |
| `function` | [`~FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-2) `virtual` |  |
| `function` | [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-3)  | Deleted constructor. |
| `function` | [`operator=`](FComposableCameraNodeEvaluator.md#operator-12)  | Deleted assignment operator. |
| `function` | [`AssignIdentity`](FComposableCameraNodeEvaluator.md#assignidentity)  |  |
| `function` | [`BindPins`](FComposableCameraNodeEvaluator.md#bindpins)  |  |
| `function` | [`Initialize`](FComposableCameraNodeEvaluator.md#initialize-3)  |  |
| `function` | [`RestoreBaselineBeforeReset`](FComposableCameraNodeEvaluator.md#restorebaselinebeforereset) `inline` |  |
| `function` | [`Reset`](FComposableCameraNodeEvaluator.md#reset-1)  |  |
| `function` | [`Tick`](FComposableCameraNodeEvaluator.md#tick-2)  |  |
| `function` | [`PreTick`](FComposableCameraNodeEvaluator.md#pretick)  |  |
| `function` | [`PostTick`](FComposableCameraNodeEvaluator.md#posttick)  |  |
| `function` | [`ExecuteBeginPlay`](FComposableCameraNodeEvaluator.md#executebeginplay)  |  |
| `function` | [`StopEvaluation`](FComposableCameraNodeEvaluator.md#stopevaluation-1)  |  |
| `function` | [`Teardown`](FComposableCameraNodeEvaluator.md#teardown)  |  |
| `function` | [`IsTornDown`](FComposableCameraNodeEvaluator.md#istorndown) `const` `inline` |  |
| `function` | [`GetStateTransferKey`](FComposableCameraNodeEvaluator.md#getstatetransferkey) `virtual` `const` `inline` | Opt-in, cooked identity for transferring a node's motion history across camera activations. |
| `function` | [`StageStateTransfer`](FComposableCameraNodeEvaluator.md#stagestatetransfer)  |  |
| `function` | [`AddReferencedObjects`](FComposableCameraNodeEvaluator.md#addreferencedobjects-5)  |  |
| `function` | [`AddTemplateReference`](FComposableCameraNodeEvaluator.md#addtemplatereference)  | Report TemplateNode to GC and FArchiveReplaceObjectRef (keeps template alive and updated across BP reinstancing). |
| `function` | [`NotifyModifierPropertyChanged`](FComposableCameraNodeEvaluator.md#notifymodifierpropertychanged) `inline` |  |
| `function` | [`SetInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#setinstancedsubobjectoverride)  | Set an instanced-subobject template override (including explicit nullptr to disable an authored subobject) without cloning UObjects. |
| `function` | [`ClearInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverride)  |  |
| `function` | [`ClearInstancedSubobjectOverrides`](FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverrides)  |  |
| `function` | [`TryFindInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#tryfindinstancedsubobjectoverride) `const` |  |
| `function` | [`FindInstancedSubobjectOverride`](FComposableCameraNodeEvaluator.md#findinstancedsubobjectoverride) `const` |  |
| `function` | [`GetEffectiveTemplateBase`](FComposableCameraNodeEvaluator.md#geteffectivetemplatebase) `const` `inline` |  |
| `function` | [`GetTemplateNode`](FComposableCameraNodeEvaluator.md#gettemplatenode) `const` `inline` |  |
| `function` | [`GetNodeClass`](FComposableCameraNodeEvaluator.md#getnodeclass) `const` |  |
| `function` | [`GetRuntimeNodeIndex`](FComposableCameraNodeEvaluator.md#getruntimenodeindex) `const` `inline` |  |
| `function` | [`GetOwningEvaluator`](FComposableCameraNodeEvaluator.md#getowningevaluator) `const` `inline` |  |
| `function` | [`GetEvaluatorFlags`](FComposableCameraNodeEvaluator.md#getevaluatorflags) `const` `inline` |  |
| `function` | [`HasEvaluatorFlags`](FComposableCameraNodeEvaluator.md#hasevaluatorflags) `const` `inline` |  |
| `function` | [`GetMutableUObjectNode`](FComposableCameraNodeEvaluator.md#getmutableuobjectnode) `virtual` `const` `inline` | Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes). |
| `function` | [`GetWorld`](FComposableCameraNodeEvaluator.md#getworld-2) `const` |  |
| `function` | [`GetOwningPlayerCameraManager`](FComposableCameraNodeEvaluator.md#getowningplayercameramanager-2) `const` |  |
| `function` | [`GetOwningCamera`](FComposableCameraNodeEvaluator.md#getowningcamera) `const` |  |
| `function` | [`GetEvaluationContextOwner`](FComposableCameraNodeEvaluator.md#getevaluationcontextowner) `const` |  |
| `function` | [`GetDataBlock`](FComposableCameraNodeEvaluator.md#getdatablock) `const` |  |
| `function` | [`GetEvaluatedCameraPose`](FComposableCameraNodeEvaluator.md#getevaluatedcamerapose) `const` |  |
| `function` | [`SetEvaluatedCameraPosePosition`](FComposableCameraNodeEvaluator.md#setevaluatedcameraposeposition) `const` |  |
| `function` | [`SetEvaluatedInitialRotation`](FComposableCameraNodeEvaluator.md#setevaluatedinitialrotation) `const` |  |
| `function` | [`SetLastTickFramingFailed`](FComposableCameraNodeEvaluator.md#setlasttickframingfailed) `const` |  |
| `function` | [`GetLensViewConfig`](FComposableCameraNodeEvaluator.md#getlensviewconfig) `const` |  |
| `function` | [`SetLensViewConfig`](FComposableCameraNodeEvaluator.md#setlensviewconfig) `const` |  |
| `function` | [`GetOwningCameraTags`](FComposableCameraNodeEvaluator.md#getowningcameratags) `const` |  |
| `function` | [`DrawDebug`](FComposableCameraNodeEvaluator.md#drawdebug-2) `const` `inline` |  |
| `function` | [`DrawDebug2D`](FComposableCameraNodeEvaluator.md#drawdebug2d-1) `const` `inline` |  |
| `variable` | [`TemplateNode`](FComposableCameraNodeEvaluator.md#templatenode)  |  |
| `variable` | [`OwningEvaluator`](FComposableCameraNodeEvaluator.md#owningevaluator)  |  |
| `variable` | [`ExplicitDataBlock`](FComposableCameraNodeEvaluator.md#explicitdatablock)  |  |
| `variable` | [`RuntimeNodeIndex`](FComposableCameraNodeEvaluator.md#runtimenodeindex)  |  |
| `variable` | [`EvaluatorFlags`](FComposableCameraNodeEvaluator.md#evaluatorflags)  |  |
| `variable` | [`bHasHadFirstTick`](FComposableCameraNodeEvaluator.md#bhashadfirsttick)  |  |
| `variable` | [`bTornDown`](FComposableCameraNodeEvaluator.md#btorndown)  |  |
| `variable` | [`InstancedSubobjectOverrides`](FComposableCameraNodeEvaluator.md#instancedsubobjectoverrides)  | Optional event-time subobject template overrides (e.g. Modifier overriding an Instanced Interpolator) — zero UObject clones. |
| `function` | [`SetEvaluatorFlags`](FComposableCameraNodeEvaluator.md#setevaluatorflags) `inline` |  |
| `function` | [`AddEvaluatorFlags`](FComposableCameraNodeEvaluator.md#addevaluatorflags) `inline` |  |
| `function` | [`OnBindPins`](FComposableCameraNodeEvaluator.md#onbindpins) `virtual` `inline` |  |
| `function` | [`OnInitialize`](FComposableCameraNodeEvaluator.md#oninitialize) `virtual` `inline` |  |
| `function` | [`OnRestoreBaseline`](FComposableCameraNodeEvaluator.md#onrestorebaseline) `virtual` `inline` |  |
| `function` | [`OnReset`](FComposableCameraNodeEvaluator.md#onreset-3) `virtual` `inline` |  |
| `function` | [`OnStageStateTransfer`](FComposableCameraNodeEvaluator.md#onstagestatetransfer) `virtual` `inline` | Called before first Tick, after matching unique keys and exact native node classes. Copy values only. The source can retire immediately or continue evaluating during a blend. |
| `function` | [`OnFirstTick`](FComposableCameraNodeEvaluator.md#onfirsttick) `virtual` `inline` |  |
| `function` | [`OnTick`](FComposableCameraNodeEvaluator.md#ontick-2) `virtual` `inline` |  |
| `function` | [`OnPreTick`](FComposableCameraNodeEvaluator.md#onpretick) `virtual` `inline` |  |
| `function` | [`OnPostTick`](FComposableCameraNodeEvaluator.md#onposttick) `virtual` `inline` |  |
| `function` | [`OnExecuteBeginPlay`](FComposableCameraNodeEvaluator.md#onexecutebeginplay) `virtual` `inline` |  |
| `function` | [`OnEvaluationStopped`](FComposableCameraNodeEvaluator.md#onevaluationstopped) `virtual` `inline` |  |
| `function` | [`OnTeardown`](FComposableCameraNodeEvaluator.md#onteardown) `virtual` `inline` |  |
| `function` | [`OnAddReferencedObjects`](FComposableCameraNodeEvaluator.md#onaddreferencedobjects) `virtual` `inline` |  |
| `function` | [`OnModifierPropertyChanged`](FComposableCameraNodeEvaluator.md#onmodifierpropertychanged) `virtual` `inline` |  |
| `function` | [`OnDrawDebug`](FComposableCameraNodeEvaluator.md#ondrawdebug) `virtual` `const` `inline` |  |
| `function` | [`OnDrawDebug2D`](FComposableCameraNodeEvaluator.md#ondrawdebug2d) `virtual` `const` `inline` |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraCompositionFramingNodeEvaluator`](#fcomposablecameracompositionframingnodeevaluator-1)  |  |
|  | [`~FComposableCameraCompositionFramingNodeEvaluator`](#fcomposablecameracompositionframingnodeevaluator-2) `virtual` `override` |  |
| `void` | [`SetActiveShotsFromSequencer`](#setactiveshotsfromsequencer-1)  |  |
| `void` | [`SetExternalAspectRatioOverride`](#setexternalaspectratiooverride-1) `inline` |  |
| const [`FComposableCameraShot`](FComposableCameraShot.md#fcomposablecamerashot) & | [`GetPrimaryShot`](#getprimaryshot) `const` `inline` |  |

---

#### FComposableCameraCompositionFramingNodeEvaluator { #fcomposablecameracompositionframingnodeevaluator-1 }

```cpp
FComposableCameraCompositionFramingNodeEvaluator()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:323

---

#### ~FComposableCameraCompositionFramingNodeEvaluator { #fcomposablecameracompositionframingnodeevaluator-2 }

`virtual` `override`

```cpp
virtual ~FComposableCameraCompositionFramingNodeEvaluator() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:324

---

#### SetActiveShotsFromSequencer { #setactiveshotsfromsequencer-1 }

```cpp
void SetActiveShotsFromSequencer(const FComposableCameraShot & InPrimaryShot, const FComposableCameraShot * InSecondaryShot, UComposableCameraTransitionDataAsset * InTransition, float InAlpha, bool bPrimaryChanged = false, bool bPrimaryWasPreviousSecondary = false, bool bSecondaryChanged = false)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:326

---

#### SetExternalAspectRatioOverride { #setexternalaspectratiooverride-1 }

`inline`

```cpp
inline void SetExternalAspectRatioOverride(float Aspect)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:335

---

#### GetPrimaryShot { #getprimaryshot }

`const` `inline`

```cpp
inline const FComposableCameraShot & GetPrimaryShot() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:340

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| const TSet< const [`FComposableCameraCompositionFramingNodeEvaluator`](#fcomposablecameracompositionframingnodeevaluator) * > & | [`GetActiveEvaluators`](#getactiveevaluators) `static` |  |

---

#### GetActiveEvaluators { #getactiveevaluators }

`static`

```cpp
static const TSet< const FComposableCameraCompositionFramingNodeEvaluator * > & GetActiveEvaluators()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:343

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnInitialize`](#oninitialize-3) `virtual` `override` |  |
| `void` | [`OnEvaluationStopped`](#onevaluationstopped-7) `virtual` `override` |  |
| `void` | [`OnTeardown`](#onteardown-7) `virtual` `override` |  |
| `void` | [`OnAddReferencedObjects`](#onaddreferencedobjects-2) `virtual` `override` |  |
| `void` | [`OnTick`](#ontick-4) `virtual` `override` |  |
| `void` | [`OnDrawDebug`](#ondrawdebug-2) `virtual` `const` `override` |  |

---

#### OnInitialize { #oninitialize-3 }

`virtual` `override`

```cpp
virtual void OnInitialize() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:347

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnInitialize`](FComposableCameraNodeEvaluator.md#oninitialize)

---

#### OnEvaluationStopped { #onevaluationstopped-7 }

`virtual` `override`

```cpp
virtual void OnEvaluationStopped() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:348

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnEvaluationStopped`](FComposableCameraNodeEvaluator.md#onevaluationstopped)

---

#### OnTeardown { #onteardown-7 }

`virtual` `override`

```cpp
virtual void OnTeardown() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:349

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnTeardown`](FComposableCameraNodeEvaluator.md#onteardown)

---

#### OnAddReferencedObjects { #onaddreferencedobjects-2 }

`virtual` `override`

```cpp
virtual void OnAddReferencedObjects(FReferenceCollector & Collector) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:350

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnAddReferencedObjects`](FComposableCameraNodeEvaluator.md#onaddreferencedobjects)

---

#### OnTick { #ontick-4 }

`virtual` `override`

```cpp
virtual void OnTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose) override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:351

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnTick`](FComposableCameraNodeEvaluator.md#ontick-2)

---

#### OnDrawDebug { #ondrawdebug-2 }

`virtual` `const` `override`

```cpp
virtual void OnDrawDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:356

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnDrawDebug`](FComposableCameraNodeEvaluator.md#ondrawdebug)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraShot`](FComposableCameraShot.md#fcomposablecamerashot) | [`PrimaryShot`](#primaryshot)  |  |
| [`FComposableCameraShot`](FComposableCameraShot.md#fcomposablecamerashot) | [`SecondaryShot`](#secondaryshot-1)  |  |
| TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`ActiveBlendTransition`](#activeblendtransition-1)  |  |
| `float` | [`ActiveBlendAlpha`](#activeblendalpha-1)  |  |
| `float` | [`ExternalAspectRatioOverride`](#externalaspectratiooverride-1)  |  |
| `int32` | [`LocalFrameCounter`](#localframecounter-1)  |  |
| `int32` | [`LastUnresolvedTargetCount`](#lastunresolvedtargetcount-1)  |  |
| `bool` | [`bHasSecondaryShot`](#bhassecondaryshot-1)  |  |
| `bool` | [`bDrivenBySequencer`](#bdrivenbysequencer)  |  |
| `bool` | [`bLastTickWasUnresolved`](#blasttickwasunresolved-1)  |  |
| `bool` | [`bHasLastPrimaryOutputPose`](#bhaslastprimaryoutputpose-1)  |  |
| `FVector` | [`LastPrimaryOutputPosition`](#lastprimaryoutputposition-1)  |  |
| `FRotator` | [`LastPrimaryOutputRotation`](#lastprimaryoutputrotation-1)  |  |
| `float` | [`LastPrimaryDistance`](#lastprimarydistance-1)  |  |
| `float` | [`LastPrimaryFOV`](#lastprimaryfov-1)  |  |
| `float` | [`LastPrimaryRoll`](#lastprimaryroll-1)  |  |
| `bool` | [`bHasLastSecondaryOutputPose`](#bhaslastsecondaryoutputpose-1)  |  |
| `FVector` | [`LastSecondaryOutputPosition`](#lastsecondaryoutputposition-1)  |  |
| `FRotator` | [`LastSecondaryOutputRotation`](#lastsecondaryoutputrotation-1)  |  |
| `float` | [`LastSecondaryDistance`](#lastsecondarydistance-1)  |  |
| `float` | [`LastSecondaryFOV`](#lastsecondaryfov-1)  |  |
| `float` | [`LastSecondaryRoll`](#lastsecondaryroll-1)  |  |

---

#### PrimaryShot { #primaryshot }

```cpp
FComposableCameraShot PrimaryShot
```

Type: [`FComposableCameraShot`](FComposableCameraShot.md#fcomposablecamerashot)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:360

---

#### SecondaryShot { #secondaryshot-1 }

```cpp
FComposableCameraShot SecondaryShot
```

Type: [`FComposableCameraShot`](FComposableCameraShot.md#fcomposablecamerashot)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:361

---

#### ActiveBlendTransition { #activeblendtransition-1 }

```cpp
TObjectPtr< UComposableCameraTransitionDataAsset > ActiveBlendTransition = nullptr
```

Type: TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:362

---

#### ActiveBlendAlpha { #activeblendalpha-1 }

```cpp
float ActiveBlendAlpha = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:363

---

#### ExternalAspectRatioOverride { #externalaspectratiooverride-1 }

```cpp
float ExternalAspectRatioOverride = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:364

---

#### LocalFrameCounter { #localframecounter-1 }

```cpp
int32 LocalFrameCounter = 0
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:365

---

#### LastUnresolvedTargetCount { #lastunresolvedtargetcount-1 }

```cpp
int32 LastUnresolvedTargetCount = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:366

---

#### bHasSecondaryShot { #bhassecondaryshot-1 }

```cpp
bool bHasSecondaryShot = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:367

---

#### bDrivenBySequencer { #bdrivenbysequencer }

```cpp
bool bDrivenBySequencer = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:368

---

#### bLastTickWasUnresolved { #blasttickwasunresolved-1 }

```cpp
bool bLastTickWasUnresolved = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:369

---

#### bHasLastPrimaryOutputPose { #bhaslastprimaryoutputpose-1 }

```cpp
bool bHasLastPrimaryOutputPose = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:371

---

#### LastPrimaryOutputPosition { #lastprimaryoutputposition-1 }

```cpp
FVector LastPrimaryOutputPosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:372

---

#### LastPrimaryOutputRotation { #lastprimaryoutputrotation-1 }

```cpp
FRotator LastPrimaryOutputRotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:373

---

#### LastPrimaryDistance { #lastprimarydistance-1 }

```cpp
float LastPrimaryDistance = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:374

---

#### LastPrimaryFOV { #lastprimaryfov-1 }

```cpp
float LastPrimaryFOV = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:375

---

#### LastPrimaryRoll { #lastprimaryroll-1 }

```cpp
float LastPrimaryRoll = TNumericLimits<float>::Max()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:376

---

#### bHasLastSecondaryOutputPose { #bhaslastsecondaryoutputpose-1 }

```cpp
bool bHasLastSecondaryOutputPose = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:378

---

#### LastSecondaryOutputPosition { #lastsecondaryoutputposition-1 }

```cpp
FVector LastSecondaryOutputPosition = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:379

---

#### LastSecondaryOutputRotation { #lastsecondaryoutputrotation-1 }

```cpp
FRotator LastSecondaryOutputRotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:380

---

#### LastSecondaryDistance { #lastsecondarydistance-1 }

```cpp
float LastSecondaryDistance = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:381

---

#### LastSecondaryFOV { #lastsecondaryfov-1 }

```cpp
float LastSecondaryFOV = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:382

---

#### LastSecondaryRoll { #lastsecondaryroll-1 }

```cpp
float LastSecondaryRoll = TNumericLimits<float>::Max()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCompositionFramingNode.h:383
