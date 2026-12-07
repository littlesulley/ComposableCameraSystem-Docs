
# UComposableCameraActionTypeAsset { #ucomposablecameraactiontypeasset }

```cpp
#include <ComposableCameraActionTypeAsset.h>
```

```cpp
class UComposableCameraActionTypeAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraActionTypeAsset.h:16

> **Inherits:** `UPrimaryDataAsset`

An authored Action template. Each activation duplicates the template so Blueprint execution state and caller-supplied values remain per Action.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) > | [`ActionTemplate`](#actiontemplate)  |  |

---

#### ActionTemplate { #actiontemplate }

```cpp
TObjectPtr< UComposableCameraActionBase > ActionTemplate
```

Type: TObjectPtr< [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraActionTypeAsset.h:26

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`UComposableCameraActionBase`](../actions/UComposableCameraActionBase.md#ucomposablecameraactionbase) * | [`CreateAction`](#createaction) `const` | Duplicate the template and apply caller values before PCM registration. |

---

#### CreateAction { #createaction }

`const`

```cpp
UComposableCameraActionBase * CreateAction(UObject * Outer, const FComposableCameraParameterBlock & Parameters) const
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraActionTypeAsset.h:29

Duplicate the template and apply caller values before PCM registration.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsExposableProperty`](#isexposableproperty) `static` | Compatible editable Blueprint-visible fields declared below ActionBase become dynamic K2 inputs. Base lifecycle fields stay asset-owned. |

---

#### IsExposableProperty { #isexposableproperty }

`static`

```cpp
static bool IsExposableProperty(const FProperty * Property)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraActionTypeAsset.h:34

Compatible editable Blueprint-visible fields declared below ActionBase become dynamic K2 inputs. Base lifecycle fields stay asset-owned.
