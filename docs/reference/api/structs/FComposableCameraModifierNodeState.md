
# FComposableCameraModifierNodeState { #fcomposablecameramodifiernodestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
struct FComposableCameraModifierNodeState
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:148

Per-runtime-node state. Multiple nodes of the same exact class remain independent.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex-3)  |  |
| TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`Node`](#node)  | Non-null ONLY when the target node runs via [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1). |
| TObjectPtr< const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`TemplateNode`](#templatenode-1)  | Read-only authored node template (always valid for both native Node Evaluators and legacy UObject nodes). |
| [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`OwningEvaluator`](#owningevaluator-2)  |  |
| `uint64` | [`CachedClassLayoutHash`](#cachedclasslayouthash)  | Cached class-chain layout hash for detecting BP/UDS recompiles before dereferencing cached FProperty* or FieldOffset. |
| TArray< [`FComposableCameraModifierPropertyState`](FComposableCameraModifierPropertyState.md#fcomposablecameramodifierpropertystate) > | [`Properties`](#properties)  |  |

---

#### RuntimeNodeIndex { #runtimenodeindex-3 }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:152

---

#### Node { #node }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > Node
```

Type: TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:156

Non-null ONLY when the target node runs via [FLegacyUObjectCameraNodeEvaluator](FLegacyUObjectCameraNodeEvaluator.md#flegacyuobjectcameranodeevaluator-1).

---

#### TemplateNode { #templatenode-1 }

```cpp
TObjectPtr< const UComposableCameraCameraNodeBase > TemplateNode
```

Type: TObjectPtr< const [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:160

Read-only authored node template (always valid for both native Node Evaluators and legacy UObject nodes).

---

#### OwningEvaluator { #owningevaluator-2 }

```cpp
FComposableCameraEvaluator * OwningEvaluator = nullptr
```

Type: [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) *

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:162

---

#### CachedClassLayoutHash { #cachedclasslayouthash }

```cpp
uint64 CachedClassLayoutHash = 0
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:165

Cached class-chain layout hash for detecting BP/UDS recompiles before dereferencing cached FProperty* or FieldOffset.

---

#### Properties { #properties }

```cpp
TArray< FComposableCameraModifierPropertyState > Properties
```

Type: TArray< [`FComposableCameraModifierPropertyState`](FComposableCameraModifierPropertyState.md#fcomposablecameramodifierpropertystate) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:168
