
# FComposableCameraParameterTableRow { #fcomposablecameraparametertablerow }

```cpp
#include <ComposableCameraParameterTableRow.h>
```

```cpp
struct FComposableCameraParameterTableRow
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:94

> **Inherits:** `FTableRowBase`

DataTable row describing a camera-type activation. One row = one callable "camera preset": the camera type to activate, the context to activate into, an optional transition override, pose preservation, and the serialized values for each exposed parameter on that type.

Parameter values are stored as strings inside [FComposableCameraExposedParameterValues](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) (see the rationale above that struct for why there's a wrapper). At activation time, each entry is parsed by [FComposableCameraParameterBlock::ApplyStringValue](FComposableCameraParameterBlock.md#applystringvalue) using the type info from the selected CameraType's GetExposedParameters(). This keeps the row schema fixed (one USTRUCT for the whole DataTable) while still allowing each row to carry whatever parameter set its selected camera type happens to declare.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`CameraType`](#cameratype-1)  | The camera type this row activates. Soft-referenced so DataTable assets don't force-load every camera type in the project at boot. |
| `FName` | [`ContextName`](#contextname-3)  | Context to activate into. If NAME_None, the active context is used. |
| TSoftObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`TransitionOverride`](#transitionoverride-1)  | Optional transition override. If null, the type asset's default transition is used. |
| TSoftObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`ExitTransitionOverride`](#exittransitionoverride)  | Optional exit transition override used when popping a temporary context (e.g. exiting a Mesh Camera Layer). |
| [`FComposableCameraActivateParams`](FComposableCameraActivateParams.md#fcomposablecameraactivateparams) | [`ActivationParams`](#activationparams-2)  | Activation parameters forwarded to the context stack when this row is used. Contains pose preservation, initial transform, transient settings, etc.. Identical to the struct exposed on the K2 node. |
| [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues) | [`Parameters`](#parameters-2)  | Per-parameter values for this row's CameraType. The wrapper struct exists so the editor can hang an IPropertyTypeCustomization off it - customizations do not fire at the root of FStructureDetailsView, only on child struct properties. |

---

#### CameraType { #cameratype-1 }

```cpp
TSoftObjectPtr< UComposableCameraTypeAsset > CameraType
```

Type: TSoftObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:101

The camera type this row activates. Soft-referenced so DataTable assets don't force-load every camera type in the project at boot.

---

#### ContextName { #contextname-3 }

```cpp
FName ContextName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:106

Context to activate into. If NAME_None, the active context is used.

---

#### TransitionOverride { #transitionoverride-1 }

```cpp
TSoftObjectPtr< UComposableCameraTransitionDataAsset > TransitionOverride
```

Type: TSoftObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:111

Optional transition override. If null, the type asset's default transition is used.

---

#### ExitTransitionOverride { #exittransitionoverride }

```cpp
TSoftObjectPtr< UComposableCameraTransitionDataAsset > ExitTransitionOverride
```

Type: TSoftObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:115

Optional exit transition override used when popping a temporary context (e.g. exiting a Mesh Camera Layer).

---

#### ActivationParams { #activationparams-2 }

```cpp
FComposableCameraActivateParams ActivationParams
```

Type: [`FComposableCameraActivateParams`](FComposableCameraActivateParams.md#fcomposablecameraactivateparams)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:121

Activation parameters forwarded to the context stack when this row is used. Contains pose preservation, initial transform, transient settings, etc.. Identical to the struct exposed on the K2 node.

---

#### Parameters { #parameters-2 }

```cpp
FComposableCameraExposedParameterValues Parameters
```

Type: [`FComposableCameraExposedParameterValues`](FComposableCameraExposedParameterValues.md#fcomposablecameraexposedparametervalues)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:129

Per-parameter values for this row's CameraType. The wrapper struct exists so the editor can hang an IPropertyTypeCustomization off it - customizations do not fire at the root of FStructureDetailsView, only on child struct properties.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`BuildParameterBlock`](#buildparameterblock-3) `const` | Build the typed runtime parameter block represented by this row. |

---

#### BuildParameterBlock { #buildparameterblock-3 }

`const`

```cpp
void BuildParameterBlock(const UComposableCameraTypeAsset & TypeAsset, FComposableCameraParameterBlock & OutParameters, const FString & SourceDescription) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:143

Build the typed runtime parameter block represented by this row.

Shared by DataTable activation and any asset that embeds this row schema (for example an Mesh Profile). Row overrides are parsed first; missing values fall back to CameraType defaults. Parse failures also attempt the corresponding type-asset default before leaving the slot unset.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `TypeAsset` | const [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) & | Resolved CameraType used for parameter type information. |
| `OutParameters` | [`FComposableCameraParameterBlock`](FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) & | Fresh output block. Existing contents are cleared. |
| `SourceDescription` | `const FString &` | Human-readable source used by diagnostic logs. |
