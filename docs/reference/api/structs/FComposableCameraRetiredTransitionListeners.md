
# FComposableCameraRetiredTransitionListeners { #fcomposablecameraretiredtransitionlisteners }

```cpp
#include "Events/ComposableCameraEvents.h"
```

```cpp
struct FComposableCameraRetiredTransitionListeners
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:68

A retired instance moves its weak delegate bindings here until pending transitions drain.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionStarted`](#ontransitionstarted-2)  |  |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionCompleted`](#ontransitioncompleted-2)  |  |
| `FComposableCameraTransitionEventDelegate` | [`OnTransitionInterrupted`](#ontransitioninterrupted-2)  |  |

---

#### OnTransitionStarted { #ontransitionstarted-2 }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionStarted
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:70

---

#### OnTransitionCompleted { #ontransitioncompleted-2 }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionCompleted
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:71

---

#### OnTransitionInterrupted { #ontransitioninterrupted-2 }

```cpp
FComposableCameraTransitionEventDelegate OnTransitionInterrupted
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:72
