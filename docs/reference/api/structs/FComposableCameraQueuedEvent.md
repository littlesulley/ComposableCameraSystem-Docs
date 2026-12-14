
# FComposableCameraQueuedEvent { #fcomposablecameraqueuedevent }

```cpp
#include "Events/ComposableCameraEvents.h"
```

```cpp
struct FComposableCameraQueuedEvent
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:76

No strong UObject references. The queue must not delay camera retirement.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraQueuedEventKind`](../enumerations/Enumerations.md#ecomposablecameraqueuedeventkind) | [`Kind`](#kind)  |  |
| [`FComposableCameraTransitionEvent`](FComposableCameraTransitionEvent.md#fcomposablecameratransitionevent) | [`Transition`](#transition)  |  |
| TSharedPtr< [`FComposableCameraRetiredTransitionListeners`](FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) > | [`SourceListeners`](#sourcelisteners)  |  |
| TSharedPtr< [`FComposableCameraRetiredTransitionListeners`](FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) > | [`TargetListeners`](#targetlisteners)  |  |

---

#### Kind { #kind }

```cpp
EComposableCameraQueuedEventKind Kind = EComposableCameraQueuedEventKind::Started
```

Type: [`EComposableCameraQueuedEventKind`](../enumerations/Enumerations.md#ecomposablecameraqueuedeventkind)

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:78

---

#### Transition { #transition }

```cpp
FComposableCameraTransitionEvent Transition
```

Type: [`FComposableCameraTransitionEvent`](FComposableCameraTransitionEvent.md#fcomposablecameratransitionevent)

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:79

---

#### SourceListeners { #sourcelisteners }

```cpp
TSharedPtr< FComposableCameraRetiredTransitionListeners > SourceListeners
```

Type: TSharedPtr< [`FComposableCameraRetiredTransitionListeners`](FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) >

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:80

---

#### TargetListeners { #targetlisteners }

```cpp
TSharedPtr< FComposableCameraRetiredTransitionListeners > TargetListeners
```

Type: TSharedPtr< [`FComposableCameraRetiredTransitionListeners`](FComposableCameraRetiredTransitionListeners.md#fcomposablecameraretiredtransitionlisteners) >

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:81
