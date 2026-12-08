
# FComposableCameraExposedParameterValues { #fcomposablecameraexposedparametervalues }

```cpp
#include <ComposableCameraParameterTableRow.h>
```

```cpp
struct FComposableCameraExposedParameterValues
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:34

Bag of serialized per-parameter values, keyed by the exposed parameter's FName. Exists as a dedicated USTRUCT (rather than a naked TMap field on the row) so the editor module can register an IPropertyTypeCustomization for it.

WHY THIS WRAPPER EXISTS: UE's FStructureDetailsView. The panel used by the DataTable editor to edit a row. Does NOT invoke IPropertyTypeCustomization at the ROOT struct level. It only applies customizations to child struct properties. If we customized [FComposableCameraParameterTableRow](FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow) directly, the customization would never fire for DataTable row editing. Wrapping the parameter map in this sub-struct gives us a child property that the details view will route through our customization, and from there we walk up to the parent row to find the sibling CameraType.

At runtime, code reads Row.Parameters.Values directly. This struct exists purely to give the editor a customization hook.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FInstancedPropertyBag` | [`PropertyBag`](#propertybag)  | Sparse typed override storage backed by UE's FInstancedPropertyBag. Only overridden parameters exist as properties in this bag; absent entries fall back to the selected CameraType / ActionTemplate defaults. |
| `TMap< FName, FString >` | [`Values`](#values-1)  | Legacy string-serialized parameter overrides retained for backward compatibility with existing DataTable / MeshProfile assets. New editor writes populate PropertyBag and clear the corresponding key here. |

---

#### PropertyBag { #propertybag }

```cpp
FInstancedPropertyBag PropertyBag
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:44

Sparse typed override storage backed by UE's FInstancedPropertyBag. Only overridden parameters exist as properties in this bag; absent entries fall back to the selected CameraType / ActionTemplate defaults.

---

#### Values { #values-1 }

```cpp
TMap< FName, FString > Values
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:52

Legacy string-serialized parameter overrides retained for backward compatibility with existing DataTable / MeshProfile assets. New editor writes populate PropertyBag and clear the corresponding key here.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`HasTypedValue`](#hastypedvalue) `const` | True when PropertyBag holds an override for Name matching the requested pin type. |
| `bool` | [`HasAnyOverride`](#hasanyoverride) `const` | True when either PropertyBag or legacy Values contains an override for Name. |
| `bool` | [`IsEmpty`](#isempty-2) `const` | True when neither PropertyBag nor legacy Values contains any entries. |
| `void` | [`ApplyOverridesToTypeParameterBlock`](#applyoverridestotypeparameterblock) `const` | Overlay any overridden entries onto an existing parameter block built for TypeAsset. |
| `void` | [`ApplyOverridesToActionParameterBlock`](#applyoverridestoactionparameterblock) `const` | Overlay any overridden entries onto an existing parameter block built for ActionAsset. |

---

#### HasTypedValue { #hastypedvalue }

`const`

```cpp
bool HasTypedValue(FName Name, EComposableCameraPinType PinType, const UScriptStruct * StructType = nullptr, const UEnum * EnumType = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:55

True when PropertyBag holds an override for Name matching the requested pin type.

---

#### HasAnyOverride { #hasanyoverride }

`const`

```cpp
bool HasAnyOverride(FName Name) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:62

True when either PropertyBag or legacy Values contains an override for Name.

---

#### IsEmpty { #isempty-2 }

`const`

```cpp
bool IsEmpty() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:65

True when neither PropertyBag nor legacy Values contains any entries.

---

#### ApplyOverridesToTypeParameterBlock { #applyoverridestotypeparameterblock }

`const`

```cpp
void ApplyOverridesToTypeParameterBlock(const UComposableCameraTypeAsset & TypeAsset, FComposableCameraParameterBlock & InOutParameters, const FString & SourceDescription) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:68

Overlay any overridden entries onto an existing parameter block built for TypeAsset.

---

#### ApplyOverridesToActionParameterBlock { #applyoverridestoactionparameterblock }

`const`

```cpp
void ApplyOverridesToActionParameterBlock(const class UComposableCameraActionTypeAsset & ActionAsset, FComposableCameraParameterBlock & InOutParameters) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraParameterTableRow.h:74

Overlay any overridden entries onto an existing parameter block built for ActionAsset.
