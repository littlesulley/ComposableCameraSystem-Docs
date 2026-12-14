

# Functions

---

### DECLARE_DELEGATE_TwoParams { #declare_delegate_twoparams }

```cpp
DECLARE_DELEGATE_TwoParams(FOpenShotEditorRequest, FComposableCameraShot *, UObject *)
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:30

Bridge for "open the Shot Editor for this Shot" calls coming from runtime UFUNCTION(CallInEditor) buttons and Sequencer / asset-editor entry points without the runtime module depending on the editor module.

The runtime module declares the hook and exposes a guarded execute helper; the editor module binds the hook in `FComposableCameraSystemEditorModule::StartupModule` to the actual tab-spawning logic in `Editors/ComposableCameraShotEditor.h`.

Parameters:

* `Shot` : pointer to the Shot data the editor should bind to. Must remain valid for as long as the host UObject is alive (the editor stores a raw pointer + a TWeakObjectPtr to the host for liveness checks).
* `HostObject`: the UObject that OWNS `Shot` (e.g. the [`UComposableCameraCompositionFramingNode`](../nodes/UComposableCameraCompositionFramingNode.md#ucomposablecameracompositionframingnode) whose UPROPERTY is the Shot). Used by the editor for transaction context, MarkPackageDirty, and liveness invalidation when the host is GC'd.

---

### DECLARE_DELEGATE_RetVal_OneParam { #declare_delegate_retval_oneparam }

```cpp
DECLARE_DELEGATE_RetVal_OneParam(bool, FGetActiveEditorViewportSize, FIntPoint &)
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:65

