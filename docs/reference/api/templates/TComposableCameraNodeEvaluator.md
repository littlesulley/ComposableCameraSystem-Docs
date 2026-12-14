
# TComposableCameraNodeEvaluator { #tcomposablecameranodeevaluator }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename NodeClass>
class TComposableCameraNodeEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:611

> **Inherits:** [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator)

Typed CRTP-style convenience base providing [`GetNodeTemplate()`](#getnodetemplate) (authored or LiveEdit-overridden).

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`GetNodeTemplate`](#getnodetemplate) | `function` | Declared here |
| [`ResolveInterpolatorTemplate`](#resolveinterpolatortemplate) | `function` | Declared here |
| [`DebugPoseBeforeTick`](../structs/FComposableCameraNodeEvaluator.md#debugposebeforetick) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`DebugPoseAfterTick`](../structs/FComposableCameraNodeEvaluator.md#debugposeaftertick) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`bDebugWasTickedThisFrame`](../structs/FComposableCameraNodeEvaluator.md#bdebugwastickedthisframe) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`~FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-3) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`operator=`](../structs/FComposableCameraNodeEvaluator.md#operator-12) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AssignIdentity`](../structs/FComposableCameraNodeEvaluator.md#assignidentity) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`BindPins`](../structs/FComposableCameraNodeEvaluator.md#bindpins) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Initialize`](../structs/FComposableCameraNodeEvaluator.md#initialize-3) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`RestoreBaselineBeforeReset`](../structs/FComposableCameraNodeEvaluator.md#restorebaselinebeforereset) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Reset`](../structs/FComposableCameraNodeEvaluator.md#reset-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Tick`](../structs/FComposableCameraNodeEvaluator.md#tick-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`PreTick`](../structs/FComposableCameraNodeEvaluator.md#pretick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`PostTick`](../structs/FComposableCameraNodeEvaluator.md#posttick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ExecuteBeginPlay`](../structs/FComposableCameraNodeEvaluator.md#executebeginplay) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`StopEvaluation`](../structs/FComposableCameraNodeEvaluator.md#stopevaluation-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`Teardown`](../structs/FComposableCameraNodeEvaluator.md#teardown) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`IsTornDown`](../structs/FComposableCameraNodeEvaluator.md#istorndown) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetStateTransferKey`](../structs/FComposableCameraNodeEvaluator.md#getstatetransferkey) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`StageStateTransfer`](../structs/FComposableCameraNodeEvaluator.md#stagestatetransfer) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AddReferencedObjects`](../structs/FComposableCameraNodeEvaluator.md#addreferencedobjects-5) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AddTemplateReference`](../structs/FComposableCameraNodeEvaluator.md#addtemplatereference) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`NotifyModifierPropertyChanged`](../structs/FComposableCameraNodeEvaluator.md#notifymodifierpropertychanged) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#setinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ClearInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ClearInstancedSubobjectOverrides`](../structs/FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverrides) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`TryFindInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#tryfindinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`FindInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#findinstancedsubobjectoverride) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEffectiveTemplateBase`](../structs/FComposableCameraNodeEvaluator.md#geteffectivetemplatebase) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetTemplateNode`](../structs/FComposableCameraNodeEvaluator.md#gettemplatenode) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetNodeClass`](../structs/FComposableCameraNodeEvaluator.md#getnodeclass) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetRuntimeNodeIndex`](../structs/FComposableCameraNodeEvaluator.md#getruntimenodeindex) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningEvaluator`](../structs/FComposableCameraNodeEvaluator.md#getowningevaluator) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#getevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`HasEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#hasevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetMutableUObjectNode`](../structs/FComposableCameraNodeEvaluator.md#getmutableuobjectnode) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetWorld`](../structs/FComposableCameraNodeEvaluator.md#getworld-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningPlayerCameraManager`](../structs/FComposableCameraNodeEvaluator.md#getowningplayercameramanager-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningCamera`](../structs/FComposableCameraNodeEvaluator.md#getowningcamera) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEvaluationContextOwner`](../structs/FComposableCameraNodeEvaluator.md#getevaluationcontextowner) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetDataBlock`](../structs/FComposableCameraNodeEvaluator.md#getdatablock) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetEvaluatedCameraPose`](../structs/FComposableCameraNodeEvaluator.md#getevaluatedcamerapose) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetEvaluatedCameraPosePosition`](../structs/FComposableCameraNodeEvaluator.md#setevaluatedcameraposeposition) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetEvaluatedInitialRotation`](../structs/FComposableCameraNodeEvaluator.md#setevaluatedinitialrotation) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetLastTickFramingFailed`](../structs/FComposableCameraNodeEvaluator.md#setlasttickframingfailed) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetLensViewConfig`](../structs/FComposableCameraNodeEvaluator.md#getlensviewconfig) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetLensViewConfig`](../structs/FComposableCameraNodeEvaluator.md#setlensviewconfig) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`GetOwningCameraTags`](../structs/FComposableCameraNodeEvaluator.md#getowningcameratags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`DrawDebug`](../structs/FComposableCameraNodeEvaluator.md#drawdebug-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`DrawDebug2D`](../structs/FComposableCameraNodeEvaluator.md#drawdebug2d-1) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`TemplateNode`](../structs/FComposableCameraNodeEvaluator.md#templatenode) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OwningEvaluator`](../structs/FComposableCameraNodeEvaluator.md#owningevaluator) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`ExplicitDataBlock`](../structs/FComposableCameraNodeEvaluator.md#explicitdatablock) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`RuntimeNodeIndex`](../structs/FComposableCameraNodeEvaluator.md#runtimenodeindex) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`EvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#evaluatorflags) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`bHasHadFirstTick`](../structs/FComposableCameraNodeEvaluator.md#bhashadfirsttick) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`bTornDown`](../structs/FComposableCameraNodeEvaluator.md#btorndown) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`InstancedSubobjectOverrides`](../structs/FComposableCameraNodeEvaluator.md#instancedsubobjectoverrides) | `variable` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`SetEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#setevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`AddEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#addevaluatorflags) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnBindPins`](../structs/FComposableCameraNodeEvaluator.md#onbindpins) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnInitialize`](../structs/FComposableCameraNodeEvaluator.md#oninitialize) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnRestoreBaseline`](../structs/FComposableCameraNodeEvaluator.md#onrestorebaseline) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnReset`](../structs/FComposableCameraNodeEvaluator.md#onreset-3) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnStageStateTransfer`](../structs/FComposableCameraNodeEvaluator.md#onstagestatetransfer) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnFirstTick`](../structs/FComposableCameraNodeEvaluator.md#onfirsttick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnTick`](../structs/FComposableCameraNodeEvaluator.md#ontick-2) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnPreTick`](../structs/FComposableCameraNodeEvaluator.md#onpretick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnPostTick`](../structs/FComposableCameraNodeEvaluator.md#onposttick) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnExecuteBeginPlay`](../structs/FComposableCameraNodeEvaluator.md#onexecutebeginplay) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnEvaluationStopped`](../structs/FComposableCameraNodeEvaluator.md#onevaluationstopped) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnTeardown`](../structs/FComposableCameraNodeEvaluator.md#onteardown) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnAddReferencedObjects`](../structs/FComposableCameraNodeEvaluator.md#onaddreferencedobjects) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnModifierPropertyChanged`](../structs/FComposableCameraNodeEvaluator.md#onmodifierpropertychanged) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnDrawDebug`](../structs/FComposableCameraNodeEvaluator.md#ondrawdebug) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |
| [`OnDrawDebug2D`](../structs/FComposableCameraNodeEvaluator.md#ondrawdebug2d) | `function` | Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) |

### Inherited from [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator)

| Kind | Name | Description |
|------|------|-------------|
| `variable` | [`DebugPoseBeforeTick`](../structs/FComposableCameraNodeEvaluator.md#debugposebeforetick)  |  |
| `variable` | [`DebugPoseAfterTick`](../structs/FComposableCameraNodeEvaluator.md#debugposeaftertick)  |  |
| `variable` | [`bDebugWasTickedThisFrame`](../structs/FComposableCameraNodeEvaluator.md#bdebugwastickedthisframe)  |  |
| `function` | [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-1)  |  |
| `function` | [`~FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-2) `virtual` |  |
| `function` | [`FComposableCameraNodeEvaluator`](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator-3)  | Deleted constructor. |
| `function` | [`operator=`](../structs/FComposableCameraNodeEvaluator.md#operator-12)  | Deleted assignment operator. |
| `function` | [`AssignIdentity`](../structs/FComposableCameraNodeEvaluator.md#assignidentity)  |  |
| `function` | [`BindPins`](../structs/FComposableCameraNodeEvaluator.md#bindpins)  |  |
| `function` | [`Initialize`](../structs/FComposableCameraNodeEvaluator.md#initialize-3)  |  |
| `function` | [`RestoreBaselineBeforeReset`](../structs/FComposableCameraNodeEvaluator.md#restorebaselinebeforereset) `inline` |  |
| `function` | [`Reset`](../structs/FComposableCameraNodeEvaluator.md#reset-1)  |  |
| `function` | [`Tick`](../structs/FComposableCameraNodeEvaluator.md#tick-2)  |  |
| `function` | [`PreTick`](../structs/FComposableCameraNodeEvaluator.md#pretick)  |  |
| `function` | [`PostTick`](../structs/FComposableCameraNodeEvaluator.md#posttick)  |  |
| `function` | [`ExecuteBeginPlay`](../structs/FComposableCameraNodeEvaluator.md#executebeginplay)  |  |
| `function` | [`StopEvaluation`](../structs/FComposableCameraNodeEvaluator.md#stopevaluation-1)  |  |
| `function` | [`Teardown`](../structs/FComposableCameraNodeEvaluator.md#teardown)  |  |
| `function` | [`IsTornDown`](../structs/FComposableCameraNodeEvaluator.md#istorndown) `const` `inline` |  |
| `function` | [`GetStateTransferKey`](../structs/FComposableCameraNodeEvaluator.md#getstatetransferkey) `virtual` `const` `inline` | Opt-in, cooked identity for transferring a node's motion history across camera activations. |
| `function` | [`StageStateTransfer`](../structs/FComposableCameraNodeEvaluator.md#stagestatetransfer)  |  |
| `function` | [`AddReferencedObjects`](../structs/FComposableCameraNodeEvaluator.md#addreferencedobjects-5)  |  |
| `function` | [`AddTemplateReference`](../structs/FComposableCameraNodeEvaluator.md#addtemplatereference)  | Report TemplateNode to GC and FArchiveReplaceObjectRef (keeps template alive and updated across BP reinstancing). |
| `function` | [`NotifyModifierPropertyChanged`](../structs/FComposableCameraNodeEvaluator.md#notifymodifierpropertychanged) `inline` |  |
| `function` | [`SetInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#setinstancedsubobjectoverride)  | Set an instanced-subobject template override (including explicit nullptr to disable an authored subobject) without cloning UObjects. |
| `function` | [`ClearInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverride)  |  |
| `function` | [`ClearInstancedSubobjectOverrides`](../structs/FComposableCameraNodeEvaluator.md#clearinstancedsubobjectoverrides)  |  |
| `function` | [`TryFindInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#tryfindinstancedsubobjectoverride) `const` |  |
| `function` | [`FindInstancedSubobjectOverride`](../structs/FComposableCameraNodeEvaluator.md#findinstancedsubobjectoverride) `const` |  |
| `function` | [`GetEffectiveTemplateBase`](../structs/FComposableCameraNodeEvaluator.md#geteffectivetemplatebase) `const` `inline` |  |
| `function` | [`GetTemplateNode`](../structs/FComposableCameraNodeEvaluator.md#gettemplatenode) `const` `inline` |  |
| `function` | [`GetNodeClass`](../structs/FComposableCameraNodeEvaluator.md#getnodeclass) `const` |  |
| `function` | [`GetRuntimeNodeIndex`](../structs/FComposableCameraNodeEvaluator.md#getruntimenodeindex) `const` `inline` |  |
| `function` | [`GetOwningEvaluator`](../structs/FComposableCameraNodeEvaluator.md#getowningevaluator) `const` `inline` |  |
| `function` | [`GetEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#getevaluatorflags) `const` `inline` |  |
| `function` | [`HasEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#hasevaluatorflags) `const` `inline` |  |
| `function` | [`GetMutableUObjectNode`](../structs/FComposableCameraNodeEvaluator.md#getmutableuobjectnode) `virtual` `const` `inline` | Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](../structs/FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes). |
| `function` | [`GetWorld`](../structs/FComposableCameraNodeEvaluator.md#getworld-2) `const` |  |
| `function` | [`GetOwningPlayerCameraManager`](../structs/FComposableCameraNodeEvaluator.md#getowningplayercameramanager-2) `const` |  |
| `function` | [`GetOwningCamera`](../structs/FComposableCameraNodeEvaluator.md#getowningcamera) `const` |  |
| `function` | [`GetEvaluationContextOwner`](../structs/FComposableCameraNodeEvaluator.md#getevaluationcontextowner) `const` |  |
| `function` | [`GetDataBlock`](../structs/FComposableCameraNodeEvaluator.md#getdatablock) `const` |  |
| `function` | [`GetEvaluatedCameraPose`](../structs/FComposableCameraNodeEvaluator.md#getevaluatedcamerapose) `const` |  |
| `function` | [`SetEvaluatedCameraPosePosition`](../structs/FComposableCameraNodeEvaluator.md#setevaluatedcameraposeposition) `const` |  |
| `function` | [`SetEvaluatedInitialRotation`](../structs/FComposableCameraNodeEvaluator.md#setevaluatedinitialrotation) `const` |  |
| `function` | [`SetLastTickFramingFailed`](../structs/FComposableCameraNodeEvaluator.md#setlasttickframingfailed) `const` |  |
| `function` | [`GetLensViewConfig`](../structs/FComposableCameraNodeEvaluator.md#getlensviewconfig) `const` |  |
| `function` | [`SetLensViewConfig`](../structs/FComposableCameraNodeEvaluator.md#setlensviewconfig) `const` |  |
| `function` | [`GetOwningCameraTags`](../structs/FComposableCameraNodeEvaluator.md#getowningcameratags) `const` |  |
| `function` | [`DrawDebug`](../structs/FComposableCameraNodeEvaluator.md#drawdebug-2) `const` `inline` |  |
| `function` | [`DrawDebug2D`](../structs/FComposableCameraNodeEvaluator.md#drawdebug2d-1) `const` `inline` |  |
| `variable` | [`TemplateNode`](../structs/FComposableCameraNodeEvaluator.md#templatenode)  |  |
| `variable` | [`OwningEvaluator`](../structs/FComposableCameraNodeEvaluator.md#owningevaluator)  |  |
| `variable` | [`ExplicitDataBlock`](../structs/FComposableCameraNodeEvaluator.md#explicitdatablock)  |  |
| `variable` | [`RuntimeNodeIndex`](../structs/FComposableCameraNodeEvaluator.md#runtimenodeindex)  |  |
| `variable` | [`EvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#evaluatorflags)  |  |
| `variable` | [`bHasHadFirstTick`](../structs/FComposableCameraNodeEvaluator.md#bhashadfirsttick)  |  |
| `variable` | [`bTornDown`](../structs/FComposableCameraNodeEvaluator.md#btorndown)  |  |
| `variable` | [`InstancedSubobjectOverrides`](../structs/FComposableCameraNodeEvaluator.md#instancedsubobjectoverrides)  | Optional event-time subobject template overrides (e.g. Modifier overriding an Instanced Interpolator) — zero UObject clones. |
| `function` | [`SetEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#setevaluatorflags) `inline` |  |
| `function` | [`AddEvaluatorFlags`](../structs/FComposableCameraNodeEvaluator.md#addevaluatorflags) `inline` |  |
| `function` | [`OnBindPins`](../structs/FComposableCameraNodeEvaluator.md#onbindpins) `virtual` `inline` |  |
| `function` | [`OnInitialize`](../structs/FComposableCameraNodeEvaluator.md#oninitialize) `virtual` `inline` |  |
| `function` | [`OnRestoreBaseline`](../structs/FComposableCameraNodeEvaluator.md#onrestorebaseline) `virtual` `inline` |  |
| `function` | [`OnReset`](../structs/FComposableCameraNodeEvaluator.md#onreset-3) `virtual` `inline` |  |
| `function` | [`OnStageStateTransfer`](../structs/FComposableCameraNodeEvaluator.md#onstagestatetransfer) `virtual` `inline` | Called before first Tick, after matching unique keys and exact native node classes. Copy values only. The source can retire immediately or continue evaluating during a blend. |
| `function` | [`OnFirstTick`](../structs/FComposableCameraNodeEvaluator.md#onfirsttick) `virtual` `inline` |  |
| `function` | [`OnTick`](../structs/FComposableCameraNodeEvaluator.md#ontick-2) `virtual` `inline` |  |
| `function` | [`OnPreTick`](../structs/FComposableCameraNodeEvaluator.md#onpretick) `virtual` `inline` |  |
| `function` | [`OnPostTick`](../structs/FComposableCameraNodeEvaluator.md#onposttick) `virtual` `inline` |  |
| `function` | [`OnExecuteBeginPlay`](../structs/FComposableCameraNodeEvaluator.md#onexecutebeginplay) `virtual` `inline` |  |
| `function` | [`OnEvaluationStopped`](../structs/FComposableCameraNodeEvaluator.md#onevaluationstopped) `virtual` `inline` |  |
| `function` | [`OnTeardown`](../structs/FComposableCameraNodeEvaluator.md#onteardown) `virtual` `inline` |  |
| `function` | [`OnAddReferencedObjects`](../structs/FComposableCameraNodeEvaluator.md#onaddreferencedobjects) `virtual` `inline` |  |
| `function` | [`OnModifierPropertyChanged`](../structs/FComposableCameraNodeEvaluator.md#onmodifierpropertychanged) `virtual` `inline` |  |
| `function` | [`OnDrawDebug`](../structs/FComposableCameraNodeEvaluator.md#ondrawdebug) `virtual` `const` `inline` |  |
| `function` | [`OnDrawDebug2D`](../structs/FComposableCameraNodeEvaluator.md#ondrawdebug2d) `virtual` `const` `inline` |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `const NodeClass *` | [`GetNodeTemplate`](#getnodetemplate) `const` `inline` |  |
| const [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) * | [`ResolveInterpolatorTemplate`](#resolveinterpolatortemplate) `const` `inline` |  |

---

#### GetNodeTemplate { #getnodetemplate }

`const` `inline`

```cpp
inline const NodeClass * GetNodeTemplate() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:614

---

#### ResolveInterpolatorTemplate { #resolveinterpolatortemplate }

`const` `inline`

```cpp
inline const UComposableCameraInterpolatorBase * ResolveInterpolatorTemplate(FName PropertyName, const UComposableCameraInterpolatorBase * AuthoredSubobject) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:619
