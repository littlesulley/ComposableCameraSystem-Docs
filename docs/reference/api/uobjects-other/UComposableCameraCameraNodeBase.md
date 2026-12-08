
# UComposableCameraCameraNodeBase { #ucomposablecameracameranodebase }

```cpp
#include <ComposableCameraCameraNodeBase.h>
```

```cpp
class UComposableCameraCameraNodeBase
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:135

> **Inherits:** `UObject`
> **Subclassed by:** [`UComposableCameraAutoRotateNode`](../nodes/UComposableCameraAutoRotateNode.md#ucomposablecameraautorotatenode), [`UComposableCameraBlueprintCameraNode`](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode), [`UComposableCameraBooleanLogicNode`](../nodes/UComposableCameraBooleanLogicNode.md#ucomposablecamerabooleanlogicnode), [`UComposableCameraBreakVectorNode`](../nodes/UComposableCameraBreakVectorNode.md#ucomposablecamerabreakvectornode), [`UComposableCameraCameraOffsetNode`](../nodes/UComposableCameraCameraOffsetNode.md#ucomposablecameracameraoffsetnode), [`UComposableCameraCollisionPushNode`](../nodes/UComposableCameraCollisionPushNode.md#ucomposablecameracollisionpushnode), [`UComposableCameraCompareNode`](../nodes/UComposableCameraCompareNode.md#ucomposablecameracomparenode), [`UComposableCameraCompositionFramingNode`](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode), [`UComposableCameraComputeNodeBase`](UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase), [`UComposableCameraControlRotateNode`](../nodes/UComposableCameraControlRotateNode.md#ucomposablecameracontrolrotatenode), [`UComposableCameraDirectionalMoveNode`](../nodes/UComposableCameraDirectionalMoveNode.md#ucomposablecameradirectionalmovenode), [`UComposableCameraExposureNode`](../nodes/UComposableCameraExposureNode.md#ucomposablecameraexposurenode), [`UComposableCameraFieldOfViewNode`](../nodes/UComposableCameraFieldOfViewNode.md#ucomposablecamerafieldofviewnode), [`UComposableCameraFilmbackNode`](../nodes/UComposableCameraFilmbackNode.md#ucomposablecamerafilmbacknode), [`UComposableCameraFloatToDoubleNode`](../nodes/UComposableCameraFloatToDoubleNode.md#ucomposablecamerafloattodoublenode), [`UComposableCameraFocusPullNode`](../nodes/UComposableCameraFocusPullNode.md#ucomposablecamerafocuspullnode), [`UComposableCameraHitchcockZoomNode`](../nodes/UComposableCameraHitchcockZoomNode.md#ucomposablecamerahitchcockzoomnode), [`UComposableCameraImpulseResolutionNode`](../nodes/UComposableCameraImpulseResolutionNode.md#ucomposablecameraimpulseresolutionnode), [`UComposableCameraIsValidActorNode`](../nodes/UComposableCameraIsValidActorNode.md#ucomposablecameraisvalidactornode), [`UComposableCameraLensNode`](../nodes/UComposableCameraLensNode.md#ucomposablecameralensnode), [`UComposableCameraLockOnAimPointNode`](../nodes/UComposableCameraLockOnAimPointNode.md#ucomposablecameralockonaimpointnode), [`UComposableCameraLookAtNode`](../nodes/UComposableCameraLookAtNode.md#ucomposablecameralookatnode), [`UComposableCameraMakeVectorNode`](../nodes/UComposableCameraMakeVectorNode.md#ucomposablecameramakevectornode), [`UComposableCameraMixingCameraNode`](../nodes/UComposableCameraMixingCameraNode.md#ucomposablecameramixingcameranode), [`UComposableCameraOcclusionFadeNode`](../nodes/UComposableCameraOcclusionFadeNode.md#ucomposablecameraocclusionfadenode), [`UComposableCameraOrthographicNode`](../nodes/UComposableCameraOrthographicNode.md#ucomposablecameraorthographicnode), [`UComposableCameraPivotDampingNode`](../nodes/UComposableCameraPivotDampingNode.md#ucomposablecamerapivotdampingnode), [`UComposableCameraPivotLookAheadNode`](../nodes/UComposableCameraPivotLookAheadNode.md#ucomposablecamerapivotlookaheadnode), [`UComposableCameraPivotOffsetNode`](../nodes/UComposableCameraPivotOffsetNode.md#ucomposablecamerapivotoffsetnode), [`UComposableCameraPivotRotateNode`](../nodes/UComposableCameraPivotRotateNode.md#ucomposablecamerapivotrotatenode), [`UComposableCameraPostProcessNode`](../nodes/UComposableCameraPostProcessNode.md#ucomposablecamerapostprocessnode), [`UComposableCameraReceivePivotActorNode`](../nodes/UComposableCameraReceivePivotActorNode.md#ucomposablecamerareceivepivotactornode), [`UComposableCameraRelativeFixedPoseNode`](../nodes/UComposableCameraRelativeFixedPoseNode.md#ucomposablecamerarelativefixedposenode), [`UComposableCameraRotationConstraints`](UComposableCameraRotationConstraints.md#ucomposablecamerarotationconstraints), [`UComposableCameraScalarNodeBase`](UComposableCameraScalarNodeBase.md#ucomposablecamerascalarnodebase), [`UComposableCameraScreenSpaceConstraintsNode`](../nodes/UComposableCameraScreenSpaceConstraintsNode.md#ucomposablecamerascreenspaceconstraintsnode), [`UComposableCameraScreenSpacePivotNode`](../nodes/UComposableCameraScreenSpacePivotNode.md#ucomposablecamerascreenspacepivotnode), [`UComposableCameraSetRotationNode`](../nodes/UComposableCameraSetRotationNode.md#ucomposablecamerasetrotationnode), [`UComposableCameraSpiralNode`](../nodes/UComposableCameraSpiralNode.md#ucomposablecameraspiralnode), [`UComposableCameraSplineNode`](../splines/UComposableCameraSplineNode.md#ucomposablecamerasplinenode), [`UComposableCameraTwoPointMoveNode`](../nodes/UComposableCameraTwoPointMoveNode.md#ucomposablecameratwopointmovenode), [`UComposableCameraVectorDamperNode`](../nodes/UComposableCameraVectorDamperNode.md#ucomposablecameravectordampernode), [`UComposableCameraVectorMathNode`](../nodes/UComposableCameraVectorMathNode.md#ucomposablecameravectormathnode), [`UComposableCameraViewTargetProxyNode`](../nodes/UComposableCameraViewTargetProxyNode.md#ucomposablecameraviewtargetproxynode), [`UComposableCameraVolumeConstraintNode`](../nodes/UComposableCameraVolumeConstraintNode.md#ucomposablecameravolumeconstraintnode)

Base node for all camera nodes.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PaletteCategory`](#palettecategory)  | Palette category in the camera-editor "Add Node" context menu. The schema reads this off the CDO and nests it under the existing "Camera Nodes" / "Compute Nodes" root via UE's "\|"-separated category path, so a value of "Rotation" surfaces as Camera Nodes->Rotation. C++ nodes set this in their constructor; Blueprint nodes (subclasses of [UComposableCameraBlueprintCameraNode](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode)) set it in Class Defaults. Default "Misc" is intentional. Unset nodes still appear, but they cluster in one bucket so the author notices and assigns a real category. Stored as FName for POD comparison and pool reuse; mapped to FText at palette-build time via FText::FromName. |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`DebugPoseBeforeTick`](#debugposebeforetick)  | Snapshot of the camera pose captured immediately before and after this node's TickNode completed. Written by TickNode's debug wrapper; read by the runtime debug panel / dump commands and the editor's debug ticker. Zero-cost in shipping builds (compiled out). |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`DebugPoseAfterTick`](#debugposeaftertick)  |  |
| `bool` | [`bDebugWasTickedThisFrame`](#bdebugwastickedthisframe)  | Set to true each frame this node is ticked, cleared at the start of TickCamera so debug surfaces can distinguish active vs. skipped nodes. |

---

#### PaletteCategory { #palettecategory }

```cpp
FName PaletteCategory = TEXT("Misc")
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:154

Palette category in the camera-editor "Add Node" context menu. The schema reads this off the CDO and nests it under the existing "Camera Nodes" / "Compute Nodes" root via UE's "|"-separated category path, so a value of "Rotation" surfaces as Camera Nodes->Rotation. C++ nodes set this in their constructor; Blueprint nodes (subclasses of [UComposableCameraBlueprintCameraNode](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode)) set it in Class Defaults. Default "Misc" is intentional. Unset nodes still appear, but they cluster in one bucket so the author notices and assigns a real category. Stored as FName for POD comparison and pool reuse; mapped to FText at palette-build time via FText::FromName.

---

#### DebugPoseBeforeTick { #debugposebeforetick }

```cpp
FComposableCameraPose DebugPoseBeforeTick
```

Type: [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:846

Snapshot of the camera pose captured immediately before and after this node's TickNode completed. Written by TickNode's debug wrapper; read by the runtime debug panel / dump commands and the editor's debug ticker. Zero-cost in shipping builds (compiled out).

---

#### DebugPoseAfterTick { #debugposeaftertick }

```cpp
FComposableCameraPose DebugPoseAfterTick
```

Type: [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:847

---

#### bDebugWasTickedThisFrame { #bdebugwastickedthisframe }

```cpp
bool bDebugWasTickedThisFrame = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:851

Set to true each frame this node is ticked, cleared at the start of TickCamera so debug surfaces can distinguish active vs. skipped nodes.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PostInitProperties`](#postinitproperties) `virtual` `override` |  |
| `UWorld *` | [`GetWorld`](#getworld-2) `virtual` `const` `override` |  |
| `void` | [`Initialize`](#initialize-4)  |  |
| `void` | [`InitializeForEvaluator`](#initializeforevaluator)  |  |
| `void` | [`TickNode`](#ticknode)  |  |
| `bool` | [`WantsPreTick`](#wantspretick) `virtual` `const` `inline` | Capability flags gating per-camera OnPreTick / OnPostTick multicast binding. Override to return true on C++ nodes that implement OnPreTick / OnPostTick. |
| `bool` | [`WantsPostTick`](#wantsposttick) `virtual` `const` `inline` |  |
| `void` | [`OnEvaluationStopped`](#onevaluationstopped) `virtual` `inline` | Release reversible world effects when this camera stops evaluating or ends play. Must be idempotent; resuming evaluation reuses node state. |
| `void` | [`OnTeardown`](#onteardown) `virtual` `inline` | Permanent teardown hook invoked when the owning camera actor ends play or is destroyed outside garbage collection. Destroy node-owned helper actors here, NEVER inside UObject::BeginDestroy(). |
| `FGameplayTag` | [`GetOwningCameraTag`](#getowningcameratag) `const` |  |
| `FGameplayTagContainer` | [`GetOwningCameraTags`](#getowningcameratags) `const` |  |
| [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetOwningCamera`](#getowningcamera) `const` `inline` |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`GetEvaluatedCameraPose`](#getevaluatedcamerapose) `const` | Unified pose, framing, owner, and lens-config accessors backed by [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator). |
| `void` | [`SetEvaluatedCameraPosePosition`](#setevaluatedcameraposeposition)  |  |
| `bool` | [`SetEvaluatedInitialRotation`](#setevaluatedinitialrotation)  |  |
| `void` | [`SetLastTickFramingFailed`](#setlasttickframingfailed)  |  |
| `const UObject *` | [`GetEvaluationContextOwner`](#getevaluationcontextowner) `const` |  |
| [`FComposableCameraLensViewConfig`](../structs/FComposableCameraLensViewConfig.md#fcomposablecameralensviewconfig) | [`GetLensViewConfig`](#getlensviewconfig) `const` |  |
| `void` | [`SetLensViewConfig`](#setlensviewconfig)  |  |
| [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | [`GetOwningPlayerCameraManager`](#getowningplayercameramanager-2) `const` `inline` |  |
| [`EComposableCameraNodeLevelSequenceCompatibility`](../enumerations/Enumerations.md#ecomposablecameranodelevelsequencecompatibility) | [`GetLevelSequenceCompatibility`](#getlevelsequencecompatibility) `const` | Declare how this node behaves when evaluated without a PCM (Level Sequence path). Default: Compatible. Override on nodes that need the viewport / player controller / HUD, or that spawn new cameras through the PCM. See the enum comment. |
| [`EComposableCameraNodeLevelSequenceCompatibility`](../enumerations/Enumerations.md#ecomposablecameranodelevelsequencecompatibility) | [`GetLevelSequenceCompatibility_Implementation`](#getlevelsequencecompatibility_implementation) `virtual` `const` `inline` |  |
| [`EComposableCameraNodePatchCompatibility`](../enumerations/Enumerations.md#ecomposablecameranodepatchcompatibility) | [`GetPatchCompatibility`](#getpatchcompatibility) `const` | Declare how this node behaves when placed in a Camera Patch graph (PatchSystemProposal Section 11). Default: Compatible. Override on nodes that synthesize pose from scratch (Incompatible) or have surprising semantics when reading from an upstream pose (CompatibleWithCaveat). |
| [`EComposableCameraNodePatchCompatibility`](../enumerations/Enumerations.md#ecomposablecameranodepatchcompatibility) | [`GetPatchCompatibility_Implementation`](#getpatchcompatibility_implementation) `virtual` `const` `inline` |  |
| `void` | [`GetPinDeclarations`](#getpindeclarations) `const` | Declare this node's input and output data pins. Override in subclasses to define pins. The editor reads these to generate visual pins, and the runtime uses them to allocate the RuntimeDataBlock. |
| `void` | [`GetPinDeclarations_Implementation`](#getpindeclarations_implementation-13) `virtual` `const` `inline` |  |
| `void` | [`SetRuntimeDataBlock`](#setruntimedatablock) `inline` | Set the runtime data block for this node. Called during camera instantiation from type assets. |
| `void` | [`GatherAllPinDeclarations`](#gatherallpindeclarations) `const` | Gather ALL pin declarations: calls [GetPinDeclarations()](#getpindeclarations) (the virtual chain), then auto-appends pins for every Instanced subobject UPROPERTY on this node. |
| `void` | [`ResolveAllInputPins`](#resolveallinputpins)  | Re-resolve every declared top-level input pin into its matching UPROPERTY field on this node. Called automatically by [TickNode()](#ticknode) before [OnTickNode()](#onticknode) when [ShouldAutoResolveInputPins()](#shouldautoresolveinputpins) returns true. |
| `void` | [`ApplyCustomModifierWithPinOwnership`](#applycustommodifierwithpinownership)  | Run a one-shot Custom Modifier after initialization and retain only the non-wired pin-backed properties it actually changes. Wired inputs may still be waiting for BeginPlay compute output and stay live. Called at camera activation, never from the evaluation hot path. |
| `void` | [`RegisterModifierOverrideFieldOffset`](#registermodifieroverridefieldoffset)  | Marks one top-level property as a PCM modifier override. Matching input pins no longer write this field during initialization or tick, so the modifier remains higher priority than authored wires and parameters. Called only while a camera is constructed / reactivated. |
| `bool` | [`HasModifierOverrideFieldOffset`](#hasmodifieroverridefieldoffset) `const` | Returns true when a PCM modifier already owns this field for this camera instance. |
| `void` | [`ClearModifierOverrideFieldOffsets`](#clearmodifieroverridefieldoffsets) `inline` | Clear one-shot modifier ownership records when resetting node properties back to template defaults. |
| `void` | [`RegisterInPlaceModifierOverride`](#registerinplacemodifieroverride)  | Register a modifier override with both property and pin identity. In-place values and changed one-shot Custom fields use the same lookup so explicit GetInputPinValue calls honor their ownership. |
| `void` | [`UnregisterInPlaceModifierOverride`](#unregisterinplacemodifieroverride)  | Release an in-place override so the live lower pin layer is visible again. |
| `bool` | [`FindInputPinForModifierProperty`](#findinputpinformodifierproperty) `const` | Event-time lookup used while a Modifier binding plan is built. Returns the exact top-level input pin whose name matches Property. |
| `bool` | [`TryCopyUnderlyingInputPinToProperty`](#trycopyunderlyinginputpintoproperty) `const` | Copy the lower RuntimeDataBlock value into Property on Destination. Modifier state uses this for discrete values and live exit targets. |
| `bool` | [`SupportsInPlaceModifierProperty`](#supportsinplacemodifierproperty) `virtual` `const` `inline` | Non-pin properties are rejected by default. A node can opt a specific live-read or reconfigurable property into in-place Modifier ownership. Called only when building a binding plan, never per frame. |
| `void` | [`NotifyModifierPropertyChanged`](#notifymodifierpropertychanged) `inline` | Notify a node after an in-place value write. Default: live-read property, no cache work. |
| TSharedRef< const [`FComposableCameraNodePinBindingTable`](../structs/FComposableCameraNodePinBindingTable.md#fcomposablecameranodepinbindingtable) > | [`GetOrBuildPinBindings`](#getorbuildpinbindings) `const` | Get or lazily build the pin binding table for this node's concrete UClass. Editor lookups validate every class's field-layout serial in the inheritance chain. The returned owner keeps a table alive across cache replacement; it does not keep reflected fields alive across Blueprint compilation. Consumers must finish before recompiling. UObject evaluation/compilation remains game-thread-only. |
| `void` | [`SetCompiledPinSlices`](#setcompiledpinslices)  |  |
| `T` | [`GetInputPinValue`](#getinputpinvalue) `const` | Read PIE trial -> Modifier -> wired -> exposed -> default. |
| `bool` | [`TryResolveUnderlyingInputPin`](#tryresolveunderlyinginputpin) `const` `inline` | Read only the lower pin layer, ignoring active in-place Modifier ownership. |
| `void` | [`SetOutputPinValue`](#setoutputpinvalue)  | Write an output pin's value to the RuntimeDataBlock. |
| `T` | [`GetInternalVariable`](#getinternalvariable) `const` | Read a camera-level internal variable. |
| `void` | [`SetInternalVariable`](#setinternalvariable)  | Write a camera-level internal variable. |
| `bool` | [`GetInputPinValueBool`](#getinputpinvaluebool) `const` |  |
| `int32` | [`GetInputPinValueInt32`](#getinputpinvalueint32) `const` |  |
| `float` | [`GetInputPinValueFloat`](#getinputpinvaluefloat) `const` |  |
| `double` | [`GetInputPinValueDouble`](#getinputpinvaluedouble) `const` |  |
| `FVector` | [`GetInputPinValueVector`](#getinputpinvaluevector) `const` |  |
| `FRotator` | [`GetInputPinValueRotator`](#getinputpinvaluerotator) `const` |  |
| `FTransform` | [`GetInputPinValueTransform`](#getinputpinvaluetransform) `const` |  |
| `AActor *` | [`GetInputPinValueActor`](#getinputpinvalueactor) `const` |  |
| `FName` | [`GetInputPinValueName`](#getinputpinvaluename) `const` |  |
| `void` | [`GetInputPinValueEnum`](#getinputpinvalueenum) `const` | Read an enum input pin's resolved value into a wildcard enum out parameter. The runtime data block stores enum slots as a normalized int64 (see GetPinTypeSize / WriteEnumInt64ToProperty). The Blueprint-facing property bound to OutValue may be FEnumProperty (underlying numeric width may be uint8/int32/int64) or FByteProperty (always uint8). We narrow-cast the int64 into the caller's property at execution time to keep the BP thunk symmetric with SetParameterBlockValue in ComposableCameraBlueprintLibrary. |
|  | [`DECLARE_FUNCTION`](#declare_function) `inline` |  |
| `void` | [`SetOutputPinValueBool`](#setoutputpinvaluebool)  |  |
| `void` | [`SetOutputPinValueInt32`](#setoutputpinvalueint32)  |  |
| `void` | [`SetOutputPinValueFloat`](#setoutputpinvaluefloat)  |  |
| `void` | [`SetOutputPinValueDouble`](#setoutputpinvaluedouble)  |  |
| `void` | [`SetOutputPinValueVector`](#setoutputpinvaluevector)  |  |
| `void` | [`SetOutputPinValueRotator`](#setoutputpinvaluerotator)  |  |
| `void` | [`SetOutputPinValueTransform`](#setoutputpinvaluetransform)  |  |
| `void` | [`SetOutputPinValueActor`](#setoutputpinvalueactor)  |  |
| `void` | [`SetOutputPinValueName`](#setoutputpinvaluename)  |  |
| `void` | [`SetOutputPinValueEnum`](#setoutputpinvalueenum)  | Write a wildcard enum value to an output pin. Mirrors GetInputPinValueEnum - reads the enum from the caller's property (FEnumProperty or FByteProperty) via the numeric-property API, normalizes to int64, and stores it in the data block slot. Callers on the consumer side read it back through the same int64 channel (see ResolveAllInputPins). |
|  | [`DECLARE_FUNCTION`](#declare_function-1) `inline` |  |
| `float` | [`GetInternalVariableFloat`](#getinternalvariablefloat) `const` |  |
| `FVector` | [`GetInternalVariableVector`](#getinternalvariablevector) `const` |  |
| `FName` | [`GetInternalVariableName`](#getinternalvariablename) `const` |  |
| `void` | [`GetInternalVariableEnum`](#getinternalvariableenum) `const` | Read an enum internal variable into a wildcard enum out parameter. Storage is a normalized int64; the thunk narrow-casts into the caller's property width. See GetInputPinValueEnum for the same pattern on the pin surface. |
|  | [`DECLARE_FUNCTION`](#declare_function-2) `inline` |  |
| `void` | [`SetInternalVariableFloat`](#setinternalvariablefloat)  |  |
| `void` | [`SetInternalVariableVector`](#setinternalvariablevector)  |  |
| `void` | [`SetInternalVariableName`](#setinternalvariablename)  |  |
| `void` | [`SetInternalVariableEnum`](#setinternalvariableenum)  | Write a wildcard enum value to an internal variable. Normalizes to int64 via the caller's FEnumProperty/FByteProperty and stores in the data block slot. The same representation every other enum consumer reads. |
|  | [`DECLARE_FUNCTION`](#declare_function-3) `inline` |  |
| `void` | [`OnPreTick`](#onpretick) `virtual` |  |
| `void` | [`OnPostTick`](#onposttick) `virtual` |  |
| `void` | [`DrawNodeDebug`](#drawnodedebug-4) `virtual` `const` `inline` | Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode. |
| `void` | [`DrawNodeDebug2D`](#drawnodedebug2d) `virtual` `const` `inline` | 2D counterpart to DrawNodeDebug. Fires from a separate UDebugDrawService hook on the "Game" channel. Which means it runs during PIE-possessed play (and standalone), NOT during F8 eject (editor viewport doesn't route through the game channel). That lines up with what 2D overlays are good for: screen-space debug that the player-eye perspective answers and an external view cannot (safe-zone rectangles, projected pivot markers, HUD-space gizmos). |

---

#### PostInitProperties { #postinitproperties }

`virtual` `override`

```cpp
virtual void PostInitProperties() override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:156

---

#### GetWorld { #getworld-2 }

`virtual` `const` `override`

```cpp
virtual UWorld * GetWorld() const override
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:157

---

#### Initialize { #initialize-4 }

```cpp
void Initialize(UComposableCameraInstance * InOwningCamera, AComposableCameraPlayerCameraManager * InPlayerCameraManager)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:159

---

#### InitializeForEvaluator { #initializeforevaluator }

```cpp
void InitializeForEvaluator(FComposableCameraEvaluator * InOwningEvaluator, UComposableCameraInstance * InOwningCamera, AComposableCameraPlayerCameraManager * InPlayerCameraManager)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:160

---

#### TickNode { #ticknode }

```cpp
void TickNode(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:164

---

#### WantsPreTick { #wantspretick }

`virtual` `const` `inline`

```cpp
virtual inline bool WantsPreTick() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:168

Capability flags gating per-camera OnPreTick / OnPostTick multicast binding. Override to return true on C++ nodes that implement OnPreTick / OnPostTick.

##### Reimplemented by

- [`UComposableCameraCollisionPushNode::WantsPreTick`](../nodes/UComposableCameraCollisionPushNode.md#wantspretick-1)

---

#### WantsPostTick { #wantsposttick }

`virtual` `const` `inline`

```cpp
virtual inline bool WantsPostTick() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:169

---

#### OnEvaluationStopped { #onevaluationstopped }

`virtual` `inline`

```cpp
virtual inline void OnEvaluationStopped()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:173

Release reversible world effects when this camera stops evaluating or ends play. Must be idempotent; resuming evaluation reuses node state.

##### Reimplemented by

- [`UComposableCameraCompositionFramingNode::OnEvaluationStopped`](../nodes/UComposableCameraCompositionFramingNode.md#onevaluationstopped-4)
- [`UComposableCameraImpulseResolutionNode::OnEvaluationStopped`](../nodes/UComposableCameraImpulseResolutionNode.md#onevaluationstopped-3)
- [`UComposableCameraMixingCameraNode::OnEvaluationStopped`](../nodes/UComposableCameraMixingCameraNode.md#onevaluationstopped-1)
- [`UComposableCameraOcclusionFadeNode::OnEvaluationStopped`](../nodes/UComposableCameraOcclusionFadeNode.md#onevaluationstopped-2)

---

#### OnTeardown { #onteardown }

`virtual` `inline`

```cpp
virtual inline void OnTeardown()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:178

Permanent teardown hook invoked when the owning camera actor ends play or is destroyed outside garbage collection. Destroy node-owned helper actors here, NEVER inside UObject::BeginDestroy().

##### Reimplemented by

- [`UComposableCameraCompositionFramingNode::OnTeardown`](../nodes/UComposableCameraCompositionFramingNode.md#onteardown-3)
- [`UComposableCameraImpulseResolutionNode::OnTeardown`](../nodes/UComposableCameraImpulseResolutionNode.md#onteardown-2)
- [`UComposableCameraMixingCameraNode::OnTeardown`](../nodes/UComposableCameraMixingCameraNode.md#onteardown-1)

---

#### GetOwningCameraTag { #getowningcameratag }

`const`

```cpp
FGameplayTag GetOwningCameraTag() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:182

---

#### GetOwningCameraTags { #getowningcameratags }

`const`

```cpp
FGameplayTagContainer GetOwningCameraTags() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:185

---

#### GetOwningCamera { #getowningcamera }

`const` `inline`

```cpp
inline UComposableCameraInstance * GetOwningCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:188

---

#### GetEvaluatedCameraPose { #getevaluatedcamerapose }

`const`

```cpp
FComposableCameraPose GetEvaluatedCameraPose() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:191

Unified pose, framing, owner, and lens-config accessors backed by [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator).

---

#### SetEvaluatedCameraPosePosition { #setevaluatedcameraposeposition }

```cpp
void SetEvaluatedCameraPosePosition(const FVector & NewPosition)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:192

---

#### SetEvaluatedInitialRotation { #setevaluatedinitialrotation }

```cpp
bool SetEvaluatedInitialRotation(const FRotator & TargetRotation)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:193

---

#### SetLastTickFramingFailed { #setlasttickframingfailed }

```cpp
void SetLastTickFramingFailed(bool bFailed)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:194

---

#### GetEvaluationContextOwner { #getevaluationcontextowner }

`const`

```cpp
const UObject * GetEvaluationContextOwner() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:195

---

#### GetLensViewConfig { #getlensviewconfig }

`const`

```cpp
FComposableCameraLensViewConfig GetLensViewConfig() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:196

---

#### SetLensViewConfig { #setlensviewconfig }

```cpp
void SetLensViewConfig(const FComposableCameraLensViewConfig & InConfig)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:197

---

#### GetOwningPlayerCameraManager { #getowningplayercameramanager-2 }

`const` `inline`

```cpp
inline AComposableCameraPlayerCameraManager * GetOwningPlayerCameraManager() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:200

---

#### GetLevelSequenceCompatibility { #getlevelsequencecompatibility }

`const`

```cpp
EComposableCameraNodeLevelSequenceCompatibility GetLevelSequenceCompatibility() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:216

Declare how this node behaves when evaluated without a PCM (Level Sequence path). Default: Compatible. Override on nodes that need the viewport / player controller / HUD, or that spawn new cameras through the PCM. See the enum comment.

BlueprintNativeEvent so BP-authored camera nodes (subclasses of [UComposableCameraBlueprintCameraNode](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode)) can declare their compatibility alongside native nodes. C++ overrides go on the _Implementation below; Blueprint subclasses override via a "Get Level Sequence Compatibility" BlueprintImplementableEvent node in their graph. External callers use the plain method name. The generated dispatcher routes to the BP override if present, else the _Implementation.

---

#### GetLevelSequenceCompatibility_Implementation { #getlevelsequencecompatibility_implementation }

`virtual` `const` `inline`

```cpp
virtual inline EComposableCameraNodeLevelSequenceCompatibility GetLevelSequenceCompatibility_Implementation() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:217

##### Reimplemented by

- [`UComposableCameraComputeNodeBase::GetLevelSequenceCompatibility_Implementation`](UComposableCameraComputeNodeBase.md#getlevelsequencecompatibility_implementation-1)
- [`UComposableCameraMixingCameraNode::GetLevelSequenceCompatibility_Implementation`](../nodes/UComposableCameraMixingCameraNode.md#getlevelsequencecompatibility_implementation-2)

---

#### GetPatchCompatibility { #getpatchcompatibility }

`const`

```cpp
EComposableCameraNodePatchCompatibility GetPatchCompatibility() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:235

Declare how this node behaves when placed in a Camera Patch graph (PatchSystemProposal Section 11). Default: Compatible. Override on nodes that synthesize pose from scratch (Incompatible) or have surprising semantics when reading from an upstream pose (CompatibleWithCaveat).

BlueprintNativeEvent to mirror GetLevelSequenceCompatibility's idiom - BP-authored camera nodes (subclasses of [UComposableCameraBlueprintCameraNode](../nodes/UComposableCameraBlueprintCameraNode.md#ucomposablecamerablueprintcameranode)) can declare their own compatibility alongside native nodes. C++ overrides go on the _Implementation below; BP subclasses override via a "Get Patch
Compatibility" BlueprintImplementableEvent in their graph.

---

#### GetPatchCompatibility_Implementation { #getpatchcompatibility_implementation }

`virtual` `const` `inline`

```cpp
virtual inline EComposableCameraNodePatchCompatibility GetPatchCompatibility_Implementation() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:236

##### Reimplemented by

- [`UComposableCameraCompositionFramingNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraCompositionFramingNode.md#getpatchcompatibility_implementation-7)
- [`UComposableCameraDirectionalMoveNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraDirectionalMoveNode.md#getpatchcompatibility_implementation-3)
- [`UComposableCameraMixingCameraNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraMixingCameraNode.md#getpatchcompatibility_implementation-1)
- [`UComposableCameraReceivePivotActorNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraReceivePivotActorNode.md#getpatchcompatibility_implementation-5)
- [`UComposableCameraRelativeFixedPoseNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraRelativeFixedPoseNode.md#getpatchcompatibility_implementation-6)
- [`UComposableCameraTwoPointMoveNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraTwoPointMoveNode.md#getpatchcompatibility_implementation-2)
- [`UComposableCameraViewTargetProxyNode::GetPatchCompatibility_Implementation`](../nodes/UComposableCameraViewTargetProxyNode.md#getpatchcompatibility_implementation-4)

---

#### GetPinDeclarations { #getpindeclarations }

`const`

```cpp
void GetPinDeclarations(TArray< FComposableCameraNodePinDeclaration > & OutPins) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:251

Declare this node's input and output data pins. Override in subclasses to define pins. The editor reads these to generate visual pins, and the runtime uses them to allocate the RuntimeDataBlock.

Default implementation returns empty (no pins).

---

#### GetPinDeclarations_Implementation { #getpindeclarations_implementation-13 }

`virtual` `const` `inline`

```cpp
virtual inline void GetPinDeclarations_Implementation(TArray< FComposableCameraNodePinDeclaration > & OutPins) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:252

##### Reimplemented by

- [`UComposableCameraAutoRotateNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraAutoRotateNode.md#getpindeclarations_implementation-12)
- [`UComposableCameraBeginPlaySetRotationNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraBeginPlaySetRotationNode.md#getpindeclarations_implementation-50)
- [`UComposableCameraBooleanLogicNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraBooleanLogicNode.md#getpindeclarations_implementation-25)
- [`UComposableCameraBreakVectorNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraBreakVectorNode.md#getpindeclarations_implementation-18)
- [`UComposableCameraCameraOffsetNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraCameraOffsetNode.md#getpindeclarations_implementation-26)
- [`UComposableCameraClampNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraClampNode.md#getpindeclarations_implementation-2)
- [`UComposableCameraCollisionPushNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraCollisionPushNode.md#getpindeclarations_implementation-34)
- [`UComposableCameraCompareNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraCompareNode.md#getpindeclarations_implementation-8)
- [`UComposableCameraCompositionFramingNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraCompositionFramingNode.md#getpindeclarations_implementation-49)
- [`UComposableCameraComputeDistanceToActorNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraComputeDistanceToActorNode.md#getpindeclarations_implementation-51)
- [`UComposableCameraComputePositionBetweenActorsNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraComputePositionBetweenActorsNode.md#getpindeclarations_implementation-53)
- [`UComposableCameraControlRotateNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraControlRotateNode.md#getpindeclarations_implementation-35)
- [`UComposableCameraCurveSampleNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraCurveSampleNode.md#getpindeclarations_implementation-19)
- [`UComposableCameraDirectionalMoveNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraDirectionalMoveNode.md#getpindeclarations_implementation-42)
- [`UComposableCameraDoubleToFloatNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraDoubleToFloatNode.md#getpindeclarations_implementation-36)
- [`UComposableCameraExposureNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraExposureNode.md#getpindeclarations_implementation-9)
- [`UComposableCameraFieldOfViewNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraFieldOfViewNode.md#getpindeclarations_implementation-20)
- [`UComposableCameraFilmbackNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraFilmbackNode.md#getpindeclarations_implementation-10)
- [`UComposableCameraFloatToDoubleNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraFloatToDoubleNode.md#getpindeclarations_implementation-37)
- [`UComposableCameraFocusPullNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraFocusPullNode.md#getpindeclarations_implementation-11)
- [`UComposableCameraHitchcockZoomNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraHitchcockZoomNode.md#getpindeclarations_implementation-38)
- [`UComposableCameraImpulseResolutionNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraImpulseResolutionNode.md#getpindeclarations_implementation-46)
- [`UComposableCameraIsValidActorNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraIsValidActorNode.md#getpindeclarations_implementation-27)
- [`UComposableCameraLensNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraLensNode.md#getpindeclarations_implementation)
- [`UComposableCameraLerpNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraLerpNode.md#getpindeclarations_implementation-1)
- [`UComposableCameraLockOnAimPointNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraLockOnAimPointNode.md#getpindeclarations_implementation-40)
- [`UComposableCameraLookAtNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraLookAtNode.md#getpindeclarations_implementation-4)
- [`UComposableCameraMakeVectorNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraMakeVectorNode.md#getpindeclarations_implementation-14)
- [`UComposableCameraMixingCameraNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraMixingCameraNode.md#getpindeclarations_implementation-28)
- [`UComposableCameraOcclusionFadeNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraOcclusionFadeNode.md#getpindeclarations_implementation-39)
- [`UComposableCameraOrthographicNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraOrthographicNode.md#getpindeclarations_implementation-29)
- [`UComposableCameraPivotDampingNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraPivotDampingNode.md#getpindeclarations_implementation-30)
- [`UComposableCameraPivotLookAheadNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraPivotLookAheadNode.md#getpindeclarations_implementation-41)
- [`UComposableCameraPivotOffsetNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraPivotOffsetNode.md#getpindeclarations_implementation-21)
- [`UComposableCameraPivotRotateNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraPivotRotateNode.md#getpindeclarations_implementation-22)
- [`UComposableCameraPostProcessNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraPostProcessNode.md#getpindeclarations_implementation-23)
- [`UComposableCameraReceivePivotActorNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraReceivePivotActorNode.md#getpindeclarations_implementation-47)
- [`UComposableCameraRelativeFixedPoseNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraRelativeFixedPoseNode.md#getpindeclarations_implementation-48)
- [`UComposableCameraRemapNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraRemapNode.md#getpindeclarations_implementation-3)
- [`UComposableCameraRotationConstraints::GetPinDeclarations_Implementation`](UComposableCameraRotationConstraints.md#getpindeclarations_implementation-43)
- [`UComposableCameraScalarDamperNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraScalarDamperNode.md#getpindeclarations_implementation-31)
- [`UComposableCameraScalarMathNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraScalarMathNode.md#getpindeclarations_implementation-15)
- [`UComposableCameraScalarNodeBase::GetPinDeclarations_Implementation`](UComposableCameraScalarNodeBase.md#getpindeclarations_implementation-16)
- [`UComposableCameraScreenSpaceConstraintsNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraScreenSpaceConstraintsNode.md#getpindeclarations_implementation-52)
- [`UComposableCameraScreenSpacePivotNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraScreenSpacePivotNode.md#getpindeclarations_implementation-44)
- [`UComposableCameraSelectNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraSelectNode.md#getpindeclarations_implementation-5)
- [`UComposableCameraSetRotationNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraSetRotationNode.md#getpindeclarations_implementation-24)
- [`UComposableCameraSpiralNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraSpiralNode.md#getpindeclarations_implementation-6)
- [`UComposableCameraSplineNode::GetPinDeclarations_Implementation`](../splines/UComposableCameraSplineNode.md#getpindeclarations_implementation-7)
- [`UComposableCameraTwoPointMoveNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraTwoPointMoveNode.md#getpindeclarations_implementation-32)
- [`UComposableCameraVectorDamperNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraVectorDamperNode.md#getpindeclarations_implementation-33)
- [`UComposableCameraVectorMathNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraVectorMathNode.md#getpindeclarations_implementation-17)
- [`UComposableCameraVolumeConstraintNode::GetPinDeclarations_Implementation`](../nodes/UComposableCameraVolumeConstraintNode.md#getpindeclarations_implementation-45)

---

#### SetRuntimeDataBlock { #setruntimedatablock }

`inline`

```cpp
inline void SetRuntimeDataBlock(FComposableCameraRuntimeDataBlock * InDataBlock, int32 InNodeIndex)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:255

Set the runtime data block for this node. Called during camera instantiation from type assets.

---

#### GatherAllPinDeclarations { #gatherallpindeclarations }

`const`

```cpp
void GatherAllPinDeclarations(TArray< FComposableCameraNodePinDeclaration > & OutPins) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:275

Gather ALL pin declarations: calls [GetPinDeclarations()](#getpindeclarations) (the virtual chain), then auto-appends pins for every Instanced subobject UPROPERTY on this node.

All external callers (editor, type-asset builder, runtime data-block allocator) should call this instead of [GetPinDeclarations()](#getpindeclarations) directly, so that subobject pins are included without per-node boilerplate.

---

#### ResolveAllInputPins { #resolveallinputpins }

```cpp
void ResolveAllInputPins()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:297

Re-resolve every declared top-level input pin into its matching UPROPERTY field on this node. Called automatically by [TickNode()](#ticknode) before [OnTickNode()](#onticknode) when [ShouldAutoResolveInputPins()](#shouldautoresolveinputpins) returns true.

The binding between a pin and a UPROPERTY is by exact FName match against the name declared in [GetPinDeclarations()](#getpindeclarations). Each matched UPROPERTY must map cleanly to an [EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype) (via TryMapPropertyToPinType). If a pin has no backing UPROPERTY or the types don't align, the pin is skipped here and subclass code must use [GetInputPinValue<T>()](#getinputpinvalue) for it.

Subobject property pins ("Subobject.Field" compound names) are NOT touched by this method. They are handled once at [Initialize()](#initialize-4) via AutoApplySubobjectPinValues().

Performance: the per-class binding table is built once on first use and cached module-locally. Per-frame cost is a tight switch-dispatch loop with no reflection, one raw memory write per matched pin.

---

#### ApplyCustomModifierWithPinOwnership { #applycustommodifierwithpinownership }

```cpp
void ApplyCustomModifierWithPinOwnership(TFunctionRef< void()> ApplyModifier)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:315

Run a one-shot Custom Modifier after initialization and retain only the non-wired pin-backed properties it actually changes. Wired inputs may still be waiting for BeginPlay compute output and stay live. Called at camera activation, never from the evaluation hot path.

---

#### RegisterModifierOverrideFieldOffset { #registermodifieroverridefieldoffset }

```cpp
void RegisterModifierOverrideFieldOffset(int32 FieldOffset)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:323

Marks one top-level property as a PCM modifier override. Matching input pins no longer write this field during initialization or tick, so the modifier remains higher priority than authored wires and parameters. Called only while a camera is constructed / reactivated.

---

#### HasModifierOverrideFieldOffset { #hasmodifieroverridefieldoffset }

`const`

```cpp
bool HasModifierOverrideFieldOffset(int32 FieldOffset) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:326

Returns true when a PCM modifier already owns this field for this camera instance.

---

#### ClearModifierOverrideFieldOffsets { #clearmodifieroverridefieldoffsets }

`inline`

```cpp
inline void ClearModifierOverrideFieldOffsets()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:329

Clear one-shot modifier ownership records when resetting node properties back to template defaults.

---

#### RegisterInPlaceModifierOverride { #registerinplacemodifieroverride }

```cpp
void RegisterInPlaceModifierOverride(const FProperty * Property, FName PinName)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:336

Register a modifier override with both property and pin identity. In-place values and changed one-shot Custom fields use the same lookup so explicit GetInputPinValue calls honor their ownership.

---

#### UnregisterInPlaceModifierOverride { #unregisterinplacemodifieroverride }

```cpp
void UnregisterInPlaceModifierOverride(int32 FieldOffset)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:339

Release an in-place override so the live lower pin layer is visible again.

---

#### FindInputPinForModifierProperty { #findinputpinformodifierproperty }

`const`

```cpp
bool FindInputPinForModifierProperty(const FProperty * Property, FComposableCameraNodePinDeclaration & OutPin) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:345

Event-time lookup used while a Modifier binding plan is built. Returns the exact top-level input pin whose name matches Property.

---

#### TryCopyUnderlyingInputPinToProperty { #trycopyunderlyinginputpintoproperty }

`const`

```cpp
bool TryCopyUnderlyingInputPinToProperty(const FComposableCameraNodePinDeclaration & Pin, const FProperty * Property, UObject * Destination) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:353

Copy the lower RuntimeDataBlock value into Property on Destination. Modifier state uses this for discrete values and live exit targets.

---

#### SupportsInPlaceModifierProperty { #supportsinplacemodifierproperty }

`virtual` `const` `inline`

```cpp
virtual inline bool SupportsInPlaceModifierProperty(FName PropertyName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:363

Non-pin properties are rejected by default. A node can opt a specific live-read or reconfigurable property into in-place Modifier ownership. Called only when building a binding plan, never per frame.

---

#### NotifyModifierPropertyChanged { #notifymodifierpropertychanged }

`inline`

```cpp
inline void NotifyModifierPropertyChanged(FName PropertyName)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:369

Notify a node after an in-place value write. Default: live-read property, no cache work.

---

#### GetOrBuildPinBindings { #getorbuildpinbindings }

`const`

```cpp
TSharedRef< const FComposableCameraNodePinBindingTable > GetOrBuildPinBindings() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:475

Get or lazily build the pin binding table for this node's concrete UClass. Editor lookups validate every class's field-layout serial in the inheritance chain. The returned owner keeps a table alive across cache replacement; it does not keep reflected fields alive across Blueprint compilation. Consumers must finish before recompiling. UObject evaluation/compilation remains game-thread-only.

---

#### SetCompiledPinSlices { #setcompiledpinslices }

```cpp
void SetCompiledPinSlices(TConstArrayView< struct FComposableCameraCompiledPinCopyOp > InPinCopyOps, TConstArrayView< struct FComposableCameraCompiledOutputPinSlot > InOutputPins)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:477

---

#### GetInputPinValue { #getinputpinvalue }

`const`

```cpp
template<typename T> T GetInputPinValue(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:505

Read PIE trial -> Modifier -> wired -> exposed -> default.

---

#### TryResolveUnderlyingInputPin { #tryresolveunderlyinginputpin }

`const` `inline`

```cpp
template<typename T> inline bool TryResolveUnderlyingInputPin(FName PinName, T & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:509

Read only the lower pin layer, ignoring active in-place Modifier ownership.

---

#### SetOutputPinValue { #setoutputpinvalue }

```cpp
template<typename T> void SetOutputPinValue(FName PinName, const T & Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:517

Write an output pin's value to the RuntimeDataBlock.

---

#### GetInternalVariable { #getinternalvariable }

`const`

```cpp
template<typename T> T GetInternalVariable(FName VariableName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:521

Read a camera-level internal variable.

---

#### SetInternalVariable { #setinternalvariable }

```cpp
template<typename T> void SetInternalVariable(FName VariableName, const T & Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:525

Write a camera-level internal variable.

---

#### GetInputPinValueBool { #getinputpinvaluebool }

`const`

```cpp
bool GetInputPinValueBool(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:530

---

#### GetInputPinValueInt32 { #getinputpinvalueint32 }

`const`

```cpp
int32 GetInputPinValueInt32(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:533

---

#### GetInputPinValueFloat { #getinputpinvaluefloat }

`const`

```cpp
float GetInputPinValueFloat(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:536

---

#### GetInputPinValueDouble { #getinputpinvaluedouble }

`const`

```cpp
double GetInputPinValueDouble(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:539

---

#### GetInputPinValueVector { #getinputpinvaluevector }

`const`

```cpp
FVector GetInputPinValueVector(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:542

---

#### GetInputPinValueRotator { #getinputpinvaluerotator }

`const`

```cpp
FRotator GetInputPinValueRotator(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:545

---

#### GetInputPinValueTransform { #getinputpinvaluetransform }

`const`

```cpp
FTransform GetInputPinValueTransform(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:548

---

#### GetInputPinValueActor { #getinputpinvalueactor }

`const`

```cpp
AActor * GetInputPinValueActor(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:551

---

#### GetInputPinValueName { #getinputpinvaluename }

`const`

```cpp
FName GetInputPinValueName(FName PinName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:554

---

#### GetInputPinValueEnum { #getinputpinvalueenum }

`const`

```cpp
void GetInputPinValueEnum(FName PinName, int32 & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:564

Read an enum input pin's resolved value into a wildcard enum out parameter. The runtime data block stores enum slots as a normalized int64 (see GetPinTypeSize / WriteEnumInt64ToProperty). The Blueprint-facing property bound to OutValue may be FEnumProperty (underlying numeric width may be uint8/int32/int64) or FByteProperty (always uint8). We narrow-cast the int64 into the caller's property at execution time to keep the BP thunk symmetric with SetParameterBlockValue in ComposableCameraBlueprintLibrary.

---

#### DECLARE_FUNCTION { #declare_function }

`inline`

```cpp
inline DECLARE_FUNCTION(execGetInputPinValueEnum)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:565

---

#### SetOutputPinValueBool { #setoutputpinvaluebool }

```cpp
void SetOutputPinValueBool(FName PinName, bool Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:595

---

#### SetOutputPinValueInt32 { #setoutputpinvalueint32 }

```cpp
void SetOutputPinValueInt32(FName PinName, int32 Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:598

---

#### SetOutputPinValueFloat { #setoutputpinvaluefloat }

```cpp
void SetOutputPinValueFloat(FName PinName, float Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:601

---

#### SetOutputPinValueDouble { #setoutputpinvaluedouble }

```cpp
void SetOutputPinValueDouble(FName PinName, double Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:604

---

#### SetOutputPinValueVector { #setoutputpinvaluevector }

```cpp
void SetOutputPinValueVector(FName PinName, FVector Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:607

---

#### SetOutputPinValueRotator { #setoutputpinvaluerotator }

```cpp
void SetOutputPinValueRotator(FName PinName, FRotator Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:610

---

#### SetOutputPinValueTransform { #setoutputpinvaluetransform }

```cpp
void SetOutputPinValueTransform(FName PinName, FTransform Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:613

---

#### SetOutputPinValueActor { #setoutputpinvalueactor }

```cpp
void SetOutputPinValueActor(FName PinName, AActor * Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:616

---

#### SetOutputPinValueName { #setoutputpinvaluename }

```cpp
void SetOutputPinValueName(FName PinName, FName Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:619

---

#### SetOutputPinValueEnum { #setoutputpinvalueenum }

```cpp
void SetOutputPinValueEnum(FName PinName, const int32 & Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:627

Write a wildcard enum value to an output pin. Mirrors GetInputPinValueEnum - reads the enum from the caller's property (FEnumProperty or FByteProperty) via the numeric-property API, normalizes to int64, and stores it in the data block slot. Callers on the consumer side read it back through the same int64 channel (see ResolveAllInputPins).

---

#### DECLARE_FUNCTION { #declare_function-1 }

`inline`

```cpp
inline DECLARE_FUNCTION(execSetOutputPinValueEnum)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:628

---

#### GetInternalVariableFloat { #getinternalvariablefloat }

`const`

```cpp
float GetInternalVariableFloat(FName VariableName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:662

---

#### GetInternalVariableVector { #getinternalvariablevector }

`const`

```cpp
FVector GetInternalVariableVector(FName VariableName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:665

---

#### GetInternalVariableName { #getinternalvariablename }

`const`

```cpp
FName GetInternalVariableName(FName VariableName) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:668

---

#### GetInternalVariableEnum { #getinternalvariableenum }

`const`

```cpp
void GetInternalVariableEnum(FName VariableName, int32 & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:674

Read an enum internal variable into a wildcard enum out parameter. Storage is a normalized int64; the thunk narrow-casts into the caller's property width. See GetInputPinValueEnum for the same pattern on the pin surface.

---

#### DECLARE_FUNCTION { #declare_function-2 }

`inline`

```cpp
inline DECLARE_FUNCTION(execGetInternalVariableEnum)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:675

---

#### SetInternalVariableFloat { #setinternalvariablefloat }

```cpp
void SetInternalVariableFloat(FName VariableName, float Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:705

---

#### SetInternalVariableVector { #setinternalvariablevector }

```cpp
void SetInternalVariableVector(FName VariableName, FVector Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:708

---

#### SetInternalVariableName { #setinternalvariablename }

```cpp
void SetInternalVariableName(FName VariableName, FName Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:711

---

#### SetInternalVariableEnum { #setinternalvariableenum }

```cpp
void SetInternalVariableEnum(FName VariableName, const int32 & Value)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:717

Write a wildcard enum value to an internal variable. Normalizes to int64 via the caller's FEnumProperty/FByteProperty and stores in the data block slot. The same representation every other enum consumer reads.

---

#### DECLARE_FUNCTION { #declare_function-3 }

`inline`

```cpp
inline DECLARE_FUNCTION(execSetInternalVariableEnum)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:718

---

#### OnPreTick { #onpretick }

`virtual`

```cpp
virtual void OnPreTick(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:765

##### Reimplemented by

- [`UComposableCameraCollisionPushNode::OnPreTick`](../nodes/UComposableCameraCollisionPushNode.md#onpretick-1)

---

#### OnPostTick { #onposttick }

`virtual`

```cpp
virtual void OnPostTick(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:766

---

#### DrawNodeDebug { #drawnodedebug-4 }

`virtual` `const` `inline`

```cpp
virtual inline void DrawNodeDebug(FComposableCameraDebugDrawSink & Draw, bool bViewerIsOutsideCamera) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:878

Called each frame when the `CCS.Debug.Viewport` CVar is enabled, for every node on the currently running camera. Override to draw world-space debug gizmos via [`FComposableCameraDebugDrawSink`](../structs/FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) that visualise this node's runtime state. E.g. a pivot sphere for PivotOffsetNode, a look-at line for LookAtNode, the collision trace for CollisionPushNode, a sampled spline path for SplineNode.

Access the owning camera via [`OwningCamera`](#owningcamera) and current-frame pin values via the usual `GetInputPinValue<T>()` / member-read path. This hook fires AFTER TickNode, so pin-backed UPROPERTYs still hold the resolved values from the most recent evaluation.

`bViewerIsOutsideCamera` mirrors the ticker's frustum-draw flag: true when the viewer is observing the camera from outside (F8 eject, SIE, or `CCS.Debug.Viewport.AlwaysShow`), false when the player is looking through the camera. Most gizmos (pivot spheres at distant characters, lines to look-at targets, spline polylines far in the world) can ignore this and draw unconditionally. Gizmos that sit AT the camera's own position (e.g. `CollisionPushNode`'s self-collision sphere) should gate on this bool so they don't hermetically seal the player inside the wireframe during live gameplay.

Default implementation does nothing. Compiled out in shipping builds.

##### Reimplemented by

- [`UComposableCameraCollisionPushNode::DrawNodeDebug`](../nodes/UComposableCameraCollisionPushNode.md#drawnodedebug-7)
- [`UComposableCameraCompositionFramingNode::DrawNodeDebug`](../nodes/UComposableCameraCompositionFramingNode.md#drawnodedebug-16)
- [`UComposableCameraFocusPullNode::DrawNodeDebug`](../nodes/UComposableCameraFocusPullNode.md#drawnodedebug-3)
- [`UComposableCameraHitchcockZoomNode::DrawNodeDebug`](../nodes/UComposableCameraHitchcockZoomNode.md#drawnodedebug-8)
- [`UComposableCameraLockOnAimPointNode::DrawNodeDebug`](../nodes/UComposableCameraLockOnAimPointNode.md#drawnodedebug-10)
- [`UComposableCameraLookAtNode::DrawNodeDebug`](../nodes/UComposableCameraLookAtNode.md#drawnodedebug)
- [`UComposableCameraOcclusionFadeNode::DrawNodeDebug`](../nodes/UComposableCameraOcclusionFadeNode.md#drawnodedebug-9)
- [`UComposableCameraPivotDampingNode::DrawNodeDebug`](../nodes/UComposableCameraPivotDampingNode.md#drawnodedebug-6)
- [`UComposableCameraPivotLookAheadNode::DrawNodeDebug`](../nodes/UComposableCameraPivotLookAheadNode.md#drawnodedebug-11)
- [`UComposableCameraPivotOffsetNode::DrawNodeDebug`](../nodes/UComposableCameraPivotOffsetNode.md#drawnodedebug-5)
- [`UComposableCameraReceivePivotActorNode::DrawNodeDebug`](../nodes/UComposableCameraReceivePivotActorNode.md#drawnodedebug-14)
- [`UComposableCameraRelativeFixedPoseNode::DrawNodeDebug`](../nodes/UComposableCameraRelativeFixedPoseNode.md#drawnodedebug-15)
- [`UComposableCameraScreenSpaceConstraintsNode::DrawNodeDebug`](../nodes/UComposableCameraScreenSpaceConstraintsNode.md#drawnodedebug-17)
- [`UComposableCameraScreenSpacePivotNode::DrawNodeDebug`](../nodes/UComposableCameraScreenSpacePivotNode.md#drawnodedebug-12)
- [`UComposableCameraSpiralNode::DrawNodeDebug`](../nodes/UComposableCameraSpiralNode.md#drawnodedebug-1)
- [`UComposableCameraSplineNode::DrawNodeDebug`](../splines/UComposableCameraSplineNode.md#drawnodedebug-2)
- [`UComposableCameraVolumeConstraintNode::DrawNodeDebug`](../nodes/UComposableCameraVolumeConstraintNode.md#drawnodedebug-13)

---

#### DrawNodeDebug2D { #drawnodedebug2d }

`virtual` `const` `inline`

```cpp
virtual inline void DrawNodeDebug2D(class UCanvas * Canvas, class APlayerController * PC) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:895

2D counterpart to DrawNodeDebug. Fires from a separate UDebugDrawService hook on the "Game" channel. Which means it runs during PIE-possessed play (and standalone), NOT during F8 eject (editor viewport doesn't route through the game channel). That lines up with what 2D overlays are good for: screen-space debug that the player-eye perspective answers and an external view cannot (safe-zone rectangles, projected pivot markers, HUD-space gizmos).

Canvas provides the 2D surface; PC is the local player controller whose view is being rendered (for ProjectWorldToScreen and aspect ratio queries). Either may be null in edge cases. Always check.

Default implementation does nothing. Compiled out in shipping builds.

##### Reimplemented by

- [`UComposableCameraScreenSpaceConstraintsNode::DrawNodeDebug2D`](../nodes/UComposableCameraScreenSpaceConstraintsNode.md#drawnodedebug2d-2)
- [`UComposableCameraScreenSpacePivotNode::DrawNodeDebug2D`](../nodes/UComposableCameraScreenSpacePivotNode.md#drawnodedebug2d-1)

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) > | [`OwningCamera`](#owningcamera)  |  |
| [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`OwningEvaluator`](#owningevaluator)  | Non-Actor evaluator owning this node when running outside [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase). |
| TObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`OwningPlayerCameraManager`](#owningplayercameramanager)  |  |
| [`FComposableCameraRuntimeDataBlock`](../structs/FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) * | [`RuntimeDataBlock`](#runtimedatablock)  | Runtime data block for the pin system. Set when running from a camera type asset. |
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex)  | This node's index in the camera type asset's NodeTemplates array. |

---

#### OwningCamera { #owningcamera }

```cpp
TObjectPtr< UComposableCameraInstance > OwningCamera { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:826

---

#### OwningEvaluator { #owningevaluator }

```cpp
FComposableCameraEvaluator * OwningEvaluator = nullptr
```

Type: [`FComposableCameraEvaluator`](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) *

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:829

Non-Actor evaluator owning this node when running outside [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase).

---

#### OwningPlayerCameraManager { #owningplayercameramanager }

```cpp
TObjectPtr< AComposableCameraPlayerCameraManager > OwningPlayerCameraManager { nullptr }
```

Type: TObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:832

---

#### RuntimeDataBlock { #runtimedatablock }

```cpp
FComposableCameraRuntimeDataBlock * RuntimeDataBlock = nullptr
```

Type: [`FComposableCameraRuntimeDataBlock`](../structs/FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) *

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:835

Runtime data block for the pin system. Set when running from a camera type asset.

---

#### RuntimeNodeIndex { #runtimenodeindex }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:838

This node's index in the camera type asset's NodeTemplates array.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`ShouldAutoResolveInputPins`](#shouldautoresolveinputpins) `virtual` `const` `inline` | Opt-out hook for the auto-resolve-before-tick behavior. Override and return false on nodes that manage their own pin reads (e.g. nodes whose UPROPERTYs must survive across frames or are written by external actors mid-tick). |
| `void` | [`OnModifierPropertyChanged`](#onmodifierpropertychanged) `virtual` `inline` | Override when a supported Modifier property owns derived runtime caches. |
| `void` | [`OnInitialize`](#oninitialize)  | Per-activation one-shot initialization. Called exactly once per camera activation, after OwningCamera / OwningPlayerCameraManager / RuntimeDataBlock have all been wired. This is the hook for caching refs, instantiating internal objects, reading exposed parameters, and seeding any per-activation state the node needs before the first Tick. |
| `void` | [`OnInitialize_Implementation`](#oninitialize_implementation-5) `virtual` `inline` |  |
| `void` | [`OnFirstTickNode`](#onfirstticknode)  | Called exactly once on the first TickNode after activation, immediately after [ResolveAllInputPins()](#resolveallinputpins) and immediately before [OnTickNode()](#onticknode). |
| `void` | [`OnFirstTickNode_Implementation`](#onfirstticknode_implementation) `virtual` `inline` |  |
| `void` | [`OnTickNode`](#onticknode)  | Main node logic implemented here. This node can read/write pin values and/or CameraPose. |
| `void` | [`OnTickNode_Implementation`](#onticknode_implementation-13) `virtual` `inline` |  |

---

#### ShouldAutoResolveInputPins { #shouldautoresolveinputpins }

`virtual` `const` `inline`

```cpp
virtual inline bool ShouldAutoResolveInputPins() const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:383

Opt-out hook for the auto-resolve-before-tick behavior. Override and return false on nodes that manage their own pin reads (e.g. nodes whose UPROPERTYs must survive across frames or are written by external actors mid-tick).

Default: true. Any node with a pin + matching UPROPERTY gets the member refreshed before every OnTickNode call.

---

#### OnModifierPropertyChanged { #onmodifierpropertychanged }

`virtual` `inline`

```cpp
virtual inline void OnModifierPropertyChanged(FName PropertyName)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:386

Override when a supported Modifier property owns derived runtime caches.

---

#### OnInitialize { #oninitialize }

```cpp
void OnInitialize()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:790

Per-activation one-shot initialization. Called exactly once per camera activation, after OwningCamera / OwningPlayerCameraManager / RuntimeDataBlock have all been wired. This is the hook for caching refs, instantiating internal objects, reading exposed parameters, and seeding any per-activation state the node needs before the first Tick.

Nodes that need the outgoing camera's pose (what BeginPlayNode used to receive as CurrentCameraPose) should read it via OwningPlayerCameraManager->GetCurrentCameraPose(). This is the same value AActor::BeginPlay was passing in when it called BeginPlayCamera.

BlueprintNativeEvent: Blueprint subclasses can override "InitializeNode" to replace the C++ implementation. C++ subclasses override OnInitialize_Implementation and should call Super when chaining.

NOTE: Input pin values are NOT yet resolved when this is called. Do not read pin-backed UPROPERTYs here to seed per-frame state. Use OnFirstTickNode instead, which runs after the first [ResolveAllInputPins()](#resolveallinputpins).

---

#### OnInitialize_Implementation { #oninitialize_implementation-5 }

`virtual` `inline`

```cpp
virtual inline void OnInitialize_Implementation()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:791

##### Reimplemented by

- [`UComposableCameraAutoRotateNode::OnInitialize_Implementation`](../nodes/UComposableCameraAutoRotateNode.md#oninitialize_implementation-4)
- [`UComposableCameraCollisionPushNode::OnInitialize_Implementation`](../nodes/UComposableCameraCollisionPushNode.md#oninitialize_implementation-15)
- [`UComposableCameraCompositionFramingNode::OnInitialize_Implementation`](../nodes/UComposableCameraCompositionFramingNode.md#oninitialize_implementation-27)
- [`UComposableCameraControlRotateNode::OnInitialize_Implementation`](../nodes/UComposableCameraControlRotateNode.md#oninitialize_implementation-16)
- [`UComposableCameraDirectionalMoveNode::OnInitialize_Implementation`](../nodes/UComposableCameraDirectionalMoveNode.md#oninitialize_implementation-21)
- [`UComposableCameraFieldOfViewNode::OnInitialize_Implementation`](../nodes/UComposableCameraFieldOfViewNode.md#oninitialize_implementation-6)
- [`UComposableCameraFocusPullNode::OnInitialize_Implementation`](../nodes/UComposableCameraFocusPullNode.md#oninitialize_implementation-3)
- [`UComposableCameraHitchcockZoomNode::OnInitialize_Implementation`](../nodes/UComposableCameraHitchcockZoomNode.md#oninitialize_implementation-17)
- [`UComposableCameraImpulseResolutionNode::OnInitialize_Implementation`](../nodes/UComposableCameraImpulseResolutionNode.md#oninitialize_implementation-24)
- [`UComposableCameraLockOnAimPointNode::OnInitialize_Implementation`](../nodes/UComposableCameraLockOnAimPointNode.md#oninitialize_implementation-19)
- [`UComposableCameraLookAtNode::OnInitialize_Implementation`](../nodes/UComposableCameraLookAtNode.md#oninitialize_implementation)
- [`UComposableCameraMixingCameraNode::OnInitialize_Implementation`](../nodes/UComposableCameraMixingCameraNode.md#oninitialize_implementation-10)
- [`UComposableCameraOcclusionFadeNode::OnInitialize_Implementation`](../nodes/UComposableCameraOcclusionFadeNode.md#oninitialize_implementation-18)
- [`UComposableCameraPivotDampingNode::OnInitialize_Implementation`](../nodes/UComposableCameraPivotDampingNode.md#oninitialize_implementation-11)
- [`UComposableCameraPivotLookAheadNode::OnInitialize_Implementation`](../nodes/UComposableCameraPivotLookAheadNode.md#oninitialize_implementation-20)
- [`UComposableCameraPivotOffsetNode::OnInitialize_Implementation`](../nodes/UComposableCameraPivotOffsetNode.md#oninitialize_implementation-7)
- [`UComposableCameraPivotRotateNode::OnInitialize_Implementation`](../nodes/UComposableCameraPivotRotateNode.md#oninitialize_implementation-8)
- [`UComposableCameraReceivePivotActorNode::OnInitialize_Implementation`](../nodes/UComposableCameraReceivePivotActorNode.md#oninitialize_implementation-25)
- [`UComposableCameraRelativeFixedPoseNode::OnInitialize_Implementation`](../nodes/UComposableCameraRelativeFixedPoseNode.md#oninitialize_implementation-26)
- [`UComposableCameraScalarDamperNode::OnInitialize_Implementation`](../nodes/UComposableCameraScalarDamperNode.md#oninitialize_implementation-12)
- [`UComposableCameraScreenSpaceConstraintsNode::OnInitialize_Implementation`](../nodes/UComposableCameraScreenSpaceConstraintsNode.md#oninitialize_implementation-28)
- [`UComposableCameraScreenSpacePivotNode::OnInitialize_Implementation`](../nodes/UComposableCameraScreenSpacePivotNode.md#oninitialize_implementation-22)
- [`UComposableCameraSetRotationNode::OnInitialize_Implementation`](../nodes/UComposableCameraSetRotationNode.md#oninitialize_implementation-9)
- [`UComposableCameraSpiralNode::OnInitialize_Implementation`](../nodes/UComposableCameraSpiralNode.md#oninitialize_implementation-1)
- [`UComposableCameraSplineNode::OnInitialize_Implementation`](../splines/UComposableCameraSplineNode.md#oninitialize_implementation-2)
- [`UComposableCameraTwoPointMoveNode::OnInitialize_Implementation`](../nodes/UComposableCameraTwoPointMoveNode.md#oninitialize_implementation-13)
- [`UComposableCameraVectorDamperNode::OnInitialize_Implementation`](../nodes/UComposableCameraVectorDamperNode.md#oninitialize_implementation-14)
- [`UComposableCameraVolumeConstraintNode::OnInitialize_Implementation`](../nodes/UComposableCameraVolumeConstraintNode.md#oninitialize_implementation-23)

---

#### OnFirstTickNode { #onfirstticknode }

```cpp
void OnFirstTickNode()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:811

Called exactly once on the first TickNode after activation, immediately after [ResolveAllInputPins()](#resolveallinputpins) and immediately before [OnTickNode()](#onticknode).

This is the correct place to seed per-frame state that depends on live input pin values (e.g. initializing a "last position" tracker to the actual runtime position rather than the UPROPERTY default). By the time this fires, all pin-backed UPROPERTYs on this node already hold their resolved runtime values.

The flag is reset in [Initialize()](#initialize-4), so re-activating the camera triggers this hook again on the new first frame.

Default implementation is empty. C++ subclasses override OnFirstTickNode_Implementation. Blueprint subclasses override "FirstTickNode".

---

#### OnFirstTickNode_Implementation { #onfirstticknode_implementation }

`virtual` `inline`

```cpp
virtual inline void OnFirstTickNode_Implementation()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:812

##### Reimplemented by

- [`UComposableCameraPivotDampingNode::OnFirstTickNode_Implementation`](../nodes/UComposableCameraPivotDampingNode.md#onfirstticknode_implementation-1)
- [`UComposableCameraPivotLookAheadNode::OnFirstTickNode_Implementation`](../nodes/UComposableCameraPivotLookAheadNode.md#onfirstticknode_implementation-2)

---

#### OnTickNode { #onticknode }

```cpp
void OnTickNode(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:821

Main node logic implemented here. This node can read/write pin values and/or CameraPose.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `DeltaTime` | `float` | Delta time for this frame. |
| `CurrentCameraPose` | const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | Current camera pose. |
| `OutCameraPose` | [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | Output camera pose for this node. |

---

#### OnTickNode_Implementation { #onticknode_implementation-13 }

`virtual` `inline`

```cpp
virtual inline void OnTickNode_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:822

##### Reimplemented by

- [`UComposableCameraAutoRotateNode::OnTickNode_Implementation`](../nodes/UComposableCameraAutoRotateNode.md#onticknode_implementation-12)
- [`UComposableCameraBooleanLogicNode::OnTickNode_Implementation`](../nodes/UComposableCameraBooleanLogicNode.md#onticknode_implementation-24)
- [`UComposableCameraBreakVectorNode::OnTickNode_Implementation`](../nodes/UComposableCameraBreakVectorNode.md#onticknode_implementation-17)
- [`UComposableCameraCameraOffsetNode::OnTickNode_Implementation`](../nodes/UComposableCameraCameraOffsetNode.md#onticknode_implementation-25)
- [`UComposableCameraClampNode::OnTickNode_Implementation`](../nodes/UComposableCameraClampNode.md#onticknode_implementation-2)
- [`UComposableCameraCollisionPushNode::OnTickNode_Implementation`](../nodes/UComposableCameraCollisionPushNode.md#onticknode_implementation-33)
- [`UComposableCameraCompareNode::OnTickNode_Implementation`](../nodes/UComposableCameraCompareNode.md#onticknode_implementation-8)
- [`UComposableCameraCompositionFramingNode::OnTickNode_Implementation`](../nodes/UComposableCameraCompositionFramingNode.md#onticknode_implementation-49)
- [`UComposableCameraControlRotateNode::OnTickNode_Implementation`](../nodes/UComposableCameraControlRotateNode.md#onticknode_implementation-34)
- [`UComposableCameraCurveSampleNode::OnTickNode_Implementation`](../nodes/UComposableCameraCurveSampleNode.md#onticknode_implementation-18)
- [`UComposableCameraDirectionalMoveNode::OnTickNode_Implementation`](../nodes/UComposableCameraDirectionalMoveNode.md#onticknode_implementation-41)
- [`UComposableCameraDoubleToFloatNode::OnTickNode_Implementation`](../nodes/UComposableCameraDoubleToFloatNode.md#onticknode_implementation-35)
- [`UComposableCameraExposureNode::OnTickNode_Implementation`](../nodes/UComposableCameraExposureNode.md#onticknode_implementation-9)
- [`UComposableCameraFieldOfViewNode::OnTickNode_Implementation`](../nodes/UComposableCameraFieldOfViewNode.md#onticknode_implementation-19)
- [`UComposableCameraFilmbackNode::OnTickNode_Implementation`](../nodes/UComposableCameraFilmbackNode.md#onticknode_implementation-10)
- [`UComposableCameraFloatToDoubleNode::OnTickNode_Implementation`](../nodes/UComposableCameraFloatToDoubleNode.md#onticknode_implementation-36)
- [`UComposableCameraFocusPullNode::OnTickNode_Implementation`](../nodes/UComposableCameraFocusPullNode.md#onticknode_implementation-11)
- [`UComposableCameraHitchcockZoomNode::OnTickNode_Implementation`](../nodes/UComposableCameraHitchcockZoomNode.md#onticknode_implementation-37)
- [`UComposableCameraImpulseResolutionNode::OnTickNode_Implementation`](../nodes/UComposableCameraImpulseResolutionNode.md#onticknode_implementation-46)
- [`UComposableCameraIsValidActorNode::OnTickNode_Implementation`](../nodes/UComposableCameraIsValidActorNode.md#onticknode_implementation-26)
- [`UComposableCameraLensNode::OnTickNode_Implementation`](../nodes/UComposableCameraLensNode.md#onticknode_implementation)
- [`UComposableCameraLerpNode::OnTickNode_Implementation`](../nodes/UComposableCameraLerpNode.md#onticknode_implementation-1)
- [`UComposableCameraLockOnAimPointNode::OnTickNode_Implementation`](../nodes/UComposableCameraLockOnAimPointNode.md#onticknode_implementation-39)
- [`UComposableCameraLookAtNode::OnTickNode_Implementation`](../nodes/UComposableCameraLookAtNode.md#onticknode_implementation-4)
- [`UComposableCameraMakeVectorNode::OnTickNode_Implementation`](../nodes/UComposableCameraMakeVectorNode.md#onticknode_implementation-14)
- [`UComposableCameraMixingCameraNode::OnTickNode_Implementation`](../nodes/UComposableCameraMixingCameraNode.md#onticknode_implementation-27)
- [`UComposableCameraOcclusionFadeNode::OnTickNode_Implementation`](../nodes/UComposableCameraOcclusionFadeNode.md#onticknode_implementation-38)
- [`UComposableCameraOrthographicNode::OnTickNode_Implementation`](../nodes/UComposableCameraOrthographicNode.md#onticknode_implementation-28)
- [`UComposableCameraPivotDampingNode::OnTickNode_Implementation`](../nodes/UComposableCameraPivotDampingNode.md#onticknode_implementation-29)
- [`UComposableCameraPivotLookAheadNode::OnTickNode_Implementation`](../nodes/UComposableCameraPivotLookAheadNode.md#onticknode_implementation-40)
- [`UComposableCameraPivotOffsetNode::OnTickNode_Implementation`](../nodes/UComposableCameraPivotOffsetNode.md#onticknode_implementation-20)
- [`UComposableCameraPivotRotateNode::OnTickNode_Implementation`](../nodes/UComposableCameraPivotRotateNode.md#onticknode_implementation-21)
- [`UComposableCameraPostProcessNode::OnTickNode_Implementation`](../nodes/UComposableCameraPostProcessNode.md#onticknode_implementation-22)
- [`UComposableCameraReceivePivotActorNode::OnTickNode_Implementation`](../nodes/UComposableCameraReceivePivotActorNode.md#onticknode_implementation-47)
- [`UComposableCameraRelativeFixedPoseNode::OnTickNode_Implementation`](../nodes/UComposableCameraRelativeFixedPoseNode.md#onticknode_implementation-48)
- [`UComposableCameraRemapNode::OnTickNode_Implementation`](../nodes/UComposableCameraRemapNode.md#onticknode_implementation-3)
- [`UComposableCameraRotationConstraints::OnTickNode_Implementation`](UComposableCameraRotationConstraints.md#onticknode_implementation-42)
- [`UComposableCameraScalarDamperNode::OnTickNode_Implementation`](../nodes/UComposableCameraScalarDamperNode.md#onticknode_implementation-30)
- [`UComposableCameraScalarMathNode::OnTickNode_Implementation`](../nodes/UComposableCameraScalarMathNode.md#onticknode_implementation-15)
- [`UComposableCameraScreenSpaceConstraintsNode::OnTickNode_Implementation`](../nodes/UComposableCameraScreenSpaceConstraintsNode.md#onticknode_implementation-50)
- [`UComposableCameraScreenSpacePivotNode::OnTickNode_Implementation`](../nodes/UComposableCameraScreenSpacePivotNode.md#onticknode_implementation-44)
- [`UComposableCameraSelectNode::OnTickNode_Implementation`](../nodes/UComposableCameraSelectNode.md#onticknode_implementation-5)
- [`UComposableCameraSetRotationNode::OnTickNode_Implementation`](../nodes/UComposableCameraSetRotationNode.md#onticknode_implementation-23)
- [`UComposableCameraSpiralNode::OnTickNode_Implementation`](../nodes/UComposableCameraSpiralNode.md#onticknode_implementation-6)
- [`UComposableCameraSplineNode::OnTickNode_Implementation`](../splines/UComposableCameraSplineNode.md#onticknode_implementation-7)
- [`UComposableCameraTwoPointMoveNode::OnTickNode_Implementation`](../nodes/UComposableCameraTwoPointMoveNode.md#onticknode_implementation-31)
- [`UComposableCameraVectorDamperNode::OnTickNode_Implementation`](../nodes/UComposableCameraVectorDamperNode.md#onticknode_implementation-32)
- [`UComposableCameraVectorMathNode::OnTickNode_Implementation`](../nodes/UComposableCameraVectorMathNode.md#onticknode_implementation-16)
- [`UComposableCameraViewTargetProxyNode::OnTickNode_Implementation`](../nodes/UComposableCameraViewTargetProxyNode.md#onticknode_implementation-43)
- [`UComposableCameraVolumeConstraintNode::OnTickNode_Implementation`](../nodes/UComposableCameraVolumeConstraintNode.md#onticknode_implementation-45)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bHasHadFirstTick`](#bhashadfirsttick)  | Set to true after the first TickNode call. Cleared by [Initialize()](#initialize-4) so re-activation re-triggers OnFirstTickNode on the new first frame. |
| `bool` | [`bHasBlueprintFirstTickOverride`](#bhasblueprintfirsttickoverride)  | Cached once at construction/init so native C++ nodes call _Implementation directly via vtable instead of UHT's per-frame FindFunctionChecked + ProcessEvent. |
| `bool` | [`bHasBlueprintTickOverride`](#bhasblueprinttickoverride)  |  |
| `TArray< int32, TInlineAllocator< 4 > >` | [`ModifierOverrideFieldOffsets`](#modifieroverridefieldoffsets)  | Field offsets protected from per-frame pin auto-resolution by the active PCM modifier. Inline storage covers normal modifier sizes without a heap allocation; populated only during camera construction. |
| TArray< [`FComposableCameraModifierPinOverrideBinding`](../structs/FComposableCameraModifierPinOverrideBinding.md#fcomposablecameramodifierpinoverridebinding), TInlineAllocator< 4 > > | [`InPlaceModifierPinOverrides`](#inplacemodifierpinoverrides)  | Explicit pin reader cache shared by in-place and one-shot Custom modifiers. |
| `TArray< FCachedSubobjectPinBinding >` | [`CachedActiveSubobjectPinBindings`](#cachedactivesubobjectpinbindings)  |  |
| TConstArrayView< struct [`FComposableCameraCompiledPinCopyOp`](../structs/FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) > | [`CompiledPinCopyOps`](#compiledpincopyops)  |  |
| TConstArrayView< struct [`FComposableCameraCompiledOutputPinSlot`](../structs/FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) > | [`CompiledOutputPins`](#compiledoutputpins)  |  |
| `bool` | [`bHasCompiledPinSlices`](#bhascompiledpinslices)  |  |
| TSharedPtr< const [`FComposableCameraNodePinBindingTable`](../structs/FComposableCameraNodePinBindingTable.md#fcomposablecameranodepinbindingtable) > | [`CachedNativePinBindings`](#cachednativepinbindings)  |  |

---

#### bHasHadFirstTick { #bhashadfirsttick }

```cpp
bool bHasHadFirstTick = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:396

Set to true after the first TickNode call. Cleared by [Initialize()](#initialize-4) so re-activation re-triggers OnFirstTickNode on the new first frame.

---

#### bHasBlueprintFirstTickOverride { #bhasblueprintfirsttickoverride }

```cpp
bool bHasBlueprintFirstTickOverride = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:400

Cached once at construction/init so native C++ nodes call _Implementation directly via vtable instead of UHT's per-frame FindFunctionChecked + ProcessEvent.

---

#### bHasBlueprintTickOverride { #bhasblueprinttickoverride }

```cpp
bool bHasBlueprintTickOverride = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:401

---

#### ModifierOverrideFieldOffsets { #modifieroverridefieldoffsets }

```cpp
TArray< int32, TInlineAllocator< 4 > > ModifierOverrideFieldOffsets
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:409

Field offsets protected from per-frame pin auto-resolution by the active PCM modifier. Inline storage covers normal modifier sizes without a heap allocation; populated only during camera construction.

---

#### InPlaceModifierPinOverrides { #inplacemodifierpinoverrides }

```cpp
TArray< FComposableCameraModifierPinOverrideBinding, TInlineAllocator< 4 > > InPlaceModifierPinOverrides
```

Type: TArray< [`FComposableCameraModifierPinOverrideBinding`](../structs/FComposableCameraModifierPinOverrideBinding.md#fcomposablecameramodifierpinoverridebinding), TInlineAllocator< 4 > >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:413

Explicit pin reader cache shared by in-place and one-shot Custom modifiers.

---

#### CachedActiveSubobjectPinBindings { #cachedactivesubobjectpinbindings }

```cpp
TArray< FCachedSubobjectPinBinding > CachedActiveSubobjectPinBindings
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:465

---

#### CompiledPinCopyOps { #compiledpincopyops }

```cpp
TConstArrayView< struct FComposableCameraCompiledPinCopyOp > CompiledPinCopyOps
```

Type: TConstArrayView< struct [`FComposableCameraCompiledPinCopyOp`](../structs/FComposableCameraCompiledPinCopyOp.md#fcomposablecameracompiledpincopyop) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:486

---

#### CompiledOutputPins { #compiledoutputpins }

```cpp
TConstArrayView< struct FComposableCameraCompiledOutputPinSlot > CompiledOutputPins
```

Type: TConstArrayView< struct [`FComposableCameraCompiledOutputPinSlot`](../structs/FComposableCameraCompiledOutputPinSlot.md#fcomposablecameracompiledoutputpinslot) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:487

---

#### bHasCompiledPinSlices { #bhascompiledpinslices }

```cpp
bool bHasCompiledPinSlices = false
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:488

---

#### CachedNativePinBindings { #cachednativepinbindings }

```cpp
TSharedPtr< const FComposableCameraNodePinBindingTable > CachedNativePinBindings
```

Type: TSharedPtr< const [`FComposableCameraNodePinBindingTable`](../structs/FComposableCameraNodePinBindingTable.md#fcomposablecameranodepinbindingtable) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:493

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`CacheBlueprintDispatchFlags`](#cacheblueprintdispatchflags)  |  |
| `void` | [`AutoDeclareSubobjectPins`](#autodeclaresubobjectpins) `const` | Auto-iterate all Instanced UPROPERTY fields and declare their child pins. |
| `void` | [`DeclareSubobjectPins`](#declaresubobjectpins) `const` |  |
| `void` | [`AutoApplySubobjectPinValues`](#autoapplysubobjectpinvalues)  | Auto-iterate all Instanced UPROPERTY fields and apply resolved pin values. |
| `void` | [`ApplySubobjectPinValues`](#applysubobjectpinvalues)  |  |
| `void` | [`ApplySubobjectPinValuesAndCache`](#applysubobjectpinvaluesandcache)  |  |
| `void` | [`ResolveCachedSubobjectPins`](#resolvecachedsubobjectpins)  |  |
| `bool` | [`ReadBPEnumPropertyAsInt64`](#readbpenumpropertyasint64) `const` | Shared helper used by all enum CustomThunks to normalize a Blueprint-side enum property (FEnumProperty or FByteProperty) into the data block's canonical int64 representation. Returns false if the property is not an enum-backed numeric type. |
| `void` | [`WriteEnumInt64ToBPProperty`](#writeenumint64tobpproperty) `const` | Inverse of ReadBPEnumPropertyAsInt64: narrow-cast a normalized int64 into the caller's enum property (FEnumProperty underlying numeric width, or FByteProperty uint8). No-op on unknown kinds. Non-const because DECLARE_FUNCTION inline thunks need a matching this-pointer. The write itself is into the caller's memory, not the node. |

---

#### CacheBlueprintDispatchFlags { #cacheblueprintdispatchflags }

```cpp
void CacheBlueprintDispatchFlags()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:402

---

#### AutoDeclareSubobjectPins { #autodeclaresubobjectpins }

`const`

```cpp
void AutoDeclareSubobjectPins(TArray< FComposableCameraNodePinDeclaration > & OutPins) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:437

Auto-iterate all Instanced UPROPERTY fields and declare their child pins.

---

#### DeclareSubobjectPins { #declaresubobjectpins }

`const`

```cpp
void DeclareSubobjectPins(FName SubobjectPropertyName, const UObject * Subobject, TArray< FComposableCameraNodePinDeclaration > & OutPins) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:438

---

#### AutoApplySubobjectPinValues { #autoapplysubobjectpinvalues }

```cpp
void AutoApplySubobjectPinValues()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:444

Auto-iterate all Instanced UPROPERTY fields and apply resolved pin values.

---

#### ApplySubobjectPinValues { #applysubobjectpinvalues }

```cpp
void ApplySubobjectPinValues(FName SubobjectPropertyName, UObject * Subobject)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:445

---

#### ApplySubobjectPinValuesAndCache { #applysubobjectpinvaluesandcache }

```cpp
void ApplySubobjectPinValuesAndCache(FName SubobjectPropertyName, FName TopLevelPropertyName, int32 TopLevelPropertyOffset, UObject * Subobject)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:448

---

#### ResolveCachedSubobjectPins { #resolvecachedsubobjectpins }

```cpp
void ResolveCachedSubobjectPins()
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:453

---

#### ReadBPEnumPropertyAsInt64 { #readbpenumpropertyasint64 }

`const`

```cpp
bool ReadBPEnumPropertyAsInt64(const FProperty * ValueProperty, const void * ValuePtr, int64 & OutValue) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:755

Shared helper used by all enum CustomThunks to normalize a Blueprint-side enum property (FEnumProperty or FByteProperty) into the data block's canonical int64 representation. Returns false if the property is not an enum-backed numeric type.

---

#### WriteEnumInt64ToBPProperty { #writeenumint64tobpproperty }

`const`

```cpp
void WriteEnumInt64ToBPProperty(const FProperty * OutValueProperty, void * OutValuePtr, int64 Value) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:762

Inverse of ReadBPEnumPropertyAsInt64: narrow-cast a normalized int64 into the caller's enum property (FEnumProperty underlying numeric width, or FByteProperty uint8). No-op on unknown kinds. Non-const because DECLARE_FUNCTION inline thunks need a matching this-pointer. The write itself is into the caller's memory, not the node.
