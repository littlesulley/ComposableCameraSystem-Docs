
# FComposableCameraNodeEvaluator { #fcomposablecameranodeevaluator }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
class FComposableCameraNodeEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:436

> **Subclassed by:** [`TComposableCameraNodeEvaluator< UComposableCameraCompositionFramingNode >`](../templates/TComposableCameraNodeEvaluator.md#tcomposablecameranodeevaluator), [`FLegacyUObjectCameraNodeEvaluator`](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1), [`TComposableCameraNodeEvaluator< NodeClass >`](../templates/TComposableCameraNodeEvaluator.md#tcomposablecameranodeevaluator)

Lightweight non-UObject runtime execution state for a single camera or compute node, allocated inside [FComposableCameraEvaluator](FComposableCameraEvaluator.md#fcomposablecameraevaluator)'s contiguous 32B-aligned Arena.

Authored node properties live read-only on [`TemplateNode`](#templatenode) (zero DuplicateObject); dynamic wires, exposed parameters, modifiers, and PIE LiveEdit overrides resolve via `TComposableCameraNodeInput<T>` offsets into [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`DebugPoseBeforeTick`](#debugposebeforetick)  |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`DebugPoseAfterTick`](#debugposeaftertick)  |  |
| `bool` | [`bDebugWasTickedThisFrame`](#bdebugwastickedthisframe)  |  |

---

#### DebugPoseBeforeTick { #debugposebeforetick }

```cpp
FComposableCameraPose DebugPoseBeforeTick
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:538

---

#### DebugPoseAfterTick { #debugposeaftertick }

```cpp
FComposableCameraPose DebugPoseAfterTick
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:539

---

#### bDebugWasTickedThisFrame { #bdebugwastickedthisframe }

```cpp
bool bDebugWasTickedThisFrame = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:540

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraNodeEvaluator`](#fcomposablecameranodeevaluator-1)  |  |
|  | [`~FComposableCameraNodeEvaluator`](#fcomposablecameranodeevaluator-2) `virtual` |  |
|  | [`FComposableCameraNodeEvaluator`](#fcomposablecameranodeevaluator-3)  | Deleted constructor. |
| [`FComposableCameraNodeEvaluator`](#fcomposablecameranodeevaluator) & | [`operator=`](#operator-12)  | Deleted assignment operator. |
| `void` | [`AssignIdentity`](#assignidentity)  |  |
| `void` | [`BindPins`](#bindpins)  |  |
| `void` | [`Initialize`](#initialize-3)  |  |
| `void` | [`RestoreBaselineBeforeReset`](#restorebaselinebeforereset) `inline` |  |
| `void` | [`Reset`](#reset-1)  |  |
| `void` | [`Tick`](#tick-2)  |  |
| `void` | [`PreTick`](#pretick)  |  |
| `void` | [`PostTick`](#posttick)  |  |
| `void` | [`ExecuteBeginPlay`](#executebeginplay)  |  |
| `void` | [`StopEvaluation`](#stopevaluation-1)  |  |
| `void` | [`Teardown`](#teardown)  |  |
| `bool` | [`IsTornDown`](#istorndown) `const` `inline` |  |
| `FName` | [`GetStateTransferKey`](#getstatetransferkey) `virtual` `const` `inline` | Opt-in, cooked identity for transferring a node's motion history across camera activations. |
| `void` | [`StageStateTransfer`](#stagestatetransfer)  |  |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-5)  |  |
| `void` | [`AddTemplateReference`](#addtemplatereference)  | Report TemplateNode to GC and FArchiveReplaceObjectRef (keeps template alive and updated across BP reinstancing). |
| `void` | [`NotifyModifierPropertyChanged`](#notifymodifierpropertychanged) `inline` |  |
| `void` | [`SetInstancedSubobjectOverride`](#setinstancedsubobjectoverride)  | Set an instanced-subobject template override (including explicit nullptr to disable an authored subobject) without cloning UObjects. |
| `void` | [`ClearInstancedSubobjectOverride`](#clearinstancedsubobjectoverride)  |  |
| `void` | [`ClearInstancedSubobjectOverrides`](#clearinstancedsubobjectoverrides)  |  |
| `bool` | [`TryFindInstancedSubobjectOverride`](#tryfindinstancedsubobjectoverride) `const` |  |
| `const UObject *` | [`FindInstancedSubobjectOverride`](#findinstancedsubobjectoverride) `const` |  |
| const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetEffectiveTemplateBase`](#geteffectivetemplatebase) `const` `inline` |  |
| const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetTemplateNode`](#gettemplatenode) `const` `inline` |  |
| `UClass *` | [`GetNodeClass`](#getnodeclass) `const` |  |
| `int32` | [`GetRuntimeNodeIndex`](#getruntimenodeindex) `const` `inline` |  |
| [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`GetOwningEvaluator`](#getowningevaluator) `const` `inline` |  |
| [`EComposableCameraNodeEvaluatorFlags`](../enumerations/Enumerations.md#ecomposablecameranodeevaluatorflags) | [`GetEvaluatorFlags`](#getevaluatorflags) `const` `inline` |  |
| `bool` | [`HasEvaluatorFlags`](#hasevaluatorflags) `const` `inline` |  |
| [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetMutableUObjectNode`](#getmutableuobjectnode) `virtual` `const` `inline` | Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes). |
| `UWorld *` | [`GetWorld`](#getworld-2) `const` |  |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager-2) `const` |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetOwningCamera`](#getowningcamera) `const` |  |
| `const UObject *` | [`GetEvaluationContextOwner`](#getevaluationcontextowner) `const` |  |
| [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) * | [`GetDataBlock`](#getdatablock) `const` |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`GetEvaluatedCameraPose`](#getevaluatedcamerapose) `const` |  |
| `void` | [`SetEvaluatedCameraPosePosition`](#setevaluatedcameraposeposition) `const` |  |
| `bool` | [`SetEvaluatedInitialRotation`](#setevaluatedinitialrotation) `const` |  |
| `void` | [`SetLastTickFramingFailed`](#setlasttickframingfailed) `const` |  |
| [`FComposableCameraLensViewConfig`](FComposableCameraLensViewConfig.md#fcomposablecameralensviewconfig) | [`GetLensViewConfig`](#getlensviewconfig) `const` |  |
| `void` | [`SetLensViewConfig`](#setlensviewconfig) `const` |  |
| `FGameplayTagContainer` | [`GetOwningCameraTags`](#getowningcameratags) `const` |  |
| `void` | [`DrawDebug`](#drawdebug-2) `const` `inline` |  |
| `void` | [`DrawDebug2D`](#drawdebug2d-1) `const` `inline` |  |

---

#### FComposableCameraNodeEvaluator { #fcomposablecameranodeevaluator-1 }

```cpp
FComposableCameraNodeEvaluator()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:439

---

#### ~FComposableCameraNodeEvaluator { #fcomposablecameranodeevaluator-2 }

`virtual`

```cpp
virtual ~FComposableCameraNodeEvaluator()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:440

---

#### FComposableCameraNodeEvaluator { #fcomposablecameranodeevaluator-3 }

```cpp
FComposableCameraNodeEvaluator(const FComposableCameraNodeEvaluator &) = delete
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:442

Deleted constructor.

---

#### operator= { #operator-12 }

```cpp
FComposableCameraNodeEvaluator & operator=(const FComposableCameraNodeEvaluator &) = delete
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:443

Deleted assignment operator.

---

#### AssignIdentity { #assignidentity }

```cpp
void AssignIdentity(const UComposableCameraCameraNodeBase * InTemplateNode, FComposableCameraEvaluator * InOwningEvaluator, int32 InRuntimeNodeIndex, FComposableCameraRuntimeDataBlock * InExplicitDataBlock = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:445

---

#### BindPins { #bindpins }

```cpp
void BindPins()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:451

---

#### Initialize { #initialize-3 }

```cpp
void Initialize()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:452

---

#### RestoreBaselineBeforeReset { #restorebaselinebeforereset }

`inline`

```cpp
inline void RestoreBaselineBeforeReset()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:453

---

#### Reset { #reset-1 }

```cpp
void Reset()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:454

---

#### Tick { #tick-2 }

```cpp
void Tick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:455

---

#### PreTick { #pretick }

```cpp
void PreTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:456

---

#### PostTick { #posttick }

```cpp
void PostTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:457

---

#### ExecuteBeginPlay { #executebeginplay }

```cpp
void ExecuteBeginPlay()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:458

---

#### StopEvaluation { #stopevaluation-1 }

```cpp
void StopEvaluation()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:459

---

#### Teardown { #teardown }

```cpp
void Teardown()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:460

---

#### IsTornDown { #istorndown }

`const` `inline`

```cpp
inline bool IsTornDown() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:461

---

#### GetStateTransferKey { #getstatetransferkey }

`virtual` `const` `inline`

```cpp
virtual inline FName GetStateTransferKey() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:463

Opt-in, cooked identity for transferring a node's motion history across camera activations.

---

#### StageStateTransfer { #stagestatetransfer }

```cpp
void StageStateTransfer(const FComposableCameraNodeEvaluator & Source)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:464

---

#### AddReferencedObjects { #addreferencedobjects-5 }

```cpp
void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:465

---

#### AddTemplateReference { #addtemplatereference }

```cpp
void AddTemplateReference(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:467

Report TemplateNode to GC and FArchiveReplaceObjectRef (keeps template alive and updated across BP reinstancing).

---

#### NotifyModifierPropertyChanged { #notifymodifierpropertychanged }

`inline`

```cpp
inline void NotifyModifierPropertyChanged(FName PropertyName)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:475

---

#### SetInstancedSubobjectOverride { #setinstancedsubobjectoverride }

```cpp
void SetInstancedSubobjectOverride(FName PropertyName, const UObject * OverrideTemplate)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:478

Set an instanced-subobject template override (including explicit nullptr to disable an authored subobject) without cloning UObjects.

---

#### ClearInstancedSubobjectOverride { #clearinstancedsubobjectoverride }

```cpp
void ClearInstancedSubobjectOverride(FName PropertyName)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:479

---

#### ClearInstancedSubobjectOverrides { #clearinstancedsubobjectoverrides }

```cpp
void ClearInstancedSubobjectOverrides()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:480

---

#### TryFindInstancedSubobjectOverride { #tryfindinstancedsubobjectoverride }

`const`

```cpp
bool TryFindInstancedSubobjectOverride(FName PropertyName, const UObject *& OutOverride) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:481

---

#### FindInstancedSubobjectOverride { #findinstancedsubobjectoverride }

`const`

```cpp
const UObject * FindInstancedSubobjectOverride(FName PropertyName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:482

---

#### GetEffectiveTemplateBase { #geteffectivetemplatebase }

`const` `inline`

```cpp
inline const UComposableCameraCameraNodeBase * GetEffectiveTemplateBase() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:507

---

#### GetTemplateNode { #gettemplatenode }

`const` `inline`

```cpp
inline const UComposableCameraCameraNodeBase * GetTemplateNode() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:510

---

#### GetNodeClass { #getnodeclass }

`const`

```cpp
UClass * GetNodeClass() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:511

---

#### GetRuntimeNodeIndex { #getruntimenodeindex }

`const` `inline`

```cpp
inline int32 GetRuntimeNodeIndex() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:512

---

#### GetOwningEvaluator { #getowningevaluator }

`const` `inline`

```cpp
inline FComposableCameraEvaluator * GetOwningEvaluator() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:513

---

#### GetEvaluatorFlags { #getevaluatorflags }

`const` `inline`

```cpp
inline EComposableCameraNodeEvaluatorFlags GetEvaluatorFlags() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:514

---

#### HasEvaluatorFlags { #hasevaluatorflags }

`const` `inline`

```cpp
inline bool HasEvaluatorFlags(EComposableCameraNodeEvaluatorFlags InFlags) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:515

---

#### GetMutableUObjectNode { #getmutableuobjectnode }

`virtual` `const` `inline`

```cpp
virtual inline UComposableCameraCameraNodeBase * GetMutableUObjectNode() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:521

Non-null ONLY on [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1) (Blueprint camera nodes & legacy unmigrated C++ nodes).

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::GetMutableUObjectNode`](FLegacyUObjectCameraNodeEvaluator.md#getmutableuobjectnode-1)

---

#### GetWorld { #getworld-2 }

`const`

```cpp
UWorld * GetWorld() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:524

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager-2 }

`const`

```cpp
AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:525

---

#### GetOwningCamera { #getowningcamera }

`const`

```cpp
UComposableCameraInstance * GetOwningCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:526

---

#### GetEvaluationContextOwner { #getevaluationcontextowner }

`const`

```cpp
const UObject * GetEvaluationContextOwner() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:527

---

#### GetDataBlock { #getdatablock }

`const`

```cpp
FComposableCameraRuntimeDataBlock * GetDataBlock() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:528

---

#### GetEvaluatedCameraPose { #getevaluatedcamerapose }

`const`

```cpp
FComposableCameraPose GetEvaluatedCameraPose() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:529

---

#### SetEvaluatedCameraPosePosition { #setevaluatedcameraposeposition }

`const`

```cpp
void SetEvaluatedCameraPosePosition(const FVector & NewPosition) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:530

---

#### SetEvaluatedInitialRotation { #setevaluatedinitialrotation }

`const`

```cpp
bool SetEvaluatedInitialRotation(const FRotator & TargetRotation) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:531

---

#### SetLastTickFramingFailed { #setlasttickframingfailed }

`const`

```cpp
void SetLastTickFramingFailed(bool bFailed) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:532

---

#### GetLensViewConfig { #getlensviewconfig }

`const`

```cpp
FComposableCameraLensViewConfig GetLensViewConfig() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:533

---

#### SetLensViewConfig { #setlensviewconfig }

`const`

```cpp
void SetLensViewConfig(const FComposableCameraLensViewConfig & InConfig) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:534

---

#### GetOwningCameraTags { #getowningcameratags }

`const`

```cpp
FGameplayTagContainer GetOwningCameraTags() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:535

---

#### DrawDebug { #drawdebug-2 }

`const` `inline`

```cpp
inline void DrawDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:542

---

#### DrawDebug2D { #drawdebug2d-1 }

`const` `inline`

```cpp
inline void DrawDebug2D(UCanvas * Canvas, APlayerController * PC) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:546

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`TemplateNode`](#templatenode)  |  |
| [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`OwningEvaluator`](#owningevaluator)  |  |
| [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) * | [`ExplicitDataBlock`](#explicitdatablock)  |  |
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex)  |  |
| [`EComposableCameraNodeEvaluatorFlags`](../enumerations/Enumerations.md#ecomposablecameranodeevaluatorflags) | [`EvaluatorFlags`](#evaluatorflags)  |  |
| `bool` | [`bHasHadFirstTick`](#bhashadfirsttick)  |  |
| `bool` | [`bTornDown`](#btorndown)  |  |
| `TArray< TPair< FName, TWeakObjectPtr< const UObject > >, TInlineAllocator< 2 > >` | [`InstancedSubobjectOverrides`](#instancedsubobjectoverrides)  | Optional event-time subobject template overrides (e.g. Modifier overriding an Instanced Interpolator) — zero UObject clones. |

---

#### TemplateNode { #templatenode }

```cpp
TObjectPtr< const UComposableCameraCameraNodeBase > TemplateNode = nullptr
```

Type: TObjectPtr< const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:583

---

#### OwningEvaluator { #owningevaluator }

```cpp
FComposableCameraEvaluator * OwningEvaluator = nullptr
```

Type: [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) *

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:584

---

#### ExplicitDataBlock { #explicitdatablock }

```cpp
FComposableCameraRuntimeDataBlock * ExplicitDataBlock = nullptr
```

Type: [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) *

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:585

---

#### RuntimeNodeIndex { #runtimenodeindex }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:586

---

#### EvaluatorFlags { #evaluatorflags }

```cpp
EComposableCameraNodeEvaluatorFlags EvaluatorFlags = EComposableCameraNodeEvaluatorFlags::None
```

Type: [`EComposableCameraNodeEvaluatorFlags`](../enumerations/Enumerations.md#ecomposablecameranodeevaluatorflags)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:587

---

#### bHasHadFirstTick { #bhashadfirsttick }

```cpp
bool bHasHadFirstTick = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:588

---

#### bTornDown { #btorndown }

```cpp
bool bTornDown = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:589

---

#### InstancedSubobjectOverrides { #instancedsubobjectoverrides }

```cpp
TArray< TPair< FName, TWeakObjectPtr< const UObject > >, TInlineAllocator< 2 > > InstancedSubobjectOverrides
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:592

Optional event-time subobject template overrides (e.g. Modifier overriding an Instanced Interpolator) — zero UObject clones.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`SetEvaluatorFlags`](#setevaluatorflags) `inline` |  |
| `void` | [`AddEvaluatorFlags`](#addevaluatorflags) `inline` |  |
| `void` | [`OnBindPins`](#onbindpins) `virtual` `inline` |  |
| `void` | [`OnInitialize`](#oninitialize) `virtual` `inline` |  |
| `void` | [`OnRestoreBaseline`](#onrestorebaseline) `virtual` `inline` |  |
| `void` | [`OnReset`](#onreset-3) `virtual` `inline` |  |
| `void` | [`OnStageStateTransfer`](#onstagestatetransfer) `virtual` `inline` | Called before first Tick, after matching unique keys and exact native node classes. Copy values only. The source can retire immediately or continue evaluating during a blend. |
| `void` | [`OnFirstTick`](#onfirsttick) `virtual` `inline` |  |
| `void` | [`OnTick`](#ontick-2) `virtual` `inline` |  |
| `void` | [`OnPreTick`](#onpretick) `virtual` `inline` |  |
| `void` | [`OnPostTick`](#onposttick) `virtual` `inline` |  |
| `void` | [`OnExecuteBeginPlay`](#onexecutebeginplay) `virtual` `inline` |  |
| `void` | [`OnEvaluationStopped`](#onevaluationstopped) `virtual` `inline` |  |
| `void` | [`OnTeardown`](#onteardown) `virtual` `inline` |  |
| `void` | [`OnAddReferencedObjects`](#onaddreferencedobjects) `virtual` `inline` |  |
| `void` | [`OnModifierPropertyChanged`](#onmodifierpropertychanged) `virtual` `inline` |  |
| `void` | [`OnDrawDebug`](#ondrawdebug) `virtual` `const` `inline` |  |
| `void` | [`OnDrawDebug2D`](#ondrawdebug2d) `virtual` `const` `inline` |  |

---

#### SetEvaluatorFlags { #setevaluatorflags }

`inline`

```cpp
inline void SetEvaluatorFlags(EComposableCameraNodeEvaluatorFlags InFlags)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:553

---

#### AddEvaluatorFlags { #addevaluatorflags }

`inline`

```cpp
inline void AddEvaluatorFlags(EComposableCameraNodeEvaluatorFlags InFlags)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:554

---

#### OnBindPins { #onbindpins }

`virtual` `inline`

```cpp
virtual inline void OnBindPins(const FComposableCameraNodePinBinder & Binder)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:556

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnBindPins`](FLegacyUObjectCameraNodeEvaluator.md#onbindpins-1)

---

#### OnInitialize { #oninitialize }

`virtual` `inline`

```cpp
virtual inline void OnInitialize()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:557

##### Reimplemented by

- [`FComposableCameraCompositionFramingNodeEvaluator::OnInitialize`](FComposableCameraCompositionFramingNodeEvaluator.md#oninitialize-3)
- [`FLegacyUObjectCameraNodeEvaluator::OnInitialize`](FLegacyUObjectCameraNodeEvaluator.md#oninitialize-2)

---

#### OnRestoreBaseline { #onrestorebaseline }

`virtual` `inline`

```cpp
virtual inline void OnRestoreBaseline()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:558

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnRestoreBaseline`](FLegacyUObjectCameraNodeEvaluator.md#onrestorebaseline-1)

---

#### OnReset { #onreset-3 }

`virtual` `inline`

```cpp
virtual inline void OnReset()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:559

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnReset`](FLegacyUObjectCameraNodeEvaluator.md#onreset-4)

---

#### OnStageStateTransfer { #onstagestatetransfer }

`virtual` `inline`

```cpp
virtual inline void OnStageStateTransfer(const FComposableCameraNodeEvaluator & Source)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:562

Called before first Tick, after matching unique keys and exact native node classes. Copy values only. The source can retire immediately or continue evaluating during a blend.

---

#### OnFirstTick { #onfirsttick }

`virtual` `inline`

```cpp
virtual inline void OnFirstTick()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:563

---

#### OnTick { #ontick-2 }

`virtual` `inline`

```cpp
virtual inline void OnTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:564

##### Reimplemented by

- [`FComposableCameraCompositionFramingNodeEvaluator::OnTick`](FComposableCameraCompositionFramingNodeEvaluator.md#ontick-4)
- [`FLegacyUObjectCameraNodeEvaluator::OnTick`](FLegacyUObjectCameraNodeEvaluator.md#ontick-3)

---

#### OnPreTick { #onpretick }

`virtual` `inline`

```cpp
virtual inline void OnPreTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:565

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnPreTick`](FLegacyUObjectCameraNodeEvaluator.md#onpretick-2)

---

#### OnPostTick { #onposttick }

`virtual` `inline`

```cpp
virtual inline void OnPostTick(float DeltaTime, const FComposableCameraPose & CurrentPose, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:566

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnPostTick`](FLegacyUObjectCameraNodeEvaluator.md#onposttick-2)

---

#### OnExecuteBeginPlay { #onexecutebeginplay }

`virtual` `inline`

```cpp
virtual inline void OnExecuteBeginPlay()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:567

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnExecuteBeginPlay`](FLegacyUObjectCameraNodeEvaluator.md#onexecutebeginplay-1)

---

#### OnEvaluationStopped { #onevaluationstopped }

`virtual` `inline`

```cpp
virtual inline void OnEvaluationStopped()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:568

##### Reimplemented by

- [`FComposableCameraCompositionFramingNodeEvaluator::OnEvaluationStopped`](FComposableCameraCompositionFramingNodeEvaluator.md#onevaluationstopped-7)
- [`FLegacyUObjectCameraNodeEvaluator::OnEvaluationStopped`](FLegacyUObjectCameraNodeEvaluator.md#onevaluationstopped-2)

---

#### OnTeardown { #onteardown }

`virtual` `inline`

```cpp
virtual inline void OnTeardown()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:569

##### Reimplemented by

- [`FComposableCameraCompositionFramingNodeEvaluator::OnTeardown`](FComposableCameraCompositionFramingNodeEvaluator.md#onteardown-7)
- [`FLegacyUObjectCameraNodeEvaluator::OnTeardown`](FLegacyUObjectCameraNodeEvaluator.md#onteardown-2)

---

#### OnAddReferencedObjects { #onaddreferencedobjects }

`virtual` `inline`

```cpp
virtual inline void OnAddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:570

##### Reimplemented by

- [`FComposableCameraCompositionFramingNodeEvaluator::OnAddReferencedObjects`](FComposableCameraCompositionFramingNodeEvaluator.md#onaddreferencedobjects-2)
- [`FLegacyUObjectCameraNodeEvaluator::OnAddReferencedObjects`](FLegacyUObjectCameraNodeEvaluator.md#onaddreferencedobjects-1)

---

#### OnModifierPropertyChanged { #onmodifierpropertychanged }

`virtual` `inline`

```cpp
virtual inline void OnModifierPropertyChanged(FName PropertyName)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:571

---

#### OnDrawDebug { #ondrawdebug }

`virtual` `const` `inline`

```cpp
virtual inline void OnDrawDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:578

##### Reimplemented by

- [`FComposableCameraCompositionFramingNodeEvaluator::OnDrawDebug`](FComposableCameraCompositionFramingNodeEvaluator.md#ondrawdebug-2)
- [`FLegacyUObjectCameraNodeEvaluator::OnDrawDebug`](FLegacyUObjectCameraNodeEvaluator.md#ondrawdebug-1)

---

#### OnDrawDebug2D { #ondrawdebug2d }

`virtual` `const` `inline`

```cpp
virtual inline void OnDrawDebug2D(UCanvas * Canvas, APlayerController * PC) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:579

##### Reimplemented by

- [`FLegacyUObjectCameraNodeEvaluator::OnDrawDebug2D`](FLegacyUObjectCameraNodeEvaluator.md#ondrawdebug2d-1)
