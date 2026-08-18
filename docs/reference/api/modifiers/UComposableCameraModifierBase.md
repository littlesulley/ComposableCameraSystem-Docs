# UComposableCameraModifierBase { #ucomposablecameramodifierbase }

```cpp
#include <ComposableCameraModifierBase.h>
```

> **Inherits:** `UObject`

A node-property modifier wrapper. Generic wrappers copy selected properties from a node template; custom wrappers delegate to a user-authored modifier subclass.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bUseCustomModifierClass`](#busecustommodifierclass) | False selects generic Node Type override mode. True selects Custom Modifier Class mode. |
| `TObjectPtr< UComposableCameraModifierBase >` | [`CustomModifier`](#custommodifier) | Instanced user-authored modifier used only in Custom Modifier Class mode. |
| `TSubclassOf< UComposableCameraCameraNodeBase >` | [`NodeClass`](#nodeclass) | Legacy/custom target class. Generic wrappers derive the target class from `NodeTemplate`. |
| `TObjectPtr< UComposableCameraCameraNodeBase >` | [`NodeTemplate`](#nodetemplate) | Built-in or Blueprint node template containing authored override values. |
| `TSet< FName >` | [`OverrideProperties`](#overrideproperties) | Serialized property names explicitly enabled for generic override mode. |

---

#### bUseCustomModifierClass { #busecustommodifierclass }

```cpp
bool bUseCustomModifierClass { false }
```

---

#### CustomModifier { #custommodifier }

```cpp
TObjectPtr< UComposableCameraModifierBase > CustomModifier
```

---

#### NodeClass { #nodeclass }

```cpp
TSubclassOf< UComposableCameraCameraNodeBase > NodeClass
```

---

#### NodeTemplate { #nodetemplate }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > NodeTemplate
```

---

#### OverrideProperties { #overrideproperties }

```cpp
TSet< FName > OverrideProperties
```

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `TSubclassOf< UComposableCameraCameraNodeBase >` | [`GetTargetNodeClass`](#gettargetnodeclass) `const` | Returns the exact node class targeted by the active branch. |
| `bool` | [`UsesNodeTemplateOverride`](#usesnodetemplateoverride) `const` | True when generic Node Type mode is active. |
| `void` | [`ApplyModifierToNode`](#applymodifiertonode) | Applies checked template properties, or invokes the legacy Blueprint callback. |
| `bool` | [`ApplyModifierPropertyToNode`](#applymodifierpropertytonode) | Applies one checked NodeTemplate property to a runtime node. |
| `bool` | [`IsNodePropertyOverridable`](#isnodepropertyoverridable) `static` | Shared runtime/editor eligibility rule for node properties. |
| `bool` | [`IsNodePropertyContinuouslyBlendable`](#isnodepropertycontinuouslyblendable) `static` | True when the property has a built-in continuous value blender. |
| `void` | [`ApplyModifier`](#applymodifier) | Legacy Blueprint event for custom modifier subclasses. |

---

#### GetTargetNodeClass { #gettargetnodeclass }

`const`

```cpp
TSubclassOf< UComposableCameraCameraNodeBase > GetTargetNodeClass() const
```

---

#### UsesNodeTemplateOverride { #usesnodetemplateoverride }

`const`

```cpp
bool UsesNodeTemplateOverride() const
```

---

#### ApplyModifierToNode { #applymodifiertonode }

```cpp
void ApplyModifierToNode(UComposableCameraCameraNodeBase * Node)
```

Applies all checked Node Type properties to the node, or invokes the legacy
Custom Modifier Class Blueprint callback.

---

#### ApplyModifierPropertyToNode { #applymodifierpropertytonode }

```cpp
bool ApplyModifierPropertyToNode(
    UComposableCameraCameraNodeBase * Node,
    FName PropertyName)
```

Applies one checked NodeTemplate property. The per-property effective selection
path uses this during camera construction and reactivation after resolving
which asset owns each exact `(node class, property)` entry.

---

#### IsNodePropertyOverridable { #isnodepropertyoverridable }

`static`

```cpp
static bool IsNodePropertyOverridable(const FProperty * Property)
```

---

#### IsNodePropertyContinuouslyBlendable { #isnodepropertycontinuouslyblendable }

`static`

```cpp
static bool IsNodePropertyContinuouslyBlendable(const FProperty * Property)
```

Used by `ModifyExistingInstance` value transitions to distinguish properties
that can interpolate continuously from properties that must switch discretely at
`DiscreteSwitchWeight`.

---

#### ApplyModifier { #applymodifier }

```cpp
void ApplyModifier(UComposableCameraCameraNodeBase * Node)
```

Legacy extension point. New modifier assets usually use Node Type override mode instead of implementing this event.
