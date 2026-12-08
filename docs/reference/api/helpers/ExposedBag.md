
# ExposedBag { #exposedbag }

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`AddDescIfSupported`](#adddescifsupported)  | Build a single FPropertyBagPropertyDesc and, if the pin type is representable in a property bag, append it to OutDescs. Returns false for types we intentionally skip (currently just Delegate). |
| `void` | [`CopyBagValueIntoBlock`](#copybagvalueintoblock)  | Copy a single bag value (keyed by Name) into OutBlock via the matching [FComposableCameraParameterBlock](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) typed setter. If TargetBlockName is set, stores under TargetBlockName instead of Name. If the bag has no value for Name, the block is left untouched and the camera will fall back to the node's authored default during ApplyParameterBlock. |
| `bool` | [`MatchesPinType`](#matchespintype)  | Returns true when Desc's stored bag type and metadata match the requested pin type. |
| `bool` | [`SetBagValueFromString`](#setbagvaluefromstring)  | Ensure Bag contains a property named Name matching (PinType, StructType, EnumType) and populate it from ValueString using the canonical ApplyStringValue parser. Empty ValueString leaves the typed property default-initialized and succeeds. |
| `bool` | [`CopyBagValueToString`](#copybagvaluetostring)  | Export a typed property from Bag into Unreal's ExportText string format (or asset path / "None" for Object/Actor, or enum entry name for Enum). Returns false if Name is missing or its stored type does not match. |

---

#### AddDescIfSupported { #adddescifsupported }

```cpp
bool AddDescIfSupported(FName Name, EComposableCameraPinType PinType, const UScriptStruct * StructType, const UEnum * EnumType, TArray< FPropertyBagPropertyDesc > & OutDescs, const FInstancedPropertyBag * ExistingBag = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraExposedBagUtils.h:32

Build a single FPropertyBagPropertyDesc and, if the pin type is representable in a property bag, append it to OutDescs. Returns false for types we intentionally skip (currently just Delegate).

The descriptor's PropertyFlags include CPF_Edit | CPF_Interp. CPF_Interp is what Sequencer's FindPropertySetter checks to decide whether the leaf is keyable. Without it CanKeyProperty returns false on every leaf and any track-editor parameter menu collapses. The flag propagates onto the dynamic FProperty that UPropertyBag::GetOrCreateFromDescs creates.

Centralised here so both the LS Component ([FComposableCameraTypeAssetReference](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference)) and the Patch Section ([UMovieSceneComposableCameraPatchSection](../uobjects-other/UMovieSceneComposableCameraPatchSection.md#umoviescenecomposablecamerapatchsection)) use the exact same descriptor shape. Divergence there would mean only one of the two surfaces is keyable in Sequencer.

---

#### CopyBagValueIntoBlock { #copybagvalueintoblock }

```cpp
void CopyBagValueIntoBlock(const FInstancedPropertyBag & Bag, FName Name, EComposableCameraPinType PinType, const UScriptStruct * StructType, const UEnum * EnumType, FComposableCameraParameterBlock & OutBlock, FName TargetBlockName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraExposedBagUtils.h:47

Copy a single bag value (keyed by Name) into OutBlock via the matching [FComposableCameraParameterBlock](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) typed setter. If TargetBlockName is set, stores under TargetBlockName instead of Name. If the bag has no value for Name, the block is left untouched and the camera will fall back to the node's authored default during ApplyParameterBlock.

---

#### MatchesPinType { #matchespintype }

```cpp
bool MatchesPinType(const FPropertyBagPropertyDesc & Desc, EComposableCameraPinType PinType, const UScriptStruct * StructType, const UEnum * EnumType)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraExposedBagUtils.h:57

Returns true when Desc's stored bag type and metadata match the requested pin type.

---

#### SetBagValueFromString { #setbagvaluefromstring }

```cpp
bool SetBagValueFromString(FInstancedPropertyBag & Bag, FName Name, EComposableCameraPinType PinType, const UScriptStruct * StructType, const UEnum * EnumType, const FString & ValueString, FString * OutError = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraExposedBagUtils.h:68

Ensure Bag contains a property named Name matching (PinType, StructType, EnumType) and populate it from ValueString using the canonical ApplyStringValue parser. Empty ValueString leaves the typed property default-initialized and succeeds.

---

#### CopyBagValueToString { #copybagvaluetostring }

```cpp
bool CopyBagValueToString(const FInstancedPropertyBag & Bag, FName Name, EComposableCameraPinType PinType, const UScriptStruct * StructType, const UEnum * EnumType, FString & OutString)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraExposedBagUtils.h:82

Export a typed property from Bag into Unreal's ExportText string format (or asset path / "None" for Object/Actor, or enum entry name for Enum). Returns false if Name is missing or its stored type does not match.
