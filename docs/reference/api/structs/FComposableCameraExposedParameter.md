
# FComposableCameraExposedParameter { #fcomposablecameraexposedparameter }

```cpp
#include <ComposableCameraTypeAsset.h>
```

```cpp
struct FComposableCameraExposedParameter
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:64

Describes a parameter exposed to callers from a camera type asset. Created when a designer right-clicks a node input pin and selects "Expose as Camera Parameter".

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`ParameterName`](#parametername)  | Unique name of the parameter (used in K2Node pins, DataTable columns, and ParameterBlock keys). |
| `FText` | [`DisplayName`](#displayname)  | Display name shown in the editor and K2Node. |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-4)  | The data type of this parameter (mirrors the source node pin's type). |
| `TObjectPtr< UScriptStruct >` | [`StructType`](#structtype-3)  | For Struct types: the specific USTRUCT. |
| `TObjectPtr< UEnum >` | [`EnumType`](#enumtype)  | For Enum types: the specific UEnum. Mirrors the source node pin's EnumType. |
| `TObjectPtr< UFunction >` | [`SignatureFunction`](#signaturefunction)  | For Delegate types: the UFunction defining the delegate signature. Mirrors the source node pin's SignatureFunction. Used by the editor to emit a PC_Delegate pin with the correct MemberReference. Ignored for other pin types. |
| `int32` | [`TargetNodeIndex`](#targetnodeindex-1)  | Which node this parameter feeds into (index in NodeTemplates). |
| `FName` | [`TargetPinName`](#targetpinname-1)  | Which input pin on the target node this parameter feeds into. |
| `bool` | [`bRequired`](#brequired)  | Whether the caller is required to provide this parameter. |
| `FText` | [`Tooltip`](#tooltip)  | Tooltip shown in the K2Node and editor. |

---

#### ParameterName { #parametername }

```cpp
FName ParameterName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:79

Unique name of the parameter (used in K2Node pins, DataTable columns, and ParameterBlock keys).

This key is read-only in Details. To change it, right-click the exposed camera input in the graph and choose **Rename Exposed Parameter...**. Review Blueprint connections, DataTable overrides and other callers that reference the old name. For a label change alone, edit `DisplayName`. See [Exposing parameters](../../../user-guide/authoring-camera-types.md#exposing-parameters).

---

#### DisplayName { #displayname }

```cpp
FText DisplayName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:83

Display name shown in the editor and K2Node.

---

#### PinType { #pintype-4 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:87

The data type of this parameter (mirrors the source node pin's type).

---

#### StructType { #structtype-3 }

```cpp
TObjectPtr< UScriptStruct > StructType = nullptr
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:91

For Struct types: the specific USTRUCT.

---

#### EnumType { #enumtype }

```cpp
TObjectPtr< UEnum > EnumType = nullptr
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:95

For Enum types: the specific UEnum. Mirrors the source node pin's EnumType.

---

#### SignatureFunction { #signaturefunction }

```cpp
TObjectPtr< UFunction > SignatureFunction = nullptr
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:101

For Delegate types: the UFunction defining the delegate signature. Mirrors the source node pin's SignatureFunction. Used by the editor to emit a PC_Delegate pin with the correct MemberReference. Ignored for other pin types.

---

#### TargetNodeIndex { #targetnodeindex-1 }

```cpp
int32 TargetNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:105

Which node this parameter feeds into (index in NodeTemplates).

---

#### TargetPinName { #targetpinname-1 }

```cpp
FName TargetPinName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:109

Which input pin on the target node this parameter feeds into.

---

#### bRequired { #brequired }

```cpp
bool bRequired = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:113

Whether the caller is required to provide this parameter.

---

#### Tooltip { #tooltip }

```cpp
FText Tooltip
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:117

Tooltip shown in the K2Node and editor.
