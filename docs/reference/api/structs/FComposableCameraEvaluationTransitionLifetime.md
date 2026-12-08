
# FComposableCameraEvaluationTransitionLifetime { #fcomposablecameraevaluationtransitionlifetime }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTransitionLifetime
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:32

Shared retirement token for an active transition across DAG snapshots.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraEvaluationTransitionLifetime`](#fcomposablecameraevaluationtransitionlifetime-1) `inline` `explicit` |  |
|  | [`~FComposableCameraEvaluationTransitionLifetime`](#fcomposablecameraevaluationtransitionlifetime-2)  |  |

---

#### FComposableCameraEvaluationTransitionLifetime { #fcomposablecameraevaluationtransitionlifetime-1 }

`inline` `explicit`

```cpp
inline explicit FComposableCameraEvaluationTransitionLifetime(UComposableCameraTransitionBase * InTransition)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:34

---

#### ~FComposableCameraEvaluationTransitionLifetime { #fcomposablecameraevaluationtransitionlifetime-2 }

```cpp
~FComposableCameraEvaluationTransitionLifetime()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:36

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`Transition`](#transition-3)  |  |

---

#### Transition { #transition-3 }

```cpp
TWeakObjectPtr< UComposableCameraTransitionBase > Transition
```

Type: TWeakObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:39
