
# UComposableCameraInstanceData { #ucomposablecamerainstancedata }

```cpp
#include <ComposableCameraInstanceData.h>
```

```cpp
class UComposableCameraInstanceData
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:51

> **Inherits:** `UObject`

Track-owned configuration. This is an inline object, never a Content Browser asset.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraTypeAssetReference`](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference) | [`Camera`](#camera-1)  |  |
| `bool` | [`bComposition`](#bcomposition)  |  |
| [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) | [`Shot`](#shot-1)  |  |
| TArray< [`FComposableCameraInstanceBinding`](../structs/FComposableCameraInstanceBinding.md#fcomposablecamerainstancebinding) > | [`Subjects`](#subjects)  |  |
| TObjectPtr< [`UComposableCameraShotAsset`](UComposableCameraShotAsset.md#ucomposablecamerashotasset) > | [`SourcePreset`](#sourcepreset)  |  |

---

#### Camera { #camera-1 }

```cpp
FComposableCameraTypeAssetReference Camera
```

Type: [`FComposableCameraTypeAssetReference`](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference)

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:56

---

#### bComposition { #bcomposition }

```cpp
bool bComposition = false
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:59

---

#### Shot { #shot-1 }

```cpp
FComposableCameraShot Shot
```

Type: [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot)

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:62

---

#### Subjects { #subjects }

```cpp
TArray< FComposableCameraInstanceBinding > Subjects
```

Type: TArray< [`FComposableCameraInstanceBinding`](../structs/FComposableCameraInstanceBinding.md#fcomposablecamerainstancebinding) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:65

---

#### SourcePreset { #sourcepreset }

```cpp
TObjectPtr< UComposableCameraShotAsset > SourcePreset
```

Type: TObjectPtr< [`UComposableCameraShotAsset`](UComposableCameraShotAsset.md#ucomposablecamerashotasset) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:68

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`InitializeFromType`](#initializefromtype)  |  |
| `void` | [`InitializeFromShot`](#initializefromshot)  |  |
| `void` | [`CopyConfiguration`](#copyconfiguration)  |  |
| `void` | [`CopyForAuthoring`](#copyforauthoring)  | Authoring copy owns its built-in type; evaluation copies share the immutable type. |
| `void` | [`EnsureSubjectIdentities`](#ensuresubjectidentities)  |  |
| `void` | [`RefreshSubjectSlots`](#refreshsubjectslots)  |  |
| `bool` | [`RefreshTypeInterface`](#refreshtypeinterface)  | Activation/source-change operation. Additive changes seed real defaults; incompatible changes retain both old bags. |
| `bool` | [`IsTypeInterfaceCurrent`](#istypeinterfacecurrent) `const` |  |
| `bool` | [`IsTypeInterfaceValid`](#istypeinterfacevalid) `const` `inline` |  |
| `const FString &` | [`GetTypeInterfaceError`](#gettypeinterfaceerror) `const` `inline` |  |
| `void` | [`GatherFields`](#gatherfields)  | Reflection/path compilation is an authoring/activation operation, never a frame operation. |
| `void` | [`ApplyInputs`](#applyinputs) `const` | Reapply exposed inputs without rebuilding a temporary ParameterBlock each frame. When bApplyPersistentVariables is false, !bResetEveryFrame exposed variables are only written if their bag value changed relative to InOutLastAppliedVariables. |
| `void` | [`PostLoad`](#postload-2) `virtual` `override` |  |

---

#### InitializeFromType { #initializefromtype }

```cpp
void InitializeFromType(UComposableCameraTypeAsset * Type)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:70

---

#### InitializeFromShot { #initializefromshot }

```cpp
void InitializeFromShot(const FComposableCameraShot & InShot, UComposableCameraShotAsset * Preset = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:71

---

#### CopyConfiguration { #copyconfiguration }

```cpp
void CopyConfiguration(const UComposableCameraInstanceData & Source)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:72

---

#### CopyForAuthoring { #copyforauthoring }

```cpp
void CopyForAuthoring(const UComposableCameraInstanceData & Source)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:74

Authoring copy owns its built-in type; evaluation copies share the immutable type.

---

#### EnsureSubjectIdentities { #ensuresubjectidentities }

```cpp
void EnsureSubjectIdentities()
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:75

---

#### RefreshSubjectSlots { #refreshsubjectslots }

```cpp
void RefreshSubjectSlots()
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:76

---

#### RefreshTypeInterface { #refreshtypeinterface }

```cpp
bool RefreshTypeInterface()
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:78

Activation/source-change operation. Additive changes seed real defaults; incompatible changes retain both old bags.

---

#### IsTypeInterfaceCurrent { #istypeinterfacecurrent }

`const`

```cpp
bool IsTypeInterfaceCurrent() const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:79

---

#### IsTypeInterfaceValid { #istypeinterfacevalid }

`const` `inline`

```cpp
inline bool IsTypeInterfaceValid() const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:80

---

#### GetTypeInterfaceError { #gettypeinterfaceerror }

`const` `inline`

```cpp
inline const FString & GetTypeInterfaceError() const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:81

---

#### GatherFields { #gatherfields }

```cpp
void GatherFields(TArray< FComposableCameraInstanceField > & OutFields)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:83

Reflection/path compilation is an authoring/activation operation, never a frame operation.

---

#### ApplyInputs { #applyinputs }

`const`

```cpp
void ApplyInputs(FComposableCameraRuntimeDataBlock & Block, bool bApplyPersistentVariables = true, FInstancedPropertyBag * InOutLastAppliedVariables = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:87

Reapply exposed inputs without rebuilding a temporary ParameterBlock each frame. When bApplyPersistentVariables is false, !bResetEveryFrame exposed variables are only written if their bag value changed relative to InOutLastAppliedVariables.

---

#### PostLoad { #postload-2 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:91

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`BuiltInType`](#builtintype)  | Inline built-in type belongs to this instance; ordinary types remain external references. |
| TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) > | [`ValidatedType`](#validatedtype)  |  |
| `uint32` | [`ValidatedRevision`](#validatedrevision)  |  |
| `FString` | [`TypeInterfaceError`](#typeinterfaceerror)  |  |

---

#### BuiltInType { #builtintype }

```cpp
TObjectPtr< UComposableCameraTypeAsset > BuiltInType
```

Type: TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:99

Inline built-in type belongs to this instance; ordinary types remain external references.

---

#### ValidatedType { #validatedtype }

```cpp
TObjectPtr< UComposableCameraTypeAsset > ValidatedType
```

Type: TObjectPtr< [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:101

---

#### ValidatedRevision { #validatedrevision }

```cpp
uint32 ValidatedRevision = 0
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:102

---

#### TypeInterfaceError { #typeinterfaceerror }

```cpp
FString TypeInterfaceError
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:103
