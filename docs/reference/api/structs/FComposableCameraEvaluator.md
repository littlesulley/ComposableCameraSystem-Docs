
# FComposableCameraEvaluator { #fcomposablecameraevaluator }

```cpp
#include <ComposableCameraEvaluator.h>
```

```cpp
struct FComposableCameraEvaluator
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:57

Unified non-Actor camera evaluation kernel for the entire [ComposableCameraSystem](../helpers/ComposableCameraSystem.md#composablecamerasystem) plugin.

Powers Gameplay cameras (via [UComposableCameraInstance](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance)), Camera Patches, Level Sequence camera instances & patch overlays, MixingCameraNode children, and PathGuidedTransition spline evaluation with zero World->SpawnActor overhead and a single canonical implementation of node ticking, compiled RuntimeDataBlock execution, Modifiers, Actions, and Editor debug snapshots.

Owners holding a [FComposableCameraEvaluator](#fcomposablecameraevaluator) outside UPROPERTY reflection MUST invoke AddReferencedObjects(Collector) from their UObject::AddReferencedObjects / FGCObject hook.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGameplayTagContainer` | [`CameraTags`](#cameratags-2)  |  |
| `FString` | [`CameraTagsTraceName`](#cameratagstracename)  |  |
| [`FComposableCameraLensViewConfig`](FComposableCameraLensViewConfig.md#fcomposablecameralensviewconfig) | [`LensViewConfig`](#lensviewconfig)  |  |
| [`FComposableCameraNodeEvaluatorStorage`](../helpers/Typedefs.md#fcomposablecameranodeevaluatorstorage) | [`NodeEvaluatorStorage`](#nodeevaluatorstorage)  | Contiguous 32B-aligned Arena owning all active [FComposableCameraNodeEvaluator](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) instances. |
| TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * > | [`CameraNodeEvaluators`](#cameranodeevaluators)  |  |
| TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * > | [`ComputeNodeEvaluators`](#computenodeevaluators)  |  |
| TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * > | [`PreTickNodeEvaluators`](#preticknodeevaluators)  |  |
| TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * > | [`PostTickNodeEvaluators`](#postticknodeevaluators)  |  |
| TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * > | [`GCReferencedNodeEvaluators`](#gcreferencednodeevaluators)  |  |
| TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > > | [`CameraNodes`](#cameranodes-1)  | Legacy / Blueprint UObject node slots. Entries are nullptr for all native C++ [FComposableCameraNodeEvaluator](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) nodes (zero DuplicateObject), and non-null ONLY for [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1) slots (Blueprint camera nodes, unmigrated external subclasses, or ad-hoc unit-test nodes added before [Initialize()](#initialize-2)). |
| TArray< TObjectPtr< [`UComposableCameraComputeNodeBase`](../uobjects-other/UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) > > | [`ComputeNodes`](#computenodes-1)  |  |
| `TArray< int32 >` | [`ComputeNodeTemplateIndices`](#computenodetemplateindices)  |  |
| `TBitArray< TInlineAllocator< 2 > >` | [`MutedCameraNodes`](#mutedcameranodes)  |  |
| `TBitArray< TInlineAllocator< 2 > >` | [`MutedComputeNodes`](#mutedcomputenodes)  |  |
| TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > > | [`PreTickNodes`](#preticknodes)  | Retained for legacy external signature compatibility; populated only for legacy UObject pre/post-tick nodes. |
| TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > > | [`PostTickNodes`](#postticknodes)  |  |
| TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > | [`PreCameraTickActions`](#precameratickactions)  |  |
| TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > | [`PostCameraTickActions`](#postcameratickactions)  |  |
| TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > | [`PreNodeTickActions`](#prenodetickactions)  |  |
| TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > > | [`PostNodeTickActions`](#postnodetickactions)  |  |
| TUniquePtr< [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) > | [`OwnedRuntimeDataBlock`](#ownedruntimedatablock)  |  |
| TSharedPtr< const [`FComposableCameraCompiledLayout`](FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout) > | [`CompiledLayout`](#compiledlayout)  |  |
| TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`SourceTypeAsset`](#sourcetypeasset)  |  |
| `TObjectPtr< UClass >` | [`SourceCameraClass`](#sourcecameraclass)  |  |
| [`FComposableCameraParameterBlock`](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | [`SourceParameterBlock`](#sourceparameterblock)  |  |
| TObjectPtr< [`UComposableCameraModifierRuntimeState`](../modifiers/UComposableCameraModifierRuntimeState.md#ucomposablecameramodifierruntimestate) > | [`ModifierRuntimeState`](#modifierruntimestate)  |  |
| [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier) | [`AppliedEffectiveModifiers`](#appliedeffectivemodifiers)  |  |
| TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), TObjectPtr< UObject > > | [`OwnedModifierSubobjectOverrides`](#ownedmodifiersubobjectoverrides)  | GC-tracked transient clones of instanced subobject overrides produced by whole-node custom modifiers. |
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`EnterTransition`](#entertransition-3)  |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`CameraPose`](#camerapose)  |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`LastFrameCameraPose`](#lastframecamerapose)  |  |
| `uint8` | [`ValidPoseHistoryCount`](#validposehistorycount-1)  |  |
| `bool` | [`bDefaultPreserveCameraPose`](#bdefaultpreservecamerapose-2)  |  |
| `bool` | [`bIsTransient`](#bistransient)  |  |
| `float` | [`LifeTime`](#lifetime)  |  |
| `float` | [`RemainingLifeTime`](#remaininglifetime)  |  |
| `float` | [`ExternalAmplitudeScale`](#externalamplitudescale)  | External amplitude multiplier applied by Patch Scale (> 1.0 boost) or Spatial Shake attenuation. |
| `bool` | [`bHasExternalPlaySpaceOverride`](#bhasexternalplayspaceoverride)  | Optional external play-space override (e.g. AddWorldCameraPatch orienting shakes toward epicenter). |
| `FRotator` | [`ExternalPlaySpaceRotation`](#externalplayspacerotation)  |  |
| `uint64` | [`LastTickedFrameCounter`](#lasttickedframecounter)  |  |
| `uint64` | [`ResetGeneration`](#resetgeneration)  |  |
| `bool` | [`bLastTickFramingFailed`](#blasttickframingfailed)  |  |
| `bool` | [`bEvaluationActive`](#bevaluationactive)  |  |

---

#### CameraTags { #cameratags-2 }

```cpp
FGameplayTagContainer CameraTags
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:243

---

#### CameraTagsTraceName { #cameratagstracename }

```cpp
FString CameraTagsTraceName { TEXT("(none)") }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:244

---

#### LensViewConfig { #lensviewconfig }

```cpp
FComposableCameraLensViewConfig LensViewConfig
```

Type: [`FComposableCameraLensViewConfig`](FComposableCameraLensViewConfig.md#fcomposablecameralensviewconfig)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:246

---

#### NodeEvaluatorStorage { #nodeevaluatorstorage }

```cpp
FComposableCameraNodeEvaluatorStorage NodeEvaluatorStorage
```

Type: [`FComposableCameraNodeEvaluatorStorage`](../helpers/Typedefs.md#fcomposablecameranodeevaluatorstorage)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:249

Contiguous 32B-aligned Arena owning all active [FComposableCameraNodeEvaluator](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) instances.

---

#### CameraNodeEvaluators { #cameranodeevaluators }

```cpp
TArray< FComposableCameraNodeEvaluator * > CameraNodeEvaluators
```

Type: TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:250

---

#### ComputeNodeEvaluators { #computenodeevaluators }

```cpp
TArray< FComposableCameraNodeEvaluator * > ComputeNodeEvaluators
```

Type: TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:251

---

#### PreTickNodeEvaluators { #preticknodeevaluators }

```cpp
TArray< FComposableCameraNodeEvaluator * > PreTickNodeEvaluators
```

Type: TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:252

---

#### PostTickNodeEvaluators { #postticknodeevaluators }

```cpp
TArray< FComposableCameraNodeEvaluator * > PostTickNodeEvaluators
```

Type: TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:253

---

#### GCReferencedNodeEvaluators { #gcreferencednodeevaluators }

```cpp
TArray< FComposableCameraNodeEvaluator * > GCReferencedNodeEvaluators
```

Type: TArray< [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:254

---

#### CameraNodes { #cameranodes-1 }

```cpp
TArray< TObjectPtr< UComposableCameraCameraNodeBase > > CameraNodes
```

Type: TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:262

Legacy / Blueprint UObject node slots. Entries are nullptr for all native C++ [FComposableCameraNodeEvaluator](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) nodes (zero DuplicateObject), and non-null ONLY for [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1) slots (Blueprint camera nodes, unmigrated external subclasses, or ad-hoc unit-test nodes added before [Initialize()](#initialize-2)).

---

#### ComputeNodes { #computenodes-1 }

```cpp
TArray< TObjectPtr< UComposableCameraComputeNodeBase > > ComputeNodes
```

Type: TArray< TObjectPtr< [`UComposableCameraComputeNodeBase`](../uobjects-other/UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:263

---

#### ComputeNodeTemplateIndices { #computenodetemplateindices }

```cpp
TArray< int32 > ComputeNodeTemplateIndices
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:264

---

#### MutedCameraNodes { #mutedcameranodes }

```cpp
TBitArray< TInlineAllocator< 2 > > MutedCameraNodes
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:265

---

#### MutedComputeNodes { #mutedcomputenodes }

```cpp
TBitArray< TInlineAllocator< 2 > > MutedComputeNodes
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:266

---

#### PreTickNodes { #preticknodes }

```cpp
TArray< TObjectPtr< UComposableCameraCameraNodeBase > > PreTickNodes
```

Type: TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:269

Retained for legacy external signature compatibility; populated only for legacy UObject pre/post-tick nodes.

---

#### PostTickNodes { #postticknodes }

```cpp
TArray< TObjectPtr< UComposableCameraCameraNodeBase > > PostTickNodes
```

Type: TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:270

---

#### PreCameraTickActions { #precameratickactions }

```cpp
TArray< TWeakObjectPtr< UComposableCameraActionBase > > PreCameraTickActions
```

Type: TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:272

---

#### PostCameraTickActions { #postcameratickactions }

```cpp
TArray< TWeakObjectPtr< UComposableCameraActionBase > > PostCameraTickActions
```

Type: TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:273

---

#### PreNodeTickActions { #prenodetickactions }

```cpp
TArray< TWeakObjectPtr< UComposableCameraActionBase > > PreNodeTickActions
```

Type: TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:274

---

#### PostNodeTickActions { #postnodetickactions }

```cpp
TArray< TWeakObjectPtr< UComposableCameraActionBase > > PostNodeTickActions
```

Type: TArray< TWeakObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:275

---

#### OwnedRuntimeDataBlock { #ownedruntimedatablock }

```cpp
TUniquePtr< FComposableCameraRuntimeDataBlock > OwnedRuntimeDataBlock
```

Type: TUniquePtr< [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:277

---

#### CompiledLayout { #compiledlayout }

```cpp
TSharedPtr< const FComposableCameraCompiledLayout > CompiledLayout
```

Type: TSharedPtr< const [`FComposableCameraCompiledLayout`](FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:278

---

#### SourceTypeAsset { #sourcetypeasset }

```cpp
TObjectPtr< UComposableCameraTypeAsset > SourceTypeAsset = nullptr
```

Type: TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:280

---

#### SourceCameraClass { #sourcecameraclass }

```cpp
TObjectPtr< UClass > SourceCameraClass = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:281

---

#### SourceParameterBlock { #sourceparameterblock }

```cpp
FComposableCameraParameterBlock SourceParameterBlock
```

Type: [`FComposableCameraParameterBlock`](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:282

---

#### ModifierRuntimeState { #modifierruntimestate }

```cpp
TObjectPtr< UComposableCameraModifierRuntimeState > ModifierRuntimeState = nullptr
```

Type: TObjectPtr< [`UComposableCameraModifierRuntimeState`](../modifiers/UComposableCameraModifierRuntimeState.md#ucomposablecameramodifierruntimestate) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:283

---

#### AppliedEffectiveModifiers { #appliedeffectivemodifiers }

```cpp
ComposableCameraModifier::T_EffectiveModifier AppliedEffectiveModifiers
```

Type: [`ComposableCameraModifier::T_EffectiveModifier`](../helpers/ComposableCameraModifier.md#t_effectivemodifier)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:284

---

#### OwnedModifierSubobjectOverrides { #ownedmodifiersubobjectoverrides }

```cpp
TMap< FComposableCameraPinKey, TObjectPtr< UObject > > OwnedModifierSubobjectOverrides
```

Type: TMap< [`FComposableCameraPinKey`](FComposableCameraPinKey.md#fcomposablecamerapinkey), TObjectPtr< UObject > >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:286

GC-tracked transient clones of instanced subobject overrides produced by whole-node custom modifiers.

---

#### EnterTransition { #entertransition-3 }

```cpp
TObjectPtr< UComposableCameraTransitionBase > EnterTransition = nullptr
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:287

---

#### CameraPose { #camerapose }

```cpp
FComposableCameraPose CameraPose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:289

---

#### LastFrameCameraPose { #lastframecamerapose }

```cpp
FComposableCameraPose LastFrameCameraPose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:290

---

#### ValidPoseHistoryCount { #validposehistorycount-1 }

```cpp
uint8 ValidPoseHistoryCount = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:291

---

#### bDefaultPreserveCameraPose { #bdefaultpreservecamerapose-2 }

```cpp
bool bDefaultPreserveCameraPose = true
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:292

---

#### bIsTransient { #bistransient }

```cpp
bool bIsTransient = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:294

---

#### LifeTime { #lifetime }

```cpp
float LifeTime = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:295

---

#### RemainingLifeTime { #remaininglifetime }

```cpp
float RemainingLifeTime = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:296

---

#### ExternalAmplitudeScale { #externalamplitudescale }

```cpp
float ExternalAmplitudeScale = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:299

External amplitude multiplier applied by Patch Scale (> 1.0 boost) or Spatial Shake attenuation.

---

#### bHasExternalPlaySpaceOverride { #bhasexternalplayspaceoverride }

```cpp
bool bHasExternalPlaySpaceOverride = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:302

Optional external play-space override (e.g. AddWorldCameraPatch orienting shakes toward epicenter).

---

#### ExternalPlaySpaceRotation { #externalplayspacerotation }

```cpp
FRotator ExternalPlaySpaceRotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:303

---

#### LastTickedFrameCounter { #lasttickedframecounter }

```cpp
uint64 LastTickedFrameCounter = MAX_uint64
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:305

---

#### ResetGeneration { #resetgeneration }

```cpp
uint64 ResetGeneration = 1
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:306

---

#### bLastTickFramingFailed { #blasttickframingfailed }

```cpp
bool bLastTickFramingFailed = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:307

---

#### bEvaluationActive { #bevaluationactive }

```cpp
bool bEvaluationActive = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:308

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraEvaluator`](#fcomposablecameraevaluator-1)  | Defaulted constructor. |
|  | [`~FComposableCameraEvaluator`](#fcomposablecameraevaluator-2)  |  |
|  | [`FComposableCameraEvaluator`](#fcomposablecameraevaluator-3)  | Deleted constructor. |
| [`FComposableCameraEvaluator`](#fcomposablecameraevaluator) & | [`operator=`](#operator-9)  | Deleted assignment operator. |
| `void` | [`BindContext`](#bindcontext) `inline` | Bind manager and outer UObject without triggering an immediate InitializeNodes pass. |
| `void` | [`Initialize`](#initialize-2)  | Bind manager and outer UObject for node/world/owner resolution and initialize nodes. |
| `void` | [`BuildFromTypeAsset`](#buildfromtypeasset)  | Populate nodes and compiled RuntimeDataBlock from a [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) (zero SpawnActor). |
| `void` | [`BuildFromTypeAsset`](#buildfromtypeasset-1)  |  |
| `void` | [`BuildFromCameraClass`](#buildfromcameraclass)  | Populate nodes by cloning templates from a legacy [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase) class CDO (zero SpawnActor). |
| `void` | [`InitializeNodes`](#initializenodes-1)  | Initialize all CameraNodes and ComputeNodes and collect PreTick/PostTick opt-in lists. |
| `void` | [`BeginPlayEvaluator`](#beginplayevaluator)  | Execute one-shot BeginPlay compute chain. |
| `void` | [`TransferNodeStatesFrom`](#transfernodestatesfrom)  | Seed supported nodes on a newly activated TypeAsset from another camera's last evaluation. |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`TickEvaluator`](#tickevaluator) `nodiscard` | Evaluate one frame (idempotent within the same GFrameCounter unless [InvalidateTickCache()](#invalidatetickcache-1) is called). |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`TickWithInputPose`](#tickwithinputpose-1) `nodiscard` | Seed CameraPose with InputPose (preserving COW post-process payload) and evaluate one frame. |
| `void` | [`ResetState`](#resetstate-3)  | Fast in-place cold-start reset for Sequencer seeks and discontinuous jumps. Restores node template properties, reseeds RuntimeDataBlock from pre-baked SeedStorage via Memcpy, resets pose history to InitialTransform, and re-runs [InitializeNodes()](#initializenodes-1) with ZERO World->SpawnActor and ZERO DuplicateObject allocations. |
| `void` | [`ResetState`](#resetstate-4)  |  |
| `void` | [`ForcePoses`](#forceposes-1)  | Overwrite current and previous pose Position + Rotation from Transform. |
| `void` | [`InvalidateTickCache`](#invalidatetickcache-1) `inline` | Allow a manual evaluator outside the EvaluationTree DAG to re-evaluate within the same GFrameCounter. |
| `void` | [`StopEvaluation`](#stopevaluation)  | Release reversible world side-effects on nodes (e.g. OcclusionFade material swaps). |
| `void` | [`TeardownNodes`](#teardownnodes)  | Permanently tear down node-owned helper objects/components outside GC. |
| `void` | [`RefreshCameraTags`](#refreshcameratags-1)  | Refresh pre-allocated Insights trace scope name from CameraTags. |
| `void` | [`ApplyEffectiveModifiers`](#applyeffectivemodifiers-1)  |  |
| `void` | [`ReconcileInPlaceEffectiveModifiersFromAssets`](#reconcileinplaceeffectivemodifiersfromassets-1)  |  |
| `void` | [`ReconcileInPlaceModifiersFromAssets`](#reconcileinplacemodifiersfromassets-1)  |  |
| `void` | [`ReconcileInPlaceModifiers`](#reconcileinplacemodifiers-1)  |  |
| `void` | [`BuildModifierDebugSnapshot`](#buildmodifierdebugsnapshot-1) `const` |  |
| `void` | [`RegisterCameraAction`](#registercameraaction-1)  |  |
| `void` | [`UnregisterCameraAction`](#unregistercameraaction)  |  |
| `void` | [`RegisterNodeAction`](#registernodeaction-1)  |  |
| `void` | [`UnregisterNodeAction`](#unregisternodeaction)  |  |
| `void` | [`ClearActionBindings`](#clearactionbindings)  |  |
| `bool` | [`IsEvaluationActive`](#isevaluationactive) `const` `inline` |  |
| `bool` | [`IsTransient`](#istransient-1) `const` `inline` |  |
| `bool` | [`IsFinished`](#isfinished-1) `const` `inline` |  |
| `float` | [`GetLifeTime`](#getlifetime-1) `const` `inline` |  |
| `float` | [`GetRemainingLifeTime`](#getremaininglifetime-1) `const` `inline` |  |
| `uint64` | [`GetResetGeneration`](#getresetgeneration) `const` `inline` |  |
| `UObject *` | [`GetContextOwner`](#getcontextowner) `const` `inline` |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetOwningCameraInstance`](#getowningcamerainstance) `const` |  |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager-1) `const` `inline` |  |
| `UWorld *` | [`GetWorld`](#getworld-1) `const` |  |
| [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetNodeByClass`](#getnodebyclass-1) `const` |  |
| `bool` | [`HasCameraNodeOfClass`](#hascameranodeofclass) `const` |  |
| `int32` | [`GetNumCameraNodeSlots`](#getnumcameranodeslots) `const` |  |
| [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * | [`GetCameraNodeEvaluator`](#getcameranodeevaluator) `const` |  |
| const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetCameraNodeTemplate`](#getcameranodetemplate) `const` |  |
| [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) * | [`GetMutableCameraNodeUObject`](#getmutablecameranodeuobject) `const` |  |
| [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * | [`EnsureCameraNodeEvaluatorForSlot`](#ensurecameranodeevaluatorforslot)  |  |
| `int32` | [`GetNumComputeNodeSlots`](#getnumcomputenodeslots) `const` |  |
| [`FComposableCameraNodeEvaluator`](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) * | [`GetComputeNodeEvaluator`](#getcomputenodeevaluator) `const` |  |
| const [`UComposableCameraComputeNodeBase`](../uobjects-other/UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) * | [`GetComputeNodeTemplate`](#getcomputenodetemplate) `const` |  |
| `bool` | [`IsCameraNodeMuted`](#iscameranodemuted) `const` |  |
| `bool` | [`IsComputeNodeMuted`](#iscomputenodemuted) `const` |  |
| `void` | [`SetCameraNodeMuted`](#setcameranodemuted)  |  |
| `EvaluatorType *` | [`FindCameraNodeEvaluatorOfClass`](#findcameranodeevaluatorofclass) `const` `inline` |  |
| `void` | [`AddReferencedObjects`](#addreferencedobjects-3)  |  |
| `void` | [`DrawDebug`](#drawdebug) `const` |  |
| `void` | [`DrawDebug`](#drawdebug-1) `const` |  |
| `void` | [`DrawDebug2D`](#drawdebug2d) `const` |  |

---

#### FComposableCameraEvaluator { #fcomposablecameraevaluator-1 }

```cpp
FComposableCameraEvaluator() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:60

Defaulted constructor.

---

#### ~FComposableCameraEvaluator { #fcomposablecameraevaluator-2 }

```cpp
~FComposableCameraEvaluator()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:61

---

#### FComposableCameraEvaluator { #fcomposablecameraevaluator-3 }

```cpp
FComposableCameraEvaluator(const FComposableCameraEvaluator &) = delete
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:63

Deleted constructor.

---

#### operator= { #operator-9 }

```cpp
FComposableCameraEvaluator & operator=(const FComposableCameraEvaluator &) = delete
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:64

Deleted assignment operator.

---

#### BindContext { #bindcontext }

`inline`

```cpp
inline void BindContext(AComposableCameraPlayerCameraManager * InManager, UObject * InContextOwner)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:67

Bind manager and outer UObject without triggering an immediate InitializeNodes pass.

---

#### Initialize { #initialize-2 }

```cpp
void Initialize(AComposableCameraPlayerCameraManager * InManager, UObject * InContextOwner)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:76

Bind manager and outer UObject for node/world/owner resolution and initialize nodes.

---

#### BuildFromTypeAsset { #buildfromtypeasset }

```cpp
void BuildFromTypeAsset(UComposableCameraTypeAsset * TypeAsset, const FComposableCameraParameterBlock & ParameterBlock)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:81

Populate nodes and compiled RuntimeDataBlock from a [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) (zero SpawnActor).

---

#### BuildFromTypeAsset { #buildfromtypeasset-1 }

```cpp
void BuildFromTypeAsset(UComposableCameraTypeAsset * TypeAsset, const FComposableCameraParameterBlock & ParameterBlock, TFunctionRef< void(FComposableCameraEvaluator &)> PreInitializeNodeCallback)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:85

---

#### BuildFromCameraClass { #buildfromcameraclass }

```cpp
void BuildFromCameraClass(TSubclassOf< AComposableCameraCameraBase > CameraClass)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:91

Populate nodes by cloning templates from a legacy [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase) class CDO (zero SpawnActor).

---

#### InitializeNodes { #initializenodes-1 }

```cpp
void InitializeNodes()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:94

Initialize all CameraNodes and ComputeNodes and collect PreTick/PostTick opt-in lists.

---

#### BeginPlayEvaluator { #beginplayevaluator }

```cpp
void BeginPlayEvaluator()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:97

Execute one-shot BeginPlay compute chain.

---

#### TransferNodeStatesFrom { #transfernodestatesfrom }

```cpp
void TransferNodeStatesFrom(const FComposableCameraEvaluator & Source)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:100

Seed supported nodes on a newly activated TypeAsset from another camera's last evaluation.

---

#### TickEvaluator { #tickevaluator }

`nodiscard`

```cpp
[[nodiscard]] FComposableCameraPose TickEvaluator(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:103

Evaluate one frame (idempotent within the same GFrameCounter unless [InvalidateTickCache()](#invalidatetickcache-1) is called).

---

#### TickWithInputPose { #tickwithinputpose-1 }

`nodiscard`

```cpp
[[nodiscard]] FComposableCameraPose TickWithInputPose(float DeltaTime, const FComposableCameraPose & InputPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:106

Seed CameraPose with InputPose (preserving COW post-process payload) and evaluate one frame.

---

#### ResetState { #resetstate-3 }

```cpp
void ResetState(const FTransform & InitialTransform, const FComposableCameraParameterBlock * OptionalParameters = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:114

Fast in-place cold-start reset for Sequencer seeks and discontinuous jumps. Restores node template properties, reseeds RuntimeDataBlock from pre-baked SeedStorage via Memcpy, resets pose history to InitialTransform, and re-runs [InitializeNodes()](#initializenodes-1) with ZERO World->SpawnActor and ZERO DuplicateObject allocations.

---

#### ResetState { #resetstate-4 }

```cpp
void ResetState(const FTransform & InitialTransform, const FComposableCameraParameterBlock * OptionalParameters, TFunctionRef< void(FComposableCameraEvaluator &)> PreInitializeNodeCallback)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:118

---

#### ForcePoses { #forceposes-1 }

```cpp
void ForcePoses(const FTransform & Transform)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:124

Overwrite current and previous pose Position + Rotation from Transform.

---

#### InvalidateTickCache { #invalidatetickcache-1 }

`inline`

```cpp
inline void InvalidateTickCache()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:127

Allow a manual evaluator outside the EvaluationTree DAG to re-evaluate within the same GFrameCounter.

---

#### StopEvaluation { #stopevaluation }

```cpp
void StopEvaluation()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:130

Release reversible world side-effects on nodes (e.g. OcclusionFade material swaps).

---

#### TeardownNodes { #teardownnodes }

```cpp
void TeardownNodes()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:133

Permanently tear down node-owned helper objects/components outside GC.

---

#### RefreshCameraTags { #refreshcameratags-1 }

```cpp
void RefreshCameraTags()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:136

Refresh pre-allocated Insights trace scope name from CameraTags.

---

#### ApplyEffectiveModifiers { #applyeffectivemodifiers-1 }

```cpp
void ApplyEffectiveModifiers(const ComposableCameraModifier::T_EffectiveModifier & Modifiers, bool bApplyNodeTemplateModifiers = true, bool bApplyLegacyBlueprintModifiers = true)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:140

---

#### ReconcileInPlaceEffectiveModifiersFromAssets { #reconcileinplaceeffectivemodifiersfromassets-1 }

```cpp
void ReconcileInPlaceEffectiveModifiersFromAssets(const ComposableCameraModifier::T_EffectiveModifier & Modifiers)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:145

---

#### ReconcileInPlaceModifiersFromAssets { #reconcileinplacemodifiersfromassets-1 }

```cpp
void ReconcileInPlaceModifiersFromAssets(const ComposableCameraModifier::T_NodeModifier & Modifiers)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:148

---

#### ReconcileInPlaceModifiers { #reconcileinplacemodifiers-1 }

```cpp
void ReconcileInPlaceModifiers(const ComposableCameraModifier::T_NodeModifier & Modifiers, UComposableCameraModifierTransitionBase * TransitionOverride)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:151

---

#### BuildModifierDebugSnapshot { #buildmodifierdebugsnapshot-1 }

`const`

```cpp
void BuildModifierDebugSnapshot(TArray< FComposableCameraModifierPropertyDebugSnapshot > & Out) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:155

---

#### RegisterCameraAction { #registercameraaction-1 }

```cpp
void RegisterCameraAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:160

---

#### UnregisterCameraAction { #unregistercameraaction }

```cpp
void UnregisterCameraAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:161

---

#### RegisterNodeAction { #registernodeaction-1 }

```cpp
void RegisterNodeAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:162

---

#### UnregisterNodeAction { #unregisternodeaction }

```cpp
void UnregisterNodeAction(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:163

---

#### ClearActionBindings { #clearactionbindings }

```cpp
void ClearActionBindings()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:164

---

#### IsEvaluationActive { #isevaluationactive }

`const` `inline`

```cpp
inline bool IsEvaluationActive() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:168

---

#### IsTransient { #istransient-1 }

`const` `inline`

```cpp
inline bool IsTransient() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:169

---

#### IsFinished { #isfinished-1 }

`const` `inline`

```cpp
inline bool IsFinished() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:170

---

#### GetLifeTime { #getlifetime-1 }

`const` `inline`

```cpp
inline float GetLifeTime() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:171

---

#### GetRemainingLifeTime { #getremaininglifetime-1 }

`const` `inline`

```cpp
inline float GetRemainingLifeTime() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:172

---

#### GetResetGeneration { #getresetgeneration }

`const` `inline`

```cpp
inline uint64 GetResetGeneration() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:173

---

#### GetContextOwner { #getcontextowner }

`const` `inline`

```cpp
inline UObject * GetContextOwner() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:175

---

#### GetOwningCameraInstance { #getowningcamerainstance }

`const`

```cpp
UComposableCameraInstance * GetOwningCameraInstance() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:176

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager-1 }

`const` `inline`

```cpp
inline AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:177

---

#### GetWorld { #getworld-1 }

`const`

```cpp
UWorld * GetWorld() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:178

---

#### GetNodeByClass { #getnodebyclass-1 }

`const`

```cpp
UComposableCameraCameraNodeBase * GetNodeByClass(TSubclassOf< UComposableCameraCameraNodeBase > NodeClass) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:180

---

#### HasCameraNodeOfClass { #hascameranodeofclass }

`const`

```cpp
bool HasCameraNodeOfClass(TSubclassOf< UComposableCameraCameraNodeBase > NodeClass) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:181

---

#### GetNumCameraNodeSlots { #getnumcameranodeslots }

`const`

```cpp
int32 GetNumCameraNodeSlots() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:183

---

#### GetCameraNodeEvaluator { #getcameranodeevaluator }

`const`

```cpp
FComposableCameraNodeEvaluator * GetCameraNodeEvaluator(int32 NodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:184

---

#### GetCameraNodeTemplate { #getcameranodetemplate }

`const`

```cpp
const UComposableCameraCameraNodeBase * GetCameraNodeTemplate(int32 NodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:185

---

#### GetMutableCameraNodeUObject { #getmutablecameranodeuobject }

`const`

```cpp
UComposableCameraCameraNodeBase * GetMutableCameraNodeUObject(int32 NodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:186

---

#### EnsureCameraNodeEvaluatorForSlot { #ensurecameranodeevaluatorforslot }

```cpp
FComposableCameraNodeEvaluator * EnsureCameraNodeEvaluatorForSlot(int32 NodeIndex)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:187

---

#### GetNumComputeNodeSlots { #getnumcomputenodeslots }

`const`

```cpp
int32 GetNumComputeNodeSlots() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:189

---

#### GetComputeNodeEvaluator { #getcomputenodeevaluator }

`const`

```cpp
FComposableCameraNodeEvaluator * GetComputeNodeEvaluator(int32 ComputeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:190

---

#### GetComputeNodeTemplate { #getcomputenodetemplate }

`const`

```cpp
const UComposableCameraComputeNodeBase * GetComputeNodeTemplate(int32 ComputeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:191

---

#### IsCameraNodeMuted { #iscameranodemuted }

`const`

```cpp
bool IsCameraNodeMuted(int32 NodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:193

---

#### IsComputeNodeMuted { #iscomputenodemuted }

`const`

```cpp
bool IsComputeNodeMuted(int32 ComputeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:194

---

#### SetCameraNodeMuted { #setcameranodemuted }

```cpp
void SetCameraNodeMuted(int32 NodeIndex, bool bMuted)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:195

---

#### FindCameraNodeEvaluatorOfClass { #findcameranodeevaluatorofclass }

`const` `inline`

```cpp
template<typename EvaluatorType> inline EvaluatorType * FindCameraNodeEvaluatorOfClass(TSubclassOf< UComposableCameraCameraNodeBase > NodeClass) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:198

---

#### AddReferencedObjects { #addreferencedobjects-3 }

```cpp
void AddReferencedObjects(FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:230

---

#### DrawDebug { #drawdebug }

`const`

```cpp
void DrawDebug(UWorld * World, bool bDrawFrustum) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:233

---

#### DrawDebug { #drawdebug-1 }

`const`

```cpp
void DrawDebug(FComposableCameraDebugDrawSink & Draw, bool bDrawFrustum) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:234

---

#### DrawDebug2D { #drawdebug2d }

`const`

```cpp
void DrawDebug2D(UCanvas * Canvas, APlayerController * PC) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:235

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TWeakObjectPtr< UObject >` | [`ContextOwner`](#contextowner)  |  |
| TObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`CameraManager`](#cameramanager)  |  |

---

#### ContextOwner { #contextowner }

```cpp
TWeakObjectPtr< UObject > ContextOwner
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:335

---

#### CameraManager { #cameramanager }

```cpp
TObjectPtr< AComposableCameraPlayerCameraManager > CameraManager = nullptr
```

Type: TObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:336

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`ClearNodeDebugFlags`](#clearnodedebugflags)  |  |
| `void` | [`ReplayAppliedEffectiveModifiersToDataBlock`](#replayappliedeffectivemodifierstodatablock)  |  |
| `void` | [`ApplyOneShotModifiersToSlot`](#applyoneshotmodifierstoslot)  |  |
| `void` | [`RebuildEvaluatorLists`](#rebuildevaluatorlists)  |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`TickEvaluatorInternal`](#tickevaluatorinternal)  |  |
| `UObject *` | [`ResolveSubobjectOuter`](#resolvesubobjectouter) `const` |  |

---

#### ClearNodeDebugFlags { #clearnodedebugflags }

```cpp
void ClearNodeDebugFlags()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:318

---

#### ReplayAppliedEffectiveModifiersToDataBlock { #replayappliedeffectivemodifierstodatablock }

```cpp
void ReplayAppliedEffectiveModifiersToDataBlock(bool bNativeEvaluatorsOnly = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:325

---

#### ApplyOneShotModifiersToSlot { #applyoneshotmodifierstoslot }

```cpp
void ApplyOneShotModifiersToSlot(int32 NodeIndex, const ComposableCameraModifier::T_PropertyModifier & PropertyModifiers, bool bApplyNodeTemplateModifiers, bool bApplyLegacyBlueprintModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:326

---

#### RebuildEvaluatorLists { #rebuildevaluatorlists }

```cpp
void RebuildEvaluatorLists()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:331

---

#### TickEvaluatorInternal { #tickevaluatorinternal }

```cpp
FComposableCameraPose TickEvaluatorInternal(float DeltaTime, bool bPreserveInputPostProcess)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:332

---

#### ResolveSubobjectOuter { #resolvesubobjectouter }

`const`

```cpp
UObject * ResolveSubobjectOuter() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:333
