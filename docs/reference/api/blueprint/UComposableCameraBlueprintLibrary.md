
# UComposableCameraBlueprintLibrary { #ucomposablecamerablueprintlibrary }

```cpp
#include <ComposableCameraBlueprintLibrary.h>
```

```cpp
class UComposableCameraBlueprintLibrary
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:33

> **Inherits:** `UBlueprintFunctionLibrary`

Blueprint library.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`DECLARE_FUNCTION`](#declare_function-4)  |  |

---

#### DECLARE_FUNCTION { #declare_function-4 }

```cpp
DECLARE_FUNCTION(execSetParameterBlockValue)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:422

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateComposableCameraFromTypeAsset`](#activatecomposablecamerafromtypeasset) `static` | Activate a composable camera from a Camera Type Asset (data-driven workflow). <br/> |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateComposableCameraFromDataTable`](#activatecomposablecamerafromdatatable) `static` | Activate a composable camera from a DataTable row. |
| [`UAsyncPlayCutsceneSequence`](../uobjects-other/UAsyncPlayCutsceneSequence.md#uasyncplaycutscenesequence) * | [`PlayCutsceneSequence`](#playcutscenesequence) `static` | Create and register a PlayCutsceneSequence action. Does NOT call Activate(). |
| `void` | [`TerminateCurrentCamera`](#terminatecurrentcamera) `static` | Terminate the current camera - pops the active (top) context off the stack. The previous context resumes with an optional transition. Cannot pop the base context. |
| `void` | [`PopCameraContext`](#popcameracontext) `static` | Pop a specific camera context by name. If this is the active context, the previous context resumes with an optional transition. Cannot pop the base context if it is the last one remaining. |
| `int32` | [`GetCameraContextStackDepth`](#getcameracontextstackdepth) `static` | Get the current depth of the camera context stack. |
| `FName` | [`GetActiveContextName`](#getactivecontextname-1) `static` | Get the name of the currently active (top) context. |
| `void` | [`AddModifier`](#addmodifier-1) `static` | Add a modifier data asset. The Add Camera Modifier K2 node is the palette entry; this internal function remains available to existing Blueprint nodes and C++. |
| `void` | [`RemoveModifier`](#removemodifier-1) `static` | Remove a modifier data asset. |
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`AddAction`](#addaction) `static` | Add a camera action. Each call creates a separate instance. |
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`AddActionFromAsset`](#addactionfromasset) `static` | Add a duplicated Action template with caller values applied before registration. The custom K2 node supplies typed pins; this raw entry accepts C++ blocks. |
| `void` | [`RemoveActionInstance`](#removeactioninstance) `static` | Remove one instance by the handle returned from AddAction/AddActionFromAsset. |
| `void` | [`ExpireAction`](#expireaction-1) `static` | Expire a camera action. |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetComposableCameraPlayerCameraManager`](#getcomposablecameraplayercameramanager) `static` | Get player camera manager and cast it to ComposableCameraPlayerCameraManager. Can be null if it's not the type. |
| [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) * | [`AddCameraPatch`](#addcamerapatch) `static` | Add a Camera Patch on the active context's Director, or on a named context if ContextName is non-None. |
| `void` | [`RequestCameraPatchThisFrame`](#requestcamerapatchthisframe) `static` | Frame-polled continuous Camera Patch request (expanded from UK2Node_RequestCameraPatchThisFrame). Keeps a single frame-polled Patch instance alive as long as called each frame and automatically fades it out via ExitDuration on the first frame it is no longer requested. |
| `float` | [`ComputeWorldCameraPatchAttenuation`](#computeworldcamerapatchattenuation) `static` | Compute radial distance attenuation [0..1] for a spatial world Camera Patch / shake. |
| `int32` | [`AddWorldCameraPatch`](#addworldcamerapatch) `static` | Trigger a radially distance-attenuated Camera Patch on all local ComposableCameraPlayerCameraManagers within OuterRadius of Epicenter (expanded from UK2Node_AddWorldCameraPatch). Each accepted listener samples distance to this fixed epicenter every frame. At or beyond OuterRadius the effect is silent. Returning before expiration restores the current falloff. Attaches to each affected player's GlobalPatchManager so world shakes survive context switches. |
| `int32` | [`AddWorldCameraPatchAndGetHandles`](#addworldcamerapatchandgethandles) `static` | K2 expansion for callers that use the handles. Count-only calls skip collecting the array. |
| `int32` | [`AddWorldCameraPatchWithHandles`](#addworldcamerapatchwithhandles) `static` | Optionally collect a handle for each accepted local player. Keep the handles in GC-tracked storage for later use with [ExpireWorldCameraPatch](#expireworldcamerapatch). |
| `void` | [`ExpireCameraPatch`](#expirecamerapatch) `static` | Start the exit ramp for the instance identified by the handle. Apply removes the instance after it expires. |
| `void` | [`ExpireWorldCameraPatch`](#expireworldcamerapatch) `static` | Stop the world patches in a saved Patch Handles array from Add World Camera Patch. Each handle follows the instance on its original player, even outside the radius. Empty, expired, ignored and non-world handles are safe to pass. |
| `void` | [`ExpireAllPatchesOnContext`](#expireallpatchesoncontext) `static` | Soft-expire every active Patch on the named context's Director. Each Patch flips to Exiting via its normal envelope ramp - mid-Entering patches fade out from their current alpha rather than popping to 1 first. Already-Exiting / Expired patches are left alone (idempotent). |
| `bool` | [`IsPatchActive`](#ispatchactive) `static` | True iff the handle's instance is still alive AND in Entering / Active phase. |
| [`EComposableCameraPatchPhase`](../enumerations/Enumerations.md#ecomposablecamerapatchphase) | [`GetPatchPhase`](#getpatchphase) `static` | Current lifecycle phase. Returns Expired when the handle is stale. |
| `float` | [`GetPatchAlpha`](#getpatchalpha) `static` | Current envelope alpha [0..1]. Returns 0 when the handle is stale. |
| `float` | [`GetPatchElapsedTime`](#getpatchelapsedtime) `static` | Cumulative time spent in Active phase (seconds). The Duration channel fires when this reaches the Patch's resolved Duration. Returns 0 for a stale handle or a Patch that hasn't reached Active yet. |
| `void` | [`SetParameterBlockValue`](#setparameterblockvalue) `static` | Custom thunk function for setting a single value in a ParameterBlock. Used internally by UK2Node_ActivateComposableCamera to fill the parameter block at compile time. |
| `FVector` | [`MakeLiteralVector`](#makeliteralvector) `static` |  |
| `FVector4` | [`MakeLiteralVector4`](#makeliteralvector4) `static` |  |
| `FVector2D` | [`MakeLiteralVector2D`](#makeliteralvector2d) `static` |  |
| `FRotator` | [`MakeLiteralRotator`](#makeliteralrotator) `static` |  |
| `FTransform` | [`MakeLiteralTransform`](#makeliteraltransform) `static` |  |
| `UObject *` | [`MakeLiteralObject`](#makeliteralobject) `static` |  |
| `FName` | [`MakeLiteralName`](#makeliteralname) `static` |  |
| `uint8` | [`MakeLiteralByte`](#makeliteralbyte) `static` |  |
| `void` | [`SetParameterBlockBool`](#setparameterblockbool) `static` |  |
| `void` | [`SetParameterBlockInt32`](#setparameterblockint32) `static` |  |
| `void` | [`SetParameterBlockFloat`](#setparameterblockfloat) `static` |  |
| `void` | [`SetParameterBlockDouble`](#setparameterblockdouble) `static` |  |
| `void` | [`SetParameterBlockName`](#setparameterblockname) `static` |  |
| `void` | [`SetParameterBlockVector2D`](#setparameterblockvector2d) `static` |  |
| `void` | [`SetParameterBlockVector`](#setparameterblockvector) `static` |  |
| `void` | [`SetParameterBlockVector4`](#setparameterblockvector4) `static` |  |
| `void` | [`SetParameterBlockRotator`](#setparameterblockrotator) `static` |  |
| `void` | [`SetParameterBlockTransform`](#setparameterblocktransform) `static` |  |
| `void` | [`SetParameterBlockFloatInterval`](#setparameterblockfloatinterval) `static` |  |
| `void` | [`SetParameterBlockActor`](#setparameterblockactor) `static` |  |
| `void` | [`SetParameterBlockObject`](#setparameterblockobject) `static` |  |
| `void` | [`ResetParameterBlock`](#resetparameterblock) `static` |  |
| `void` | [`SetParameterBlockStructFromString`](#setparameterblockstructfromstring) `static` |  |

---

#### ActivateComposableCameraFromTypeAsset { #activatecomposablecamerafromtypeasset }

`static`

```cpp
static UComposableCameraInstance * ActivateComposableCameraFromTypeAsset(const UObject * WorldContextObject, int32 PlayerIndex, UComposableCameraTypeAsset * CameraTypeAsset, FName ContextName, UComposableCameraTransitionDataAsset * TransitionOverride, FComposableCameraParameterBlock Parameters, FComposableCameraActivateParams ActivationParams)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:57

Activate a composable camera from a Camera Type Asset (data-driven workflow). <br/>
The type asset defines the node composition, exposed parameters, internal variables, and default transition. <br/>
 This function is hidden from the Blueprint palette because designers should author activation calls through UK2Node_ActivateComposableCamera instead - that K2 node generates a typed pin per exposed parameter and expands into this call at compile time. Exposing the raw [FComposableCameraParameterBlock](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) form in the BP menu would create a second, untyped, strictly worse workflow alongside the K2 node.

**Returns**

The activated camera instance.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerIndex` | `int32` | Player index (0 for single player). <br/> |
| `CameraTypeAsset` | [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) * | The camera type data asset to instantiate. <br/> |
| `ContextName` | `FName` | Optional context name. If valid, the camera activates in the specified context (auto-pushing if needed). If NAME_None, activates in the current active context. <br/> |
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition. If nullptr, the type asset's EnterTransition is used. <br/> |
| `Parameters` | [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | Parameter block with exposed parameter values for this camera type. <br/> |
| `ActivationParams` | [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) | Parameters to define transient, lifetime, and pose preservation behavior. <br/> |

---

#### ActivateComposableCameraFromDataTable { #activatecomposablecamerafromdatatable }

`static`

```cpp
static UComposableCameraInstance * ActivateComposableCameraFromDataTable(const UObject * WorldContextObject, int32 PlayerIndex, UDataTable * DataTable, FName RowName, FComposableCameraParameterBlock OverrideParameters)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:98

Activate a composable camera from a DataTable row.

The row is expected to be of type [FComposableCameraParameterTableRow](../structs/FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow). The row's CameraType is sync-loaded and its Parameters.Values map is parsed via [FComposableCameraParameterBlock::ApplyStringValue](../structs/FComposableCameraParameterBlock.md#applystringvalue) using the type's exposed parameters. Parse failures are logged to LogComposableCameraSystem and fall back to the node pin's authored default so activation never refuses to proceed on a single bad cell; parameters with no valid source at all end up at the runtime data block's zero-initialized default.

If OverrideParameters is non-empty, its entries take precedence over the row-parsed values - an override entry for a given name replaces the row value entirely. This is how the K2 node's "Add Override Pin" feature works: the row provides the base configuration, and the override block carries per-call-site adjustments authored on the K2 node's dynamic pins.

This function is hidden from the Blueprint palette because designers should author DataTable-driven activation calls through UK2Node_ActivateComposableCameraFromDataTable instead - that K2 node provides a row-struct-filtered DataTable asset picker and a live row-name dropdown, and expands into this call at compile time.

**Returns**

The activated camera instance, or nullptr on failure.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. |
| `PlayerIndex` | `int32` | Player index (0 for single player). |
| `DataTable` | `UDataTable *` | DataTable asset containing the row. |
| `RowName` | `FName` | Name of the row to activate. The row's ActivationParams struct is used directly. |
| `OverrideParameters` | [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | Optional per-call-site overrides that take precedence over the row's string-map values. |

---

#### PlayCutsceneSequence { #playcutscenesequence }

`static`

```cpp
static UAsyncPlayCutsceneSequence * PlayCutsceneSequence(UObject * WorldContextObject, ULevelSequence * InLevelSequence, FName ContextName, UComposableCameraTransitionDataAsset * EnterTransition = nullptr, FMovieSceneSequencePlaybackSettings PlaybackSettings = FMovieSceneSequencePlaybackSettings())
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:118

Create and register a PlayCutsceneSequence action. Does NOT call Activate().

This is BlueprintInternalUseOnly because the Blueprint entry point is UK2Node_PlayCutsceneSequence, which calls this function in its ExpandNode and then binds delegates + calls Activate() as separate expansion steps.

The factory lives here (not on [UAsyncPlayCutsceneSequence](../uobjects-other/UAsyncPlayCutsceneSequence.md#uasyncplaycutscenesequence)) to prevent UK2Node_AsyncAction from auto-registering a second, broken async node.

---

#### TerminateCurrentCamera { #terminatecurrentcamera }

`static`

```cpp
static void TerminateCurrentCamera(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager = nullptr, UComposableCameraTransitionDataAsset * TransitionOverride = nullptr, FComposableCameraActivateParams ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:133

Terminate the current camera - pops the active (top) context off the stack. The previous context resumes with an optional transition. Cannot pop the base context.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition. If nullptr, falls back to the resume camera's EnterTransition. <br/> |
| `ActivationParams` | [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) | Optional activation params for the resume camera. |

---

#### PopCameraContext { #popcameracontext }

`static`

```cpp
static void PopCameraContext(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager, FName ContextName, UComposableCameraTransitionDataAsset * TransitionOverride = nullptr, FComposableCameraActivateParams ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:149

Pop a specific camera context by name. If this is the active context, the previous context resumes with an optional transition. Cannot pop the base context if it is the last one remaining.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |
| `ContextName` | `FName` | The name identifying which context to pop. <br/> |
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition. If nullptr, falls back to the resume camera's EnterTransition. <br/> |
| `ActivationParams` | [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) | Optional activation params for the resume camera. |

---

#### GetCameraContextStackDepth { #getcameracontextstackdepth }

`static`

```cpp
static int32 GetCameraContextStackDepth(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:162

Get the current depth of the camera context stack.

**Returns**

The number of contexts on the stack (1 = base context only).

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |

---

#### GetActiveContextName { #getactivecontextname-1 }

`static`

```cpp
static FName GetActiveContextName(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:172

Get the name of the currently active (top) context.

**Returns**

The active context's name.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | Optional player camera manager (auto-resolves Player 0 when nullptr). <br/> |

---

#### AddModifier { #addmodifier-1 }

`static`

```cpp
static void AddModifier(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:183

Add a modifier data asset. The Add Camera Modifier K2 node is the palette entry; this internal function remains available to existing Blueprint nodes and C++.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |
| `ModifierAsset` | [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) * | Data asset for modifiers to add. |

---

#### RemoveModifier { #removemodifier-1 }

`static`

```cpp
static void RemoveModifier(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraNodeModifierDataAsset * ModifierAsset)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:191

Remove a modifier data asset.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |
| `ModifierAsset` | [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) * | Data asset for modifiers to remove. |

---

#### AddAction { #addaction }

`static`

```cpp
static UComposableCameraActionBase * AddAction(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager, TSubclassOf< UComposableCameraActionBase > ActionClass, bool bOnlyForCurrentCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:200

Add a camera action. Each call creates a separate instance.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |
| `ActionClass` | TSubclassOf< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > | The class of action you want to add. <br/> |
| `bOnlyForCurrentCamera` | `bool` | If true, bind only to the current camera; it may keep ticking as a blend source. |

---

#### AddActionFromAsset { #addactionfromasset }

`static`

```cpp
static UComposableCameraActionBase * AddActionFromAsset(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraActionTypeAsset * ActionAsset, bool bOnlyForCurrentCamera, const FComposableCameraParameterBlock & Parameters)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:206

Add a duplicated Action template with caller values applied before registration. The custom K2 node supplies typed pins; this raw entry accepts C++ blocks.

---

#### RemoveActionInstance { #removeactioninstance }

`static`

```cpp
static void RemoveActionInstance(UComposableCameraActionBase * Action)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:215

Remove one instance by the handle returned from AddAction/AddActionFromAsset.

---

#### ExpireAction { #expireaction-1 }

`static`

```cpp
static void ExpireAction(const UObject * WorldContextObject, AComposableCameraPlayerCameraManager * PlayerCameraManager, TSubclassOf< UComposableCameraActionBase > ActionClass)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:223

Expire a camera action.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `WorldContextObject` | `const UObject *` | World context object. <br/> |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The player camera manager, must be a ComposableCameraPlayerCameraManager. <br/> |
| `ActionClass` | TSubclassOf< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > | The class of action you want to expire. |

---

#### GetComposableCameraPlayerCameraManager { #getcomposablecameraplayercameramanager }

`static`

```cpp
static AComposableCameraPlayerCameraManager * GetComposableCameraPlayerCameraManager(const UObject * WorldContextObject, int Index = 0)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:229

Get player camera manager and cast it to ComposableCameraPlayerCameraManager. Can be null if it's not the type.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `Index` | `int` | Player index. |

---

#### AddCameraPatch { #addcamerapatch }

`static`

```cpp
static UComposableCameraPatchHandle * AddCameraPatch(const UObject * WorldContextObject, int32 PlayerIndex, UComposableCameraPatchTypeAsset * PatchAsset, FName ContextName, FComposableCameraPatchActivateParams Params, FComposableCameraParameterBlock Parameters)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:269

Add a Camera Patch on the active context's Director, or on a named context if ContextName is non-None.

Hidden from the Blueprint palette - designers should author this through UK2Node_AddCameraPatch, which generates a typed pin per exposed parameter / exposed variable on the chosen Patch asset and expands into this call at compile time.

**Returns**

A handle to the added Patch (nullptr on rejection - see log warning for the reason).

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `PlayerIndex` | `int32` | Player index (0 for single player). Resolved to a UComposableCameraPlayerCameraManager via GetComposableCameraPlayerCameraManager - matches ActivateComposableCameraFromTypeAsset's PlayerIndex surface so the two K2 nodes feel like siblings. |
| `PatchAsset` | [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset) * | The Patch type asset (a subclass of CameraTypeAsset). |
| `ContextName` | `FName` | NAME_None -> target the current active context (the common case). Otherwise the context with that name must already be on the stack - the patch attaches to THAT context's Director, even if it is currently buried below the active context. Patches on a buried context tick (their Director's Evaluate still runs) but are not user-visible until the context returns to the top - useful for staging gameplay overlays while a cutscene is playing. |
| `Params` | [`FComposableCameraPatchActivateParams`](../structs/FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams) | Envelope / lifetime / composition activation parameters; see [FComposableCameraPatchActivateParams](../structs/FComposableCameraPatchActivateParams.md#fcomposablecamerapatchactivateparams) docs for sentinels. |
| `Parameters` | [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) | Exposed-parameter / exposed-variable values for the Patch evaluator. Same keyspace as the block accepted by ActivateComposableCameraFromTypeAsset. |

---

#### RequestCameraPatchThisFrame { #requestcamerapatchthisframe }

`static`

```cpp
static void RequestCameraPatchThisFrame(const UObject * WorldContextObject, int32 PlayerIndex, UComposableCameraPatchTypeAsset * PatchAsset, FName ContextName, bool bGlobalPatch, FComposableCameraPatchActivateParams Params, FComposableCameraParameterBlock Parameters)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:283

Frame-polled continuous Camera Patch request (expanded from UK2Node_RequestCameraPatchThisFrame). Keeps a single frame-polled Patch instance alive as long as called each frame and automatically fades it out via ExitDuration on the first frame it is no longer requested.

---

#### ComputeWorldCameraPatchAttenuation { #computeworldcamerapatchattenuation }

`static`

```cpp
static float ComputeWorldCameraPatchAttenuation(FVector Epicenter, FVector ListenerLocation, float InnerRadius, float OuterRadius, float Falloff = 1.0f)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:296

Compute radial distance attenuation [0..1] for a spatial world Camera Patch / shake.

---

#### AddWorldCameraPatch { #addworldcamerapatch }

`static`

```cpp
static int32 AddWorldCameraPatch(const UObject * WorldContextObject, UComposableCameraPatchTypeAsset * PatchAsset, FVector Epicenter, float InnerRadius, float OuterRadius, float Falloff, bool bOrientTowardsEpicenter, FComposableCameraPatchActivateParams Params, FComposableCameraParameterBlock Parameters)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:313

Trigger a radially distance-attenuated Camera Patch on all local ComposableCameraPlayerCameraManagers within OuterRadius of Epicenter (expanded from UK2Node_AddWorldCameraPatch). Each accepted listener samples distance to this fixed epicenter every frame. At or beyond OuterRadius the effect is silent. Returning before expiration restores the current falloff. Attaches to each affected player's GlobalPatchManager so world shakes survive context switches.

**Returns**

Number of local players within range that received the Patch.

---

#### AddWorldCameraPatchAndGetHandles { #addworldcamerapatchandgethandles }

`static`

```cpp
static int32 AddWorldCameraPatchAndGetHandles(const UObject * WorldContextObject, UComposableCameraPatchTypeAsset * PatchAsset, FVector Epicenter, float InnerRadius, float OuterRadius, float Falloff, bool bOrientTowardsEpicenter, FComposableCameraPatchActivateParams Params, FComposableCameraParameterBlock Parameters, TArray< UComposableCameraPatchHandle * > & PatchHandles)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:326

K2 expansion for callers that use the handles. Count-only calls skip collecting the array.

---

#### AddWorldCameraPatchWithHandles { #addworldcamerapatchwithhandles }

`static`

```cpp
static int32 AddWorldCameraPatchWithHandles(const UObject * WorldContextObject, UComposableCameraPatchTypeAsset * PatchAsset, const FVector & Epicenter, float InnerRadius, float OuterRadius, float Falloff, bool bOrientTowardsEpicenter, const FComposableCameraPatchActivateParams & Params, const FComposableCameraParameterBlock & Parameters, TArray< UComposableCameraPatchHandle * > * OutSpawnedHandles)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:339

Optionally collect a handle for each accepted local player. Keep the handles in GC-tracked storage for later use with [ExpireWorldCameraPatch](#expireworldcamerapatch).

---

#### ExpireCameraPatch { #expirecamerapatch }

`static`

```cpp
static void ExpireCameraPatch(UComposableCameraPatchHandle * Handle, float ExitDurationOverride = -1.f)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:360

Start the exit ramp for the instance identified by the handle. Apply removes the instance after it expires.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `Handle` | [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) * | Handle from Add Camera Patch or one element of Add World Camera Patch's Patch Handles. |
| `ExitDurationOverride` | `float` | < 0 -> use the Patch's authored ExitDuration. >= 0 replaces the per-Patch ExitDuration (pass 0 for an instant cut-off). |

---

#### ExpireWorldCameraPatch { #expireworldcamerapatch }

`static`

```cpp
static void ExpireWorldCameraPatch(const TArray< UComposableCameraPatchHandle * > & PatchHandles, float ExitDurationOverride = -1.f)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:371

Stop the world patches in a saved Patch Handles array from Add World Camera Patch. Each handle follows the instance on its original player, even outside the radius. Empty, expired, ignored and non-world handles are safe to pass.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `PatchHandles` | const TArray< [`UComposableCameraPatchHandle`](../uobjects-other/UComposableCameraPatchHandle.md#ucomposablecamerapatchhandle) * > & | Save the array from Add World Camera Patch to stop those instances later. |
| `ExitDurationOverride` | `float` | Negative uses each patch's exit duration. Zero stops immediately. |

---

#### ExpireAllPatchesOnContext { #expireallpatchesoncontext }

`static`

```cpp
static void ExpireAllPatchesOnContext(const UObject * WorldContextObject, int32 PlayerIndex, FName ContextName, float ExitDurationOverride = -1.f)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:383

Soft-expire every active Patch on the named context's Director. Each Patch flips to Exiting via its normal envelope ramp - mid-Entering patches fade out from their current alpha rather than popping to 1 first. Already-Exiting / Expired patches are left alone (idempotent).

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ContextName` | `FName` | The context whose Director's PatchManager to sweep. NAME_None -> active context. |
| `ExitDurationOverride` | `float` | < 0 -> each patch keeps its own ExitDuration. >= 0 replaces every patch's ExitDuration uniformly. |

---

#### IsPatchActive { #ispatchactive }

`static`

```cpp
static bool IsPatchActive(const UComposableCameraPatchHandle * Handle)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:398

True iff the handle's instance is still alive AND in Entering / Active phase.

---

#### GetPatchPhase { #getpatchphase }

`static`

```cpp
static EComposableCameraPatchPhase GetPatchPhase(const UComposableCameraPatchHandle * Handle)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:402

Current lifecycle phase. Returns Expired when the handle is stale.

---

#### GetPatchAlpha { #getpatchalpha }

`static`

```cpp
static float GetPatchAlpha(const UComposableCameraPatchHandle * Handle)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:406

Current envelope alpha [0..1]. Returns 0 when the handle is stale.

---

#### GetPatchElapsedTime { #getpatchelapsedtime }

`static`

```cpp
static float GetPatchElapsedTime(const UComposableCameraPatchHandle * Handle)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:412

Cumulative time spent in Active phase (seconds). The Duration channel fires when this reaches the Patch's resolved Duration. Returns 0 for a stale handle or a Patch that hasn't reached Active yet.

---

#### SetParameterBlockValue { #setparameterblockvalue }

`static`

```cpp
static void SetParameterBlockValue(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, const int32 & Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:421

Custom thunk function for setting a single value in a ParameterBlock. Used internally by UK2Node_ActivateComposableCamera to fill the parameter block at compile time.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ParameterBlock` | [`FComposableCameraParameterBlock`](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) & | The parameter block to modify. |
| `ParameterName` | `FName` | The parameter name key. |
| `Value` | `const int32 &` | The value to set (type-erased via CustomStructureParam). |

---

#### MakeLiteralVector { #makeliteralvector }

`static`

```cpp
static FVector MakeLiteralVector(FVector Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:425

---

#### MakeLiteralVector4 { #makeliteralvector4 }

`static`

```cpp
static FVector4 MakeLiteralVector4(FVector4 Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:428

---

#### MakeLiteralVector2D { #makeliteralvector2d }

`static`

```cpp
static FVector2D MakeLiteralVector2D(FVector2D Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:431

---

#### MakeLiteralRotator { #makeliteralrotator }

`static`

```cpp
static FRotator MakeLiteralRotator(FRotator Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:434

---

#### MakeLiteralTransform { #makeliteraltransform }

`static`

```cpp
static FTransform MakeLiteralTransform(FTransform Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:437

---

#### MakeLiteralObject { #makeliteralobject }

`static`

```cpp
static UObject * MakeLiteralObject(UObject * Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:440

---

#### MakeLiteralName { #makeliteralname }

`static`

```cpp
static FName MakeLiteralName(FName Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:443

---

#### MakeLiteralByte { #makeliteralbyte }

`static`

```cpp
static uint8 MakeLiteralByte(uint8 Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:446

---

#### SetParameterBlockBool { #setparameterblockbool }

`static`

```cpp
static void SetParameterBlockBool(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, bool Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:466

---

#### SetParameterBlockInt32 { #setparameterblockint32 }

`static`

```cpp
static void SetParameterBlockInt32(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, int32 Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:469

---

#### SetParameterBlockFloat { #setparameterblockfloat }

`static`

```cpp
static void SetParameterBlockFloat(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, float Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:472

---

#### SetParameterBlockDouble { #setparameterblockdouble }

`static`

```cpp
static void SetParameterBlockDouble(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, double Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:475

---

#### SetParameterBlockName { #setparameterblockname }

`static`

```cpp
static void SetParameterBlockName(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FName Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:478

---

#### SetParameterBlockVector2D { #setparameterblockvector2d }

`static`

```cpp
static void SetParameterBlockVector2D(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FVector2D Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:481

---

#### SetParameterBlockVector { #setparameterblockvector }

`static`

```cpp
static void SetParameterBlockVector(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FVector Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:484

---

#### SetParameterBlockVector4 { #setparameterblockvector4 }

`static`

```cpp
static void SetParameterBlockVector4(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FVector4 Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:487

---

#### SetParameterBlockRotator { #setparameterblockrotator }

`static`

```cpp
static void SetParameterBlockRotator(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FRotator Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:490

---

#### SetParameterBlockTransform { #setparameterblocktransform }

`static`

```cpp
static void SetParameterBlockTransform(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FTransform Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:493

---

#### SetParameterBlockFloatInterval { #setparameterblockfloatinterval }

`static`

```cpp
static void SetParameterBlockFloatInterval(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, FFloatInterval Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:496

---

#### SetParameterBlockActor { #setparameterblockactor }

`static`

```cpp
static void SetParameterBlockActor(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, AActor * Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:499

---

#### SetParameterBlockObject { #setparameterblockobject }

`static`

```cpp
static void SetParameterBlockObject(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, UObject * Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:502

---

#### ResetParameterBlock { #resetparameterblock }

`static`

```cpp
static void ResetParameterBlock(FComposableCameraParameterBlock & ParameterBlock)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:505

---

#### SetParameterBlockStructFromString { #setparameterblockstructfromstring }

`static`

```cpp
static void SetParameterBlockStructFromString(FComposableCameraParameterBlock & ParameterBlock, FName ParameterName, UScriptStruct * StructType, const FString & ValueString)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:508
