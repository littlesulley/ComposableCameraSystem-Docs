
# FComposableCameraModifierNodeState { #fcomposablecameramodifiernodestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
struct FComposableCameraModifierNodeState
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:143

Per-runtime-node state. Multiple nodes of the same exact class remain independent.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`Node`](#node)  |  |
| TArray< [`FComposableCameraModifierPropertyState`](FComposableCameraModifierPropertyState.md#fcomposablecameramodifierpropertystate) > | [`Properties`](#properties)  |  |

---

#### Node { #node }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > Node
```

Type: TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:148

---

#### Properties { #properties }

```cpp
TArray< FComposableCameraModifierPropertyState > Properties
```

Type: TArray< [`FComposableCameraModifierPropertyState`](FComposableCameraModifierPropertyState.md#fcomposablecameramodifierpropertystate) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:151
