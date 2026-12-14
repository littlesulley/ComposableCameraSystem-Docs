
# FComposableCameraEvaluationTransitionLifetime { #fcomposablecameraevaluationtransitionlifetime }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTransitionLifetime
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:35

Shared retirement token for an active transition across DAG snapshots.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraEvaluationTransitionLifetime`](#fcomposablecameraevaluationtransitionlifetime-1) `explicit` |  |
|  | [`~FComposableCameraEvaluationTransitionLifetime`](#fcomposablecameraevaluationtransitionlifetime-2)  |  |

---

#### FComposableCameraEvaluationTransitionLifetime { #fcomposablecameraevaluationtransitionlifetime-1 }

`explicit`

```cpp
explicit FComposableCameraEvaluationTransitionLifetime(UComposableCameraTransitionBase * InTransition)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:37

---

#### ~FComposableCameraEvaluationTransitionLifetime { #fcomposablecameraevaluationtransitionlifetime-2 }

```cpp
~FComposableCameraEvaluationTransitionLifetime()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:38

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`Transition`](#transition-4)  |  |

---

#### Transition { #transition-4 }

```cpp
TWeakObjectPtr< UComposableCameraTransitionBase > Transition
```

Type: TWeakObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:41
