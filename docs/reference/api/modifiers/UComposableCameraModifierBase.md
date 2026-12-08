
# UComposableCameraModifierBase { #ucomposablecameramodifierbase }

```cpp
#include <ComposableCameraModifierBase.h>
```

```cpp
class UComposableCameraModifierBase
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:21

> **Inherits:** `UObject`

A node property override applied when a non-transient camera is constructed.

Modifier-data-asset entries always use this class as a wrapper. Generic mode selects a NodeTemplate and opts into individual editable properties. Custom mode owns a user-authored subclass and delegates to its ApplyModifier event.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bUseCustomModifierClass`](#busecustommodifierclass)  | False = generic Node Type override. True = user-authored Modifier subclass. |
| TObjectPtr< [`UComposableCameraModifierBase`](#ucomposablecameramodifierbase) > | [`CustomModifier`](#custommodifier)  | User-authored modifier instance used only when bUseCustomModifierClass is true. |
| TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`NodeClass`](#nodeclass)  | Legacy target class for Blueprint modifiers that implement ApplyModifier. CustomModifier subclasses author this field; generic wrappers derive their target class from NodeTemplate instead. |
| TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`NodeTemplate`](#nodetemplate)  | A built-in or Blueprint camera-node instance holding authored override values. |
| `TSet< FName >` | [`OverrideProperties`](#overrideproperties)  | Serialized names of NodeTemplate properties explicitly enabled by the author. |

---

#### bUseCustomModifierClass { #busecustommodifierclass }

```cpp
bool bUseCustomModifierClass { false }
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:28

False = generic Node Type override. True = user-authored Modifier subclass.

---

#### CustomModifier { #custommodifier }

```cpp
TObjectPtr< UComposableCameraModifierBase > CustomModifier
```

Type: TObjectPtr< [`UComposableCameraModifierBase`](#ucomposablecameramodifierbase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:32

User-authored modifier instance used only when bUseCustomModifierClass is true.

---

#### NodeClass { #nodeclass }

```cpp
TSubclassOf< UComposableCameraCameraNodeBase > NodeClass
```

Type: TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:40

Legacy target class for Blueprint modifiers that implement ApplyModifier. CustomModifier subclasses author this field; generic wrappers derive their target class from NodeTemplate instead.

---

#### NodeTemplate { #nodetemplate }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > NodeTemplate
```

Type: TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:44

A built-in or Blueprint camera-node instance holding authored override values.

---

#### OverrideProperties { #overrideproperties }

```cpp
TSet< FName > OverrideProperties
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:48

Serialized names of NodeTemplate properties explicitly enabled by the author.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PostLoad`](#postload-3) `virtual` `override` |  |
| TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`GetTargetNodeClass`](#gettargetnodeclass) `const` | Returns the exact node class targeted by this modifier. |
| `bool` | [`UsesNodeTemplateOverride`](#usesnodetemplateoverride) `const` | True when the active branch copies a node template before initialization. |
| `void` | [`ApplyModifierToNode`](#applymodifiertonode)  | Applies checked NodeTemplate properties, or the legacy Blueprint callback. |
| `bool` | [`ApplyModifierPropertyToNode`](#applymodifierpropertytonode)  | Applies one checked NodeTemplate property. Used by per-property selection. |
| `void` | [`ApplyModifier`](#applymodifier)  | Legacy extension point. New modifier assets do not need a Blueprint class or this function: select a node type and check the properties to override. |

---

#### PostLoad { #postload-3 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:51

---

#### GetTargetNodeClass { #gettargetnodeclass }

`const`

```cpp
TSubclassOf< UComposableCameraCameraNodeBase > GetTargetNodeClass() const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:57

Returns the exact node class targeted by this modifier.

---

#### UsesNodeTemplateOverride { #usesnodetemplateoverride }

`const`

```cpp
bool UsesNodeTemplateOverride() const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:60

True when the active branch copies a node template before initialization.

---

#### ApplyModifierToNode { #applymodifiertonode }

```cpp
void ApplyModifierToNode(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:63

Applies checked NodeTemplate properties, or the legacy Blueprint callback.

---

#### ApplyModifierPropertyToNode { #applymodifierpropertytonode }

```cpp
bool ApplyModifierPropertyToNode(UComposableCameraCameraNodeBase * Node, FName PropertyName)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:66

Applies one checked NodeTemplate property. Used by per-property selection.

---

#### ApplyModifier { #applymodifier }

```cpp
void ApplyModifier(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:81

Legacy extension point. New modifier assets do not need a Blueprint class or this function: select a node type and check the properties to override.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsNodePropertyOverridable`](#isnodepropertyoverridable) `static` | Shared runtime/editor eligibility rule for a node property. |
| `bool` | [`IsNodePropertyContinuouslyBlendable`](#isnodepropertycontinuouslyblendable) `static` | True when the property has a built-in continuous value blender. |

---

#### IsNodePropertyOverridable { #isnodepropertyoverridable }

`static`

```cpp
static bool IsNodePropertyOverridable(const FProperty * Property)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:71

Shared runtime/editor eligibility rule for a node property.

---

#### IsNodePropertyContinuouslyBlendable { #isnodepropertycontinuouslyblendable }

`static`

```cpp
static bool IsNodePropertyContinuouslyBlendable(const FProperty * Property)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierBase.h:74

True when the property has a built-in continuous value blender.
