
# FComposableCameraInternalVariable { #fcomposablecamerainternalvariable }

```cpp
#include <ComposableCameraTypeAsset.h>
```

```cpp
struct FComposableCameraInternalVariable
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:139

Describes a camera-level variable (internal or caller-exposed).

This is the struct used for BOTH InternalVariables and ExposedVariables on [UComposableCameraTypeAsset](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset). The two arrays share the same field layout and the runtime also stores both in a single FNameffset map. The distinction lives purely at the authoring surface: which array an entry lives in.

* InternalVariables: node-only slots. InitialValueString is applied at camera instantiation; callers have no way to override it.
* ExposedVariables: same node-level read/write semantics, but the caller's [FComposableCameraParameterBlock](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) may override the initial value at activation time (by keying on VariableName, same channel used for ExposedParameters). After activation, there is no external read/write API for them. They behave exactly like internal variables from that point on.

All fields apply to both usages; none are ignored in either case.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`VariableGuid`](#variableguid-1)  | Stable identifier for this variable, independent of VariableName. |
| `FName` | [`VariableName`](#variablename-2)  | Name of this variable. |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`VariableType`](#variabletype)  |  |
| `TObjectPtr< UScriptStruct >` | [`StructType`](#structtype-4)  |  |
| `TObjectPtr< UEnum >` | [`EnumType`](#enumtype-1)  | For VariableType == Enum: the specific UEnum this variable represents. Stored internally as a normalized int64 (matching Enum pin behavior). |
| `FInstancedPropertyBag` | [`InitialValueBag`](#initialvaluebag)  | Typed initial value at camera instantiation backed by UE's FInstancedPropertyBag. Stores a single property named InitialValuePropertyName matching (VariableType, StructType, EnumType). |
| `FString` | [`InitialValueString`](#initialvaluestring)  | Legacy string-serialized initial value retained for backward compatibility with existing assets and tests. Auto-migrated into InitialValueBag in PostLoad. |
| `bool` | [`bResetEveryFrame`](#breseteveryframe)  | If true, the variable resets to InitialValue at the start of every frame (before node execution). If false, the variable persists across frames. |
| `FText` | [`Tooltip`](#tooltip-1)  |  |

---

#### VariableGuid { #variableguid-1 }

```cpp
FGuid VariableGuid
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:158

Stable identifier for this variable, independent of VariableName.

VariableName is the user-facing key used at runtime to look up values in the ParameterBlock / RuntimeDataBlock, but the editor needs a separate identity that survives renames so existing Get/Set variable graph nodes can follow a variable across a rename in the Details panel. The editor's UComposableCameraVariableGraphNode tracks its variable by this GUID, and the toolkit populates a missing GUID lazily on load (see [UComposableCameraTypeAsset::PostLoad](../data-assets/UComposableCameraTypeAsset.md#postload)).

This field is never read by the runtime. It exists purely for editor identity tracking and serialization round-trip.

---

#### VariableName { #variablename-2 }

```cpp
FName VariableName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:168

Name of this variable.

Serves both as the runtime lookup key (ParameterBlock / RuntimeDataBlock) and as the display label in the graph editor context menu and on Get/Set variable nodes. There is no separate DisplayName. The FName IS the display name. Renames are tracked via VariableGuid so existing Get/Set graph nodes follow the variable through edits in the Details panel.

---

#### VariableType { #variabletype }

```cpp
EComposableCameraPinType VariableType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:171

---

#### StructType { #structtype-4 }

```cpp
TObjectPtr< UScriptStruct > StructType = nullptr
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:174

---

#### EnumType { #enumtype-1 }

```cpp
TObjectPtr< UEnum > EnumType = nullptr
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:179

For VariableType == Enum: the specific UEnum this variable represents. Stored internally as a normalized int64 (matching Enum pin behavior).

---

#### InitialValueBag { #initialvaluebag }

```cpp
FInstancedPropertyBag InitialValueBag
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:184

Typed initial value at camera instantiation backed by UE's FInstancedPropertyBag. Stores a single property named InitialValuePropertyName matching (VariableType, StructType, EnumType).

---

#### InitialValueString { #initialvaluestring }

```cpp
FString InitialValueString
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:189

Legacy string-serialized initial value retained for backward compatibility with existing assets and tests. Auto-migrated into InitialValueBag in PostLoad.

---

#### bResetEveryFrame { #breseteveryframe }

```cpp
bool bResetEveryFrame = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:194

If true, the variable resets to InitialValue at the start of every frame (before node execution). If false, the variable persists across frames.

---

#### Tooltip { #tooltip-1 }

```cpp
FText Tooltip
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:197

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`HasTypedInitialValue`](#hastypedinitialvalue) `const` | True when InitialValueBag holds a typed property matching (VariableType, StructType, EnumType). |
| `bool` | [`MigrateLegacyInitialValueString`](#migratelegacyinitialvaluestring)  | Migrate non-empty legacy InitialValueString into InitialValueBag and clear InitialValueString on success. |
| `FString` | [`GetInitialValueAsString`](#getinitialvalueasstring) `const` | Export the effective initial value as a string (reads InitialValueBag first, falls back to InitialValueString). |
| `bool` | [`CopyInitialValueIntoBlock`](#copyinitialvalueintoblock) `const` | Copy the effective initial value into OutBlock under VariableName (typed bag first, zero string parsing). |

---

#### HasTypedInitialValue { #hastypedinitialvalue }

`const`

```cpp
bool HasTypedInitialValue() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:202

True when InitialValueBag holds a typed property matching (VariableType, StructType, EnumType).

---

#### MigrateLegacyInitialValueString { #migratelegacyinitialvaluestring }

```cpp
bool MigrateLegacyInitialValueString()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:205

Migrate non-empty legacy InitialValueString into InitialValueBag and clear InitialValueString on success.

---

#### GetInitialValueAsString { #getinitialvalueasstring }

`const`

```cpp
FString GetInitialValueAsString() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:208

Export the effective initial value as a string (reads InitialValueBag first, falls back to InitialValueString).

---

#### CopyInitialValueIntoBlock { #copyinitialvalueintoblock }

`const`

```cpp
bool CopyInitialValueIntoBlock(FComposableCameraParameterBlock & OutBlock, FString * OutError = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:211

Copy the effective initial value into OutBlock under VariableName (typed bag first, zero string parsing).

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `const FName` | [`InitialValuePropertyName`](#initialvaluepropertyname) `static` |  |

---

#### InitialValuePropertyName { #initialvaluepropertyname }

`static`

```cpp
const FName InitialValuePropertyName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:199
