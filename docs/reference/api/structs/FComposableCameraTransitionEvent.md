
# FComposableCameraTransitionEvent { #fcomposablecameratransitionevent }

```cpp
#include "Events/ComposableCameraEvents.h"
```

```cpp
struct FComposableCameraTransitionEvent
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:22

The [transition delegates](../../../user-guide/blueprint-api.md#transition-events) report the endpoints at the time the blend started. Either instance may have retired by delivery.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int64` | [`TransitionId`](#transitionid)  | Unique within the owning camera manager, shared by all copies of this blend. |
| `FName` | [`ContextName`](#contextname-2)  | Destination context, including a resumed or background context. |
| `FName` | [`TransitionClass`](#transitionclass)  | Name of the transition class. |
| `float` | [`Duration`](#duration-7)  | Transition time in seconds at installation. |
| TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`SourceCamera`](#sourcecamera)  | Weak reference to the original source. Check validity before use. |
| TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`TargetCamera`](#targetcamera)  | Weak reference to the original target. Check validity before use. |
| `FName` | [`SourceName`](#sourcename)  | Type asset names survive retirement. Legacy cameras use their instance names. |
| `FName` | [`TargetName`](#targetname)  | Original target asset or legacy instance name. |
| [`EComposableCameraTransitionRole`](../enumerations/Enumerations.md#ecomposablecameratransitionrole) | [`Role`](#role)  | Manager, Source, Target or SourceAndTarget for this recipient. |

---

#### TransitionId { #transitionid }

```cpp
int64 TransitionId = 0
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:28

Unique within the owning camera manager, shared by all copies of this blend.

---

#### ContextName { #contextname-2 }

```cpp
FName ContextName
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:32

Destination context, including a resumed or background context.

---

#### TransitionClass { #transitionclass }

```cpp
FName TransitionClass
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:35

---

#### Duration { #duration-7 }

```cpp
float Duration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:38

---

#### SourceCamera { #sourcecamera }

```cpp
TWeakObjectPtr< UComposableCameraInstance > SourceCamera
```

Type: TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:41

---

#### TargetCamera { #targetcamera }

```cpp
TWeakObjectPtr< UComposableCameraInstance > TargetCamera
```

Type: TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:44

---

#### SourceName { #sourcename }

```cpp
FName SourceName
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:48

Type asset names survive retirement. Legacy cameras use their instance names.

---

#### TargetName { #targetname }

```cpp
FName TargetName
```

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:51

---

#### Role { #role }

```cpp
EComposableCameraTransitionRole Role = EComposableCameraTransitionRole::Manager
```

Type: [`EComposableCameraTransitionRole`](../enumerations/Enumerations.md#ecomposablecameratransitionrole)

Defined in Source/ComposableCameraSystem/Public/Events/ComposableCameraEvents.h:54
