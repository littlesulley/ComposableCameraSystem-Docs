
# FComposableCameraContextEntry { #fcomposablecameracontextentry }

```cpp
#include <ComposableCameraContextStack.h>
```

```cpp
struct FComposableCameraContextEntry
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:24

A single entry in the camera context stack. Each context owns its own Director (and thus its own EvaluationTree), representing an independent camera "mode" (e.g., gameplay, level sequence, UI).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) > | [`Director`](#director)  | The Director that manages cameras and transitions within this context. |
| `FName` | [`ContextName`](#contextname)  | Configured context name, or a collision-free internal temporary name. |
| `bool` | [`bIsBase`](#bisbase)  | True for the foundational context created first on the stack. Never poppable. |
| TWeakPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) > | [`RetiredRoot`](#retiredroot)  | Non-owning retirement observation; active snapshots own the actual tree. |

---

#### Director { #director }

```cpp
TObjectPtr< UComposableCameraDirector > Director { nullptr }
```

Type: TObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:30

The Director that manages cameras and transitions within this context.

---

#### ContextName { #contextname }

```cpp
FName ContextName
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:33

Configured context name, or a collision-free internal temporary name.

---

#### bIsBase { #bisbase }

```cpp
bool bIsBase { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:36

True for the foundational context created first on the stack. Never poppable.

---

#### RetiredRoot { #retiredroot }

```cpp
TWeakPtr< FComposableCameraEvaluationTreeNode > RetiredRoot
```

Type: TWeakPtr< [`FComposableCameraEvaluationTreeNode`](FComposableCameraEvaluationTreeNode.md#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:39

Non-owning retirement observation; active snapshots own the actual tree.
