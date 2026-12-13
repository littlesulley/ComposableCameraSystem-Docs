
# UComposableCameraPatchTypeAsset { #ucomposablecamerapatchtypeasset }

```cpp
#include <ComposableCameraPatchTypeAsset.h>
```

```cpp
class UComposableCameraPatchTypeAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:47

> **Inherits:** [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset)

Data asset describing a Camera Patch type. A small, time-bounded, additively- composable overlay that reads upstream pose, applies a node graph, writes a modified pose. Authored in the same visual editor as [UComposableCameraTypeAsset](UComposableCameraTypeAsset.md#ucomposablecameratypeasset), with no schema change (PatchSystemProposal Section 5 / Section 16.8).

Subclasses [UComposableCameraTypeAsset](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) for type-safe API (AddPatch only accepts UComposableCameraPatchTypeAsset*) and a separate Content Browser factory. The graph schema, pin system, parameter / variable system, and runtime data-block layout are all inherited unchanged.

Patch-incompatible nodes are reported during asset validation through each node's GetPatchCompatibility() result. Incompatible nodes are build errors; caveat nodes are warnings shown on the graph node.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`DefaultEnterDuration`](#defaultenterduration) | `variable` | Declared here |
| [`DefaultExitDuration`](#defaultexitduration) | `variable` | Declared here |
| [`DefaultEaseType`](#defaulteasetype) | `variable` | Declared here |
| [`DefaultLayerIndex`](#defaultlayerindex) | `variable` | Declared here |
| [`DefaultSingleInstancePolicy`](#defaultsingleinstancepolicy) | `variable` | Declared here |
| [`DefaultExpirationType`](#defaultexpirationtype) | `variable` | Declared here |
| [`DefaultDuration`](#defaultduration) | `variable` | Declared here |
| [`RemainCondition`](#remaincondition) | `variable` | Declared here |
| [`CanRemain`](#canremain) | `function` | Declared here |
| [`CanRemain_Implementation`](#canremain_implementation) | `function` | Declared here |
| [`NodeTemplates`](UComposableCameraTypeAsset.md#nodetemplates) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`NodePinOverrides`](UComposableCameraTypeAsset.md#nodepinoverrides) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ComputeNodeTemplates`](UComposableCameraTypeAsset.md#computenodetemplates) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ComputeNodePinOverrides`](UComposableCameraTypeAsset.md#computenodepinoverrides) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ComputePinConnections`](UComposableCameraTypeAsset.md#computepinconnections) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ComputeExecutionOrder`](UComposableCameraTypeAsset.md#computeexecutionorder) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ComputeFullExecChain`](UComposableCameraTypeAsset.md#computefullexecchain) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`CameraTags`](UComposableCameraTypeAsset.md#cameratags) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`CameraTag`](UComposableCameraTypeAsset.md#cameratag) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`bDefaultPreserveCameraPose`](UComposableCameraTypeAsset.md#bdefaultpreservecamerapose) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`EnterTransition`](UComposableCameraTypeAsset.md#entertransition-1) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ExitTransition`](UComposableCameraTypeAsset.md#exittransition) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ExposedParameters`](UComposableCameraTypeAsset.md#exposedparameters) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`InternalVariables`](UComposableCameraTypeAsset.md#internalvariables) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ExposedVariables`](UComposableCameraTypeAsset.md#exposedvariables) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`PinConnections`](UComposableCameraTypeAsset.md#pinconnections) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ExecutionOrder`](UComposableCameraTypeAsset.md#executionorder) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`FullExecChain`](UComposableCameraTypeAsset.md#fullexecchain) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`CompiledVariableReads`](UComposableCameraTypeAsset.md#compiledvariablereads) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`PostLoad`](UComposableCameraTypeAsset.md#postload) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`GetEvaluationRevision`](UComposableCameraTypeAsset.md#getevaluationrevision) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`GetCompiledLayout`](UComposableCameraTypeAsset.md#getcompiledlayout) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`InstantiateCompiledDataBlock`](UComposableCameraTypeAsset.md#instantiatecompileddatablock) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`GetExposedParameters`](UComposableCameraTypeAsset.md#getexposedparameters) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`GetExposedParameterDefaultValue`](UComposableCameraTypeAsset.md#getexposedparameterdefaultvalue) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`BuildRuntimeDataLayout`](UComposableCameraTypeAsset.md#buildruntimedatalayout) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ApplyParameterInputs`](UComposableCameraTypeAsset.md#applyparameterinputs) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ApplyDelegateBindings`](UComposableCameraTypeAsset.md#applydelegatebindings) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ApplyDelegateBindingsToEvaluator`](UComposableCameraTypeAsset.md#applydelegatebindingstoevaluator) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`GetPrimaryAssetId`](UComposableCameraTypeAsset.md#getprimaryassetid) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`AddReferencedObjects`](UComposableCameraTypeAsset.md#addreferencedobjects-2) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`EvaluationRevision`](UComposableCameraTypeAsset.md#evaluationrevision) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`CachedCompiledLayout`](UComposableCameraTypeAsset.md#cachedcompiledlayout) | `variable` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`ApplyParameterBlockInternal`](UComposableCameraTypeAsset.md#applyparameterblockinternal) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`BuildRuntimeDataLayoutUncached`](UComposableCameraTypeAsset.md#buildruntimedatalayoutuncached) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |
| [`CompileRuntimeLayoutInternal`](UComposableCameraTypeAsset.md#compileruntimelayoutinternal) | `function` | Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset) |

### Inherited from [`UComposableCameraTypeAsset`](UComposableCameraTypeAsset.md#ucomposablecameratypeasset)

| Kind | Name | Description |
|------|------|-------------|
| `variable` | [`NodeTemplates`](UComposableCameraTypeAsset.md#nodetemplates)  | Flat list of node template UObjects owned by this asset. |
| `variable` | [`NodePinOverrides`](UComposableCameraTypeAsset.md#nodepinoverrides)  | Per-asset authoring overrides for the pins on each node template. |
| `variable` | [`ComputeNodeTemplates`](UComposableCameraTypeAsset.md#computenodetemplates)  | Flat list of compute node templates authored on this type asset. Hidden from Details for the same reason NodeTemplates is. The visual graph editor is the authoritative editing surface. |
| `variable` | [`ComputeNodePinOverrides`](UComposableCameraTypeAsset.md#computenodepinoverrides)  | Per-asset authoring overrides for the pins on each compute node template. Parallel array to ComputeNodeTemplates; same semantics as NodePinOverrides. Invariant: after any successful SyncToTypeAsset, ComputeNodePinOverrides.Num() == ComputeNodeTemplates.Num(). |
| `variable` | [`ComputePinConnections`](UComposableCameraTypeAsset.md#computepinconnections)  | Intra-compute-chain data wires. Same struct as PinConnections but the Source/Target node indices refer to ComputeNodeTemplates rather than NodeTemplates. Cross-chain data wires are disallowed by the schema, so this array never contains camera-node endpoints. |
| `variable` | [`ComputeExecutionOrder`](UComposableCameraTypeAsset.md#computeexecutionorder)  | Ordered list of compute node indices defining the BeginPlay execution chain, filtered to compute nodes only. This is a compute-node-only projection of ComputeFullExecChain (analogous to how ExecutionOrder is a camera-node-only projection of FullExecChain). Kept for backward compat with code paths that only care about node ordering. |
| `variable` | [`ComputeFullExecChain`](UComposableCameraTypeAsset.md#computefullexecchain)  | Full BeginPlay execution chain including both compute nodes and internal-variable Set operations, in exec-wire order. Parallel to FullExecChain but for the compute chain. |
| `variable` | [`CameraTags`](UComposableCameraTypeAsset.md#cameratags)  | Tags for this camera type. Propagated to spawned camera instances so modifiers can distinguish different cameras at runtime. Mirrors [AComposableCameraCameraBase::CameraTags](../actors/AComposableCameraCameraBase.md#cameratags-1). The TypeAsset carries them so designers don't need to subclass the camera in Blueprint just to set tags. |
| `variable` | [`CameraTag`](UComposableCameraTypeAsset.md#cameratag)  | Legacy single tag. Migrated into CameraTags during PostLoad. |
| `variable` | [`bDefaultPreserveCameraPose`](UComposableCameraTypeAsset.md#bdefaultpreservecamerapose)  | Whether cameras of this type preserve the previous camera's pose when resumed from the context stack (e.g., after a transient camera pops). Propagated to spawned camera instances. Mirrors [AComposableCameraCameraBase::bDefaultPreserveCameraPose](../actors/AComposableCameraCameraBase.md#bdefaultpreservecamerapose-1). |
| `variable` | [`EnterTransition`](UComposableCameraTypeAsset.md#entertransition-1)  | Optional enter transition. Used when this camera type becomes active. The full resolution chain is: |
| `variable` | [`ExitTransition`](UComposableCameraTypeAsset.md#exittransition)  | Optional exit transition. Used when leaving this camera type. Checked at priority 3 in the resolution chain (after the table, before the target's EnterTransition). Useful for cameras that must always leave with a specific transition regardless of what comes next (e.g., puzzle cameras, UI overlays). |
| `variable` | [`ExposedParameters`](UComposableCameraTypeAsset.md#exposedparameters)  | Parameters that callers provide when activating this camera type. |
| `variable` | [`InternalVariables`](UComposableCameraTypeAsset.md#internalvariables)  | Camera-level variables not exposed to callers but readable/writable by nodes. Used for cross-node communication and cross-frame state caching. |
| `variable` | [`ExposedVariables`](UComposableCameraTypeAsset.md#exposedvariables)  | Camera-level variables whose initial value may be overridden by the caller at activation time, but which are otherwise identical to internal variables. |
| `variable` | [`PinConnections`](UComposableCameraTypeAsset.md#pinconnections)  | Describes all data-pin connections between nodes. Each entry maps a target node's input pin to a source node's output pin. |
| `variable` | [`ExecutionOrder`](UComposableCameraTypeAsset.md#executionorder)  | Ordered list of node indices defining the execution chain, filtered down to camera nodes only. |
| `variable` | [`FullExecChain`](UComposableCameraTypeAsset.md#fullexecchain)  | Full execution chain including both camera nodes and internal-variable Set operations, in exec-wire order. |
| `variable` | [`CompiledVariableReads`](UComposableCameraTypeAsset.md#compiledvariablereads)  | Cooked runtime projection of Get-variable wires lowered from VariableNodes at Build/Save time. |
| `function` | [`PostLoad`](UComposableCameraTypeAsset.md#postload) `virtual` `override` |  |
| `function` | [`GetEvaluationRevision`](UComposableCameraTypeAsset.md#getevaluationrevision) `const` `inline` | Process-local invalidation for isolated Sequencer evaluators. Never an asset identity. |
| `function` | [`GetCompiledLayout`](UComposableCameraTypeAsset.md#getcompiledlayout) `const` | Return the up-to-date immutable compiled layout for fast activation and zero-lookup tick. |
| `function` | [`InstantiateCompiledDataBlock`](UComposableCameraTypeAsset.md#instantiatecompileddatablock) `const` | Fast activation path: initializes OutDataBlock from pre-baked SeedStorage + applies caller overrides. |
| `function` | [`GetExposedParameters`](UComposableCameraTypeAsset.md#getexposedparameters) `const` `inline` | Get the list of exposed parameters for K2Node / DataTable introspection. |
| `function` | [`GetExposedParameterDefaultValue`](UComposableCameraTypeAsset.md#getexposedparameterdefaultvalue) `const` | Resolve the effective default value for an exposed parameter. |
| `function` | [`BuildRuntimeDataLayout`](UComposableCameraTypeAsset.md#buildruntimedatalayout) `const` | Build a RuntimeDataBlock layout from this type asset's pin declarations, connections, exposed parameters, and internal variables. |
| `function` | [`ApplyParameterInputs`](UComposableCameraTypeAsset.md#applyparameterinputs) `const` | Refresh supplied exposed inputs on an existing evaluator. Internal variables and omitted exposed variables retain their runtime state. |
| `function` | [`ApplyDelegateBindings`](UComposableCameraTypeAsset.md#applydelegatebindings) `const` | Apply delegate bindings from the parameter block to DataBlock::DelegateBindings and any legacy UObject nodes. |
| `function` | [`ApplyDelegateBindingsToEvaluator`](UComposableCameraTypeAsset.md#applydelegatebindingstoevaluator) `const` |  |
| `function` | [`GetPrimaryAssetId`](UComposableCameraTypeAsset.md#getprimaryassetid) `virtual` `const` `override` |  |
| `function` | [`AddReferencedObjects`](UComposableCameraTypeAsset.md#addreferencedobjects-2) `static` |  |
| `variable` | [`EvaluationRevision`](UComposableCameraTypeAsset.md#evaluationrevision)  |  |
| `variable` | [`CachedCompiledLayout`](UComposableCameraTypeAsset.md#cachedcompiledlayout)  |  |
| `function` | [`ApplyParameterBlockInternal`](UComposableCameraTypeAsset.md#applyparameterblockinternal) `const` |  |
| `function` | [`BuildRuntimeDataLayoutUncached`](UComposableCameraTypeAsset.md#buildruntimedatalayoutuncached) `const` |  |
| `function` | [`CompileRuntimeLayoutInternal`](UComposableCameraTypeAsset.md#compileruntimelayoutinternal) `const` |  |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`DefaultEnterDuration`](#defaultenterduration)  | Fade-in duration used unless `bOverrideEnterDuration` is set. An explicit zero enters immediately. |
| `float` | [`DefaultExitDuration`](#defaultexitduration)  | Fade-out duration used unless `bOverrideExitDuration` is set. An explicit zero cuts immediately. |
| [`EComposableCameraPatchEase`](../enumerations/Enumerations.md#ecomposablecamerapatchease) | [`DefaultEaseType`](#defaulteasetype)  | Easing curve applied symmetrically to BOTH the enter and the exit ramp. Asset-only. See [EComposableCameraPatchEase](../enumerations/Enumerations.md#ecomposablecamerapatchease) doc comment for the rationale (no natural sentinel for an enum). |
| `int32` | [`DefaultLayerIndex`](#defaultlayerindex)  | Default composition order. Lower runs earlier (matches GameplayCameras' StackOrder). Per-AddPatch override available via [FComposableCameraPatchActivateParams::bOverrideLayerIndex](../structs/FComposableCameraPatchActivateParams.md#boverridelayerindex) |
| [`EComposableCameraPatchSingleInstancePolicy`](../enumerations/Enumerations.md#ecomposablecamerapatchsingleinstancepolicy) | [`DefaultSingleInstancePolicy`](#defaultsingleinstancepolicy)  | Default concurrency policy when multiple activations of this Patch asset overlap on the same PatchManager. |
| `uint8` | [`DefaultExpirationType`](#defaultexpirationtype)  | Default expiration channels. Bitmask of [EComposableCameraPatchExpirationType](../enumerations/Enumerations.md#ecomposablecamerapatchexpirationtype). When `bOverrideExpirationType` is set, the supplied mask replaces the default even if it is zero. |
| `float` | [`DefaultDuration`](#defaultduration)  | Active time in seconds unless `bOverrideDuration` is set. With the Duration channel enabled, `AddPatch` requires a finite, positive value. |
| TObjectPtr< [`UComposableCameraPatchConditionBase`](../uobjects-other/UComposableCameraPatchConditionBase.md#ucomposablecamerapatchconditionbase) > | [`RemainCondition`](#remaincondition)  | Optional instanced Blueprint/C++ condition evaluated each Active frame when the Condition expiration channel is enabled. |

---

#### DefaultEnterDuration { #defaultenterduration }

```cpp
float DefaultEnterDuration = 0.25f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:54

Fade-in duration used unless `bOverrideEnterDuration` is set. An explicit zero enters immediately.

---

#### DefaultExitDuration { #defaultexitduration }

```cpp
float DefaultExitDuration = 0.25f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:58

Fade-out duration used unless `bOverrideExitDuration` is set. An explicit zero cuts immediately.

---

#### DefaultEaseType { #defaulteasetype }

```cpp
EComposableCameraPatchEase DefaultEaseType = EComposableCameraPatchEase::EaseInOut
```

Type: [`EComposableCameraPatchEase`](../enumerations/Enumerations.md#ecomposablecamerapatchease)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:64

Easing curve applied symmetrically to BOTH the enter and the exit ramp. Asset-only. See [EComposableCameraPatchEase](../enumerations/Enumerations.md#ecomposablecamerapatchease) doc comment for the rationale (no natural sentinel for an enum).

---

#### DefaultLayerIndex { #defaultlayerindex }

```cpp
int32 DefaultLayerIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:70

Default composition order. Lower runs earlier (matches GameplayCameras' StackOrder). Per-AddPatch override available via [FComposableCameraPatchActivateParams::bOverrideLayerIndex](../structs/FComposableCameraPatchActivateParams.md#boverridelayerindex)

* LayerIndex.

---

#### DefaultSingleInstancePolicy { #defaultsingleinstancepolicy }

```cpp
EComposableCameraPatchSingleInstancePolicy DefaultSingleInstancePolicy = EComposableCameraPatchSingleInstancePolicy::AllowMultiple
```

Type: [`EComposableCameraPatchSingleInstancePolicy`](../enumerations/Enumerations.md#ecomposablecamerapatchsingleinstancepolicy)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:74

Default concurrency policy when multiple activations of this Patch asset overlap on the same PatchManager.

---

#### DefaultExpirationType { #defaultexpirationtype }

```cpp
uint8 DefaultExpirationType = static_cast<uint8>(EComposableCameraPatchExpirationType::Duration)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:81

Default expiration channels. Bitmask of [EComposableCameraPatchExpirationType](../enumerations/Enumerations.md#ecomposablecamerapatchexpirationtype). When `bOverrideExpirationType` is set, the supplied mask replaces the default even if it is zero.

---

#### DefaultDuration { #defaultduration }

```cpp
float DefaultDuration = 1.0f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:87

Active time in seconds unless `bOverrideDuration` is set. With the Duration channel enabled, `AddPatch` requires a finite, positive value.

---

#### RemainCondition { #remaincondition }

```cpp
TObjectPtr< UComposableCameraPatchConditionBase > RemainCondition
```

Type: TObjectPtr< [`UComposableCameraPatchConditionBase`](../uobjects-other/UComposableCameraPatchConditionBase.md#ucomposablecamerapatchconditionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:91

Optional instanced Blueprint/C++ condition evaluated each Active frame when the Condition expiration channel is enabled.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`CanRemain`](#canremain)  | Fallback for the Condition channel when the active Patch has no valid `RemainCondition` instance. Returning false starts the exit fade. |
| `bool` | [`CanRemain_Implementation`](#canremain_implementation) `virtual` `inline` |  |

---

#### CanRemain { #canremain }

```cpp
bool CanRemain(float DeltaTime, const FComposableCameraPose & UpstreamPose)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:110

Fallback for the Condition channel when the active Patch has no valid `RemainCondition` instance. Returning false starts the exit fade.

Signature mirrors [UComposableCameraActionBase::CanExecute](../actions/UComposableCameraActionBase.md#canexecute) (PatchSystemProposal Section 16.10). Same param shape, same BlueprintNativeEvent idiom. UpstreamPose is the pose this Patch would act on (output of the tree evaluation and all lower-layer Patches this frame); inspect it to write conditions like "stop
when the player is looking below the horizon" or "stop when FOV drops below 30 deg".

The default implementation returns true. Assign a [condition object](../uobjects-other/UComposableCameraPatchConditionBase.md) to keep condition state separate for each activation.

---

#### CanRemain_Implementation { #canremain_implementation }

`virtual` `inline`

```cpp
virtual inline bool CanRemain_Implementation(float DeltaTime, const FComposableCameraPose & UpstreamPose)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:111
