
# FComposableCameraTransitionInitParams { #fcomposablecameratransitioninitparams }

```cpp
#include <ComposableCameraTransitionBase.h>
```

```cpp
struct FComposableCameraTransitionInitParams
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:24

Parameters passed when a transition is initialized. Contains the source pose data needed for transitions to set up their internal state.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`CurrentSourcePose`](#currentsourcepose)  | Source pose at the moment the transition starts (the blended output the player was seeing). |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`PreviousSourcePose`](#previoussourcepose)  | Previous frame's source pose (for velocity-based transitions like inertialization). |
| `float` | [`DeltaTime`](#deltatime)  | Delta time of the frame when the transition was created. |

---

#### CurrentSourcePose { #currentsourcepose }

```cpp
FComposableCameraPose CurrentSourcePose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:30

Source pose at the moment the transition starts (the blended output the player was seeing).

---

#### PreviousSourcePose { #previoussourcepose }

```cpp
FComposableCameraPose PreviousSourcePose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:34

Previous frame's source pose (for velocity-based transitions like inertialization).

---

#### DeltaTime { #deltatime }

```cpp
float DeltaTime { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:38

Delta time of the frame when the transition was created.
