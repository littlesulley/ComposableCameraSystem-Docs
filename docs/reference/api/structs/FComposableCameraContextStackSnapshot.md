
# FComposableCameraContextStackSnapshot { #fcomposablecameracontextstacksnapshot }

```cpp
#include <ComposableCameraDebugPanelData.h>
```

```cpp
struct FComposableCameraContextStackSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:224

Top-level context stack + tree snapshot consumed by the debug panel. Produced by [UComposableCameraContextStack::BuildDebugSnapshot](../core/UComposableCameraContextStack.md#builddebugsnapshot-1).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraContextSnapshot`](FComposableCameraContextSnapshot.md#fcomposablecameracontextsnapshot) > | [`Contexts`](#contexts)  | All contexts. Live entries first (LIFO, index 0 = base), then pending-destroy entries. The UI walks this as a single flat list. |
| `int32` | [`LiveStackDepth`](#livestackdepth)  | Total number of live (non-pending-destroy) entries. |
| `int32` | [`PendingDestroyCount`](#pendingdestroycount)  | Number of pending-destroy entries. |
| `FString` | [`AutoDirectorSummary`](#autodirectorsummary)  | Compact single-line summary when a [UComposableCameraAutoDirectorComponent](../uobjects-other/UComposableCameraAutoDirectorComponent.md#ucomposablecameraautodirectorcomponent) is active on the local player/pawn (empty otherwise). |

---

#### Contexts { #contexts }

```cpp
TArray< FComposableCameraContextSnapshot > Contexts
```

Type: TArray< [`FComposableCameraContextSnapshot`](FComposableCameraContextSnapshot.md#fcomposablecameracontextsnapshot) >

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:228

All contexts. Live entries first (LIFO, index 0 = base), then pending-destroy entries. The UI walks this as a single flat list.

---

#### LiveStackDepth { #livestackdepth }

```cpp
int32 LiveStackDepth = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:231

Total number of live (non-pending-destroy) entries.

---

#### PendingDestroyCount { #pendingdestroycount }

```cpp
int32 PendingDestroyCount = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:234

Number of pending-destroy entries.

---

#### AutoDirectorSummary { #autodirectorsummary }

```cpp
FString AutoDirectorSummary
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:237

Compact single-line summary when a [UComposableCameraAutoDirectorComponent](../uobjects-other/UComposableCameraAutoDirectorComponent.md#ucomposablecameraautodirectorcomponent) is active on the local player/pawn (empty otherwise).