Editor-world viewport size resolver. Bound by the editor module to `GEditor->GetActiveViewport()->GetSizeXY()` (or the perspective level viewport's size). Lets runtime helpers - `TryGetEffectiveViewportSize` specifically - return the actual editor-scrub viewport dimensions instead of a hardcoded 1920x1080 fallback. Without this, the Composition Solver runs with a wrong aspect during editor scrub of LS Spawnables, causing anchor screen positions to drift from what designers see in the Shot Editor preview.

Returns false when no editor viewport is resolvable (cooked builds, very early startup, headless commandlet) - caller falls back through later resolution steps.

---

### DECLARE_DELEGATE_RetVal_ThreeParams { #declare_delegate_retval_threeparams }

```cpp
DECLARE_DELEGATE_RetVal_ThreeParams(bool, FGetEditorSequencerPlaybackDelta, const AActor *, float, float &)
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:94

Editor Sequencer playback delta resolver for runtime-owned LS components.

Runtime Level Sequence playback can find a ULevelSequencePlayer directly. Pure editor Sequencer preview is driven by ISequencer instead, which lives in the editor module. This hook lets [UComposableCameraLevelSequenceComponent](../uobjects-other/UComposableCameraLevelSequenceComponent.md#ucomposablecameralevelsequencecomponent) scale history-dependent node DeltaTime by the editor Sequencer playback speed without adding an editor dependency to the runtime module.

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam { #declare_dynamic_multicast_delegate_oneparam }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FComposableCameraTransitionEventDelegate, const FComposableCameraTransitionEvent &, Event)
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:57

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam { #declare_dynamic_multicast_delegate_oneparam-1 }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTickFloatCurve, float, Value)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:11

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE { #declare_dynamic_multicast_delegate }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnCompleteFloatCurve)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:12

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam { #declare_dynamic_multicast_delegate_oneparam-2 }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnComposableCameraInstanceRetired, UComposableCameraInstance *, CameraInstance)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraInstance.h:26

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE { #declare_dynamic_multicast_delegate-1 }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnCutsceneSequenceFinished)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:18

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam { #declare_dynamic_multicast_delegate_oneparam-3 }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE_OneParam(FOnTickVectorCurve, FVector, Value)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:11

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE { #declare_dynamic_multicast_delegate-2 }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE(FOnCompleteVectorCurve)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:12

---

### DECLARE_DYNAMIC_DELEGATE_OneParam { #declare_dynamic_delegate_oneparam }

```cpp
DECLARE_DYNAMIC_DELEGATE_OneParam(FOnCameraFinishConstructed, UComposableCameraInstance *, Camera)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:303

Called when the camera instance finishes constructed, before BeginPlayCamera is called.

---

### SerializeComposableCameraDebugPrimitives { #serializecomposablecameradebugprimitives }

```cpp
bool SerializeComposableCameraDebugPrimitives(const TArray< FComposableCameraDebugPrimitive > & Primitives, TArray< uint8 > & OutBytes)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:149

---

### DeserializeComposableCameraDebugPrimitives { #deserializecomposablecameradebugprimitives }

```cpp
bool DeserializeComposableCameraDebugPrimitives(const TArray< uint8 > & Bytes, TArray< FComposableCameraDebugPrimitive > & OutPrimitives)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:153

---

### DoesComposableCameraEvaluationMatchActiveFrame { #doescomposablecameraevaluationmatchactiveframe }

```cpp
bool DoesComposableCameraEvaluationMatchActiveFrame(const FComposableCameraActiveTraceFrame & ActiveFrame, const FComposableCameraEvaluationTraceFrame & EvaluationFrame)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:157

---

### DECLARE_LOG_CATEGORY_EXTERN { #declare_log_category_extern }

```cpp
DECLARE_LOG_CATEGORY_EXTERN(LogComposableCameraSystem, Log, All)
```

Defined in Source/ComposableCameraSystem/Public/ComposableCameraSystemModule.h:23

---

### DECLARE_STATS_GROUP { #declare_stats_group }

```cpp
DECLARE_STATS_GROUP(TEXT("ComposableCamera"), STATGROUP_CCS, STATCAT_Advanced)
```

Defined in Source/ComposableCameraSystem/Public/ComposableCameraSystemModule.h:33

---

### IsBytewiseSafeStruct { #isbytewisesafestruct }

`inline`

```cpp
inline bool IsBytewiseSafeStruct(const UScriptStruct * Struct)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:484

Raw transport requires both bytewise C++ copy safety and no GC work. POD can be inferred by UHT for legacy raw-pointer structs; it is not an assurance that the payload contains no references. Reflected reference fields and custom struct ARO must use the typed FInstancedStruct pool. This check runs during layout/import, not once per node tick.

---

### TryMapPropertyToPinType { #trymappropertytopintype }

`inline`

```cpp
inline bool TryMapPropertyToPinType(const FProperty * Property, EComposableCameraPinType & OutPinType, UScriptStruct *& OutStructType, UEnum *& OutEnumType, UFunction ** OutSignatureFunction = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:549

Attempt to map an FProperty (from UClass reflection) to an [EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype).

Returns true if the property type has a direct pin-type mapping. Returns false for unsupported types (arrays, maps, sets, Instanced object properties, FString, etc.).

For Enum-typed properties (`FEnumProperty` for `enum class`, or `FByteProperty` whose IntPropertyEnum is set), OutEnumType receives the backing UEnum*. Generic Struct properties map to built-in math pins or a generic Struct pin. Generic structs use raw bytes only when [`IsBytewiseSafeStruct`](#isbytewisesafestruct) permits it; all others use typed storage. Both metadata outputs are cleared on entry.

Used by DeclareSubobjectPins to auto-discover exposable sub-properties of an Instanced UObject, and by ApplySubobjectPinValues to dispatch typed reads.

---

### GetPinTypeSize { #getpintypesize }

`inline`

```cpp
inline int32 GetPinTypeSize(EComposableCameraPinType PinType, UScriptStruct * StructType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:661

Returns the size in bytes of a given pin type. For Struct types, returns 0. Caller must query StructType->GetStructureSize().

---

### GetVariableSlotSize { #getvariableslotsize }

`inline`

```cpp
inline int32 GetVariableSlotSize(EComposableCameraPinType PinType, UScriptStruct * StructType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:705

Resolve the value to store in [`FComposableCameraExecEntry::VariableSlotSize`](../structs/FComposableCameraExecEntry.md#variableslotsize) for a SetVariable exec entry whose target variable has the given (PinType, StructType).

For POD pin types (including bytewise-safe USTRUCTs like FVector / FRotator / FTransform / user POD structs), returns the byte size to copy at runtime.

For non-POD struct pin types, returns [`FComposableCameraExecEntry::StructSlotSentinel`](../structs/FComposableCameraExecEntry.md#structslotsentinel). Returning 0 here would cause the runtime SetVariable handler's `<= 0` early out to silently skip every Set on a non-POD struct variable. The sentinel passes that gate; the runtime then routes to `RuntimeDataBlock::CopySlot` which dispatches on storage class via `IsStructSlotOffset` and ignores the byte-size argument when the struct branch fires.

Used by editor-side exec-chain construction (`UComposableCameraNodeGraph:: BuildVariableLookup`) so the same dispatch rule lands on every SetVariable entry regardless of which graph phase recorded it.

---

### GetPinTypeAlignment { #getpintypealignment }

`inline`

```cpp
inline int32 GetPinTypeAlignment(EComposableCameraPinType PinType, UScriptStruct * StructType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:719

Returns the alignment requirement of a given pin type.

---

### DECLARE_MULTICAST_DELEGATE { #declare_multicast_delegate }

```cpp
DECLARE_MULTICAST_DELEGATE(FOnTransitionFinishes)
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:17

---

### DECLARE_DYNAMIC_DELEGATE_RetVal { #declare_dynamic_delegate_retval }

```cpp
DECLARE_DYNAMIC_DELEGATE_RetVal(TArray< float >, FOnReceiveMixingCameraWeights)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraMixingCameraNode.h:13

---

### DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams { #declare_dynamic_multicast_delegate_threeparams }

```cpp
DECLARE_DYNAMIC_MULTICAST_DELEGATE_ThreeParams(FOnComposableCameraAutoDirectorRuleChanged, FName, PreviousRuleName, FName, NewRuleName, int32, NewRuleIndex)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraAutoDirectorComponent.h:19
