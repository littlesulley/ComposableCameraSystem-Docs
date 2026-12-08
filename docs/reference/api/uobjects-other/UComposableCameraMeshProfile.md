
# UComposableCameraMeshProfile { #ucomposablecamerameshprofile }

```cpp
#include <ComposableCameraMeshProfile.h>
```

```cpp
class UComposableCameraMeshProfile
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:105

> **Inherits:** `UDataAsset`

Camera behavior invoked when a player enters a mesh surface layer.

Exactly one selected effect family executes. Inactive configurations remain serialized so changing Type does not destroy authoring data.

### Friends

| Name | Description |
|------|-------------|
| [`FComposableCameraMeshProfileMigrationTest`](#fcomposablecamerameshprofilemigrationtest)  |  |

---

#### FComposableCameraMeshProfileMigrationTest { #fcomposablecamerameshprofilemigrationtest }

```cpp
friend class FComposableCameraMeshProfileMigrationTest
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:143

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraMeshProfileType`](../enumerations/Enumerations.md#ecomposablecamerameshprofiletype) | [`Type`](#type)  |  |
| [`FComposableCameraParameterTableRow`](../structs/FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow) | [`Camera`](#camera)  | Optional Camera Type activation performed once when this Profile becomes active. |
| TArray< TObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) > > | [`ModifierAssets`](#modifierassets)  | Modifier templates installed for the lifetime of this active Profile. |
| [`FComposableCameraMeshActionConfig`](../structs/FComposableCameraMeshActionConfig.md#fcomposablecamerameshactionconfig) | [`Action`](#action)  |  |
| [`FComposableCameraMeshPatchConfig`](../structs/FComposableCameraMeshPatchConfig.md#fcomposablecamerameshpatchconfig) | [`Patch`](#patch)  |  |

---

#### Type { #type }

```cpp
EComposableCameraMeshProfileType Type = EComposableCameraMeshProfileType::CameraType
```

Type: [`EComposableCameraMeshProfileType`](../enumerations/Enumerations.md#ecomposablecamerameshprofiletype)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:118

---

#### Camera { #camera }

```cpp
FComposableCameraParameterTableRow Camera
```

Type: [`FComposableCameraParameterTableRow`](../structs/FComposableCameraParameterTableRow.md#fcomposablecameraparametertablerow)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:122

Optional Camera Type activation performed once when this Profile becomes active.

---

#### ModifierAssets { #modifierassets }

```cpp
TArray< TObjectPtr< UComposableCameraNodeModifierDataAsset > > ModifierAssets
```

Type: TArray< TObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) > >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:126

Modifier templates installed for the lifetime of this active Profile.

---

#### Action { #action }

```cpp
FComposableCameraMeshActionConfig Action
```

Type: [`FComposableCameraMeshActionConfig`](../structs/FComposableCameraMeshActionConfig.md#fcomposablecamerameshactionconfig)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:129

---

#### Patch { #patch }

```cpp
FComposableCameraMeshPatchConfig Patch
```

Type: [`FComposableCameraMeshPatchConfig`](../structs/FComposableCameraMeshPatchConfig.md#fcomposablecamerameshpatchconfig)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:132

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Serialize`](#serialize-2) `virtual` `override` |  |
| `void` | [`PostLoad`](#postload-1) `virtual` `override` |  |
| `bool` | [`NeedsTypeSelection`](#needstypeselection) `const` `inline` |  |
| `void` | [`ConfirmTypeSelection`](#confirmtypeselection)  | Explicitly acknowledge the selected family when converting a legacy mixed Profile. |

---

#### Serialize { #serialize-2 }

`virtual` `override`

```cpp
virtual void Serialize(FArchive & Ar) override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:114

---

#### PostLoad { #postload-1 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:115

---

#### NeedsTypeSelection { #needstypeselection }

`const` `inline`

```cpp
inline bool NeedsTypeSelection() const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:134

---

#### ConfirmTypeSelection { #confirmtypeselection }

```cpp
void ConfirmTypeSelection()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:136

Explicitly acknowledge the selected family when converting a legacy mixed Profile.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bNeedsTypeSelection`](#bneedstypeselection)  |  |
| `int32` | [`LoadedSchemaVersion`](#loadedschemaversion)  |  |

---

#### bNeedsTypeSelection { #bneedstypeselection }

```cpp
bool bNeedsTypeSelection = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:147

---

#### LoadedSchemaVersion { #loadedschemaversion }

```cpp
int32 LoadedSchemaVersion = 1
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:149

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`MigrateLegacyProfile`](#migratelegacyprofile)  |  |

---

#### MigrateLegacyProfile { #migratelegacyprofile }

```cpp
void MigrateLegacyProfile()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:144
