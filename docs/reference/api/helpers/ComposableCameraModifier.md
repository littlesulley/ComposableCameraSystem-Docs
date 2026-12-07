
# ComposableCameraModifier { #composablecameramodifier }

### Classes

| Name | Description |
|------|-------------|
| [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) |  |

### Typedefs

| Return | Name | Description |
|--------|------|-------------|
| TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`T_NodeClass`](#t_nodeclass)  |  |
| TMap< [`T_NodeClass`](#t_nodeclass), [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) > | [`T_NodeModifier`](#t_nodemodifier)  |  |
| TMap< [`T_NodeClass`](#t_nodeclass), TArray< [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) > > | [`T_NodeModifierArray`](#t_nodemodifierarray)  |  |
| TMap< FName, [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) > | [`T_PropertyModifier`](#t_propertymodifier)  | Effective generic modifiers are resolved per property. NAME_None is reserved for the legacy whole-node Custom Modifier winner. |
| TMap< [`T_NodeClass`](#t_nodeclass), [`T_PropertyModifier`](#t_propertymodifier) > | [`T_EffectiveModifier`](#t_effectivemodifier)  |  |

---

#### T_NodeClass { #t_nodeclass }

```cpp
using T_NodeClass = TSubclassOf< UComposableCameraCameraNodeBase >
```

Type: TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:17

---

#### T_NodeModifier { #t_nodemodifier }

```cpp
using T_NodeModifier = TMap< T_NodeClass, FModifierEntry >
```

Type: TMap< [`T_NodeClass`](#t_nodeclass), [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:39

---

#### T_NodeModifierArray { #t_nodemodifierarray }

```cpp
using T_NodeModifierArray = TMap< T_NodeClass, TArray< FModifierEntry > >
```

Type: TMap< [`T_NodeClass`](#t_nodeclass), TArray< [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) > >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:40

---

#### T_PropertyModifier { #t_propertymodifier }

```cpp
using T_PropertyModifier = TMap< FName, FModifierEntry >
```

Type: TMap< FName, [`FModifierEntry`](../structs/FModifierEntry.md#fmodifierentry) >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:46

Effective generic modifiers are resolved per property. NAME_None is reserved for the legacy whole-node Custom Modifier winner.

---

#### T_EffectiveModifier { #t_effectivemodifier }

```cpp
using T_EffectiveModifier = TMap< T_NodeClass, T_PropertyModifier >
```

Type: TMap< [`T_NodeClass`](#t_nodeclass), [`T_PropertyModifier`](#t_propertymodifier) >

Defined in Source/ComposableCameraSystem/Public/ComposableCameraNamespaces.h:47
