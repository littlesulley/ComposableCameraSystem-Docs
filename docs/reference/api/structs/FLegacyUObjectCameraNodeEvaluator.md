
# FLegacyUObjectCameraNodeEvaluator { #flegacyuobjectcameranodeevaluator-1 }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
class FLegacyUObjectCameraNodeEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:643

> **Inherits:** [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator)

Fallback node evaluator wrapping a mutable [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) UObject.

Used for [`UComposableCameraBlueprintCameraNode`](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode) subclasses, ad-hoc C++ unit-test nodes (`GetCameraNodes().Add(Node)`), and external C++ node subclasses that have not overridden `BuildNodeEvaluator`. All built-in C++ camera, math, and compute nodes bypass this class.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`FLegacyUObjectCameraNodeEvaluator`](#flegacyuobjectcameranodeevaluator-2) | `function` | Declared here |
| [`GetMutableUObjectNode`](#getmutableuobjectnode-1) | `function` | Declared here |
| [`OnBindPins`](#onbindpins-1) | `function` | Declared here |
| [`OnInitialize`](#oninitialize-2) | `function` | Declared here |
| [`OnRestoreBaseline`](#onrestorebaseline-1) | `function` | Declared here |
| [`OnReset`](#onreset-4) | `function` | Declared here |
| [`OnTick`](#ontick-3) | `function` | Declared here |
| [`OnPreTick`](#onpretick-2) | `function` | Declared here |
| [`OnPostTick`](#onposttick-2) | `function` | Declared here |
| [`OnExecuteBeginPlay`](#onexecutebeginplay-1) | `function` | Declared here |
| [`OnEvaluationStopped`](#onevaluationstopped-2) | `function` | Declared here |
| [`OnTeardown`](#onteardown-2) | `function` | Declared here |
| [`OnAddReferencedObjects`](#onaddreferencedobjects-1) | `function` | Declared here |
| [`OnDrawDebug`](#ondrawdebug-1) | `function` | Declared here |
| [`OnDrawDebug2D`](#ondrawdebug2d-1) | `function` | Declared here |
| [`RuntimeInstance`](#runtimeinstance) | `variable` | Declared here |
| [`bOwnsClonedInstance`](#bownsclonedinstance) | `variable` | Declared here |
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
| `function` | [`GetMutableUObjectNode`](FComposableCameraNodeEvaluator.md#getmutableuobjectnode) `virtual` `const` `inline` | Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes). |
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
|  | [`FLegacyUObjectCameraNodeEvaluator`](#flegacyuobjectcameranodeevaluator-2)  |  |
| [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetMutableUObjectNode`](#getmutableuobjectnode-1) `virtual` `const` `inline` `override` | Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes). |

---

#### FLegacyUObjectCameraNodeEvaluator { #flegacyuobjectcameranodeevaluator-2 }

```cpp
FLegacyUObjectCameraNodeEvaluator(const UComposableCameraCameraNodeBase * InTemplate, UObject * InOuter, bool bWrapExistingInPlace)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:646

---

#### GetMutableUObjectNode { #getmutableuobjectnode-1 }

`virtual` `const` `inline` `override`

```cpp
virtual inline UComposableCameraCameraNodeBase * GetMutableUObjectNode() const override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:651

Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes).

##### Reimplements

- [`FComposableCameraNodeEvaluator::GetMutableUObjectNode`](FComposableCameraNodeEvaluator.md#getmutableuobjectnode)

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnBindPins`](#onbindpins-1) `virtual` `override` |  |
| `void` | [`OnInitialize`](#oninitialize-2) `virtual` `override` |  |
| `void` | [`OnRestoreBaseline`](#onrestorebaseline-1) `virtual` `override` |  |
| `void` | [`OnReset`](#onreset-4) `virtual` `override` |  |
| `void` | [`OnTick`](#ontick-3) `virtual` `override` |  |
| `void` | [`OnPreTick`](#onpretick-2) `virtual` `override` |  |
| `void` | [`OnPostTick`](#onposttick-2) `virtual` `override` |  |
| `void` | [`OnExecuteBeginPlay`](#onexecutebeginplay-1) `virtual` `override` |  |
| `void` | [`OnEvaluationStopped`](#onevaluationstopped-2) `virtual` `override` |  |
| `void` | [`OnTeardown`](#onteardown-2) `virtual` `override` |  |
| `void` | [`OnAddReferencedObjects`](#onaddreferencedobjects-1) `virtual` `override` |  |
| `void` | [`OnDrawDebug`](#ondrawdebug-1) `virtual` `const` `override` |  |
| `void` | [`OnDrawDebug2D`](#ondrawdebug2d-1) `virtual` `const` `override` |  |

---

#### OnBindPins { #onbindpins-1 }

`virtual` `override`

```cpp
virtual void OnBindPins(const FComposableCameraNodePinBinder & Binder) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:662

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnBindPins`](FComposableCameraNodeEvaluator.md#onbindpins)

---

#### OnInitialize { #oninitialize-2 }

`virtual` `override`

```cpp
virtual void OnInitialize() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:663

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnInitialize`](FComposableCameraNodeEvaluator.md#oninitialize)

---

#### OnRestoreBaseline { #onrestorebaseline-1 }

`virtual` `override`

```cpp
virtual void OnRestoreBaseline() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:664

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnRestoreBaseline`](FComposableCameraNodeEvaluator.md#onrestorebaseline)

---

#### OnReset { #onreset-4 }

`virtual` `override`

```cpp
virtual void OnReset() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:665

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnReset`](FComposableCameraNodeEvaluator.md#onreset-3)

---

#### OnTick { #ontick-3 }

`virtual` `override`

```cpp
virtual void OnTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:666

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnTick`](FComposableCameraNodeEvaluator.md#ontick-2)

---

#### OnPreTick { #onpretick-2 }

`virtual` `override`

```cpp
virtual void OnPreTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:667

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnPreTick`](FComposableCameraNodeEvaluator.md#onpretick)

---

#### OnPostTick { #onposttick-2 }

`virtual` `override`

```cpp
virtual void OnPostTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:668

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnPostTick`](FComposableCameraNodeEvaluator.md#onposttick)

---

#### OnExecuteBeginPlay { #onexecutebeginplay-1 }

`virtual` `override`

```cpp
virtual void OnExecuteBeginPlay() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:669

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnExecuteBeginPlay`](FComposableCameraNodeEvaluator.md#onexecutebeginplay)

---

#### OnEvaluationStopped { #onevaluationstopped-2 }

`virtual` `override`

```cpp
virtual void OnEvaluationStopped() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:670

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnEvaluationStopped`](FComposableCameraNodeEvaluator.md#onevaluationstopped)

---

#### OnTeardown { #onteardown-2 }

`virtual` `override`

```cpp
virtual void OnTeardown() override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:671

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnTeardown`](FComposableCameraNodeEvaluator.md#onteardown)

---

#### OnAddReferencedObjects { #onaddreferencedobjects-1 }

`virtual` `override`

```cpp
virtual void OnAddReferencedObjects(FReferenceCollector & Collector) override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:672

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnAddReferencedObjects`](FComposableCameraNodeEvaluator.md#onaddreferencedobjects)

---

#### OnDrawDebug { #ondrawdebug-1 }

`virtual` `const` `override`

```cpp
virtual void OnDrawDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:675

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnDrawDebug`](FComposableCameraNodeEvaluator.md#ondrawdebug)

---

#### OnDrawDebug2D { #ondrawdebug2d-1 }

`virtual` `const` `override`

```cpp
virtual void OnDrawDebug2D(UCanvas * Canvas, APlayerController * PC) const override
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:676

##### Reimplements

- [`FComposableCameraNodeEvaluator::OnDrawDebug2D`](FComposableCameraNodeEvaluator.md#ondrawdebug2d)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`RuntimeInstance`](#runtimeinstance)  |  |
| `bool` | [`bOwnsClonedInstance`](#bownsclonedinstance)  |  |

---

#### RuntimeInstance { #runtimeinstance }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > RuntimeInstance = nullptr
```

Type: TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:683

---

#### bOwnsClonedInstance { #bownsclonedinstance }

```cpp
bool bOwnsClonedInstance = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:684
