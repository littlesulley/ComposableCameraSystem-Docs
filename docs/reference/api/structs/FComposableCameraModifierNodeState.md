# FComposableCameraModifierNodeState { #fcomposablecameramodifiernodestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

Per-runtime-node state owned by `UComposableCameraModifierRuntimeState`.

Multiple runtime nodes of the same exact class remain independent. Each node
state keeps the live node, its baseline snapshot, and the active property
bindings that `ModifyExistingInstance` value transitions apply before the node
ticks.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< UComposableCameraCameraNodeBase >` | [`Node`](#node) | Runtime node whose properties are currently owned by in-place Modifiers. |
| `TObjectPtr< UComposableCameraCameraNodeBase >` | [`BaselineSnapshot`](#baselinesnapshot) | Snapshot used as the fallback/baseline for property restoration. |
| `TArray< FComposableCameraModifierPropertyState >` | [`Properties`](#properties) | Cached per-property operations for this runtime node. |

---

#### Node { #node }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > Node
```

Runtime node whose properties are currently owned by in-place Modifiers.

---

#### BaselineSnapshot { #baselinesnapshot }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > BaselineSnapshot
```

Snapshot used as the fallback/baseline for property restoration.

---

#### Properties { #properties }

```cpp
TArray< FComposableCameraModifierPropertyState > Properties
```

Cached per-property operations for this runtime node.
