
# FComposableCameraContextSnapshot { #fcomposablecameracontextsnapshot }

```cpp
#include <ComposableCameraDebugPanelData.h>
```

```cpp
struct FComposableCameraContextSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:194

One context entry in the stack snapshot. Produced by [UComposableCameraDirector::BuildDebugSnapshot](../core/UComposableCameraDirector.md#builddebugsnapshot) (via the stack).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`ContextName`](#contextname-1)  | Name of this context (from project settings). |
| `bool` | [`bIsActive`](#bisactive-1)  | True if this is the active (top-of-stack) context. |
| `bool` | [`bIsBase`](#bisbase-1)  | True if this is the base (index 0) context. |
| `bool` | [`bIsPendingDestroy`](#bispendingdestroy)  | True if this entry is in PendingDestroyEntries (popped but still evaluating as a reference leaf during a transition). |
| TArray< [`FComposableCameraTreeNodeSnapshot`](FComposableCameraTreeNodeSnapshot.md#fcomposablecameratreenodesnapshot) > | [`TreeNodes`](#treenodes)  | DFS pre-order flattened tree nodes for this context's Director. |
| TArray< [`FComposableCameraPatchSnapshot`](FComposableCameraPatchSnapshot.md#fcomposablecamerapatchsnapshot) > | [`Patches`](#patches-1)  | Active patches on this context's Director, in Apply iteration order. |
| `FString` | [`RunningCameraDisplay`](#runningcameradisplay)  | Display name of the director's RunningCamera ("(none)" if null). |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`LastPose`](#lastpose)  | Last evaluated pose from this director (for Director::LastEvaluatedPose). |

---

#### ContextName { #contextname-1 }

```cpp
FName ContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:197

Name of this context (from project settings).

---

#### bIsActive { #bisactive-1 }

```cpp
bool bIsActive = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:200

True if this is the active (top-of-stack) context.

---

#### bIsBase { #bisbase-1 }

```cpp
bool bIsBase = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:203

True if this is the base (index 0) context.

---

#### bIsPendingDestroy { #bispendingdestroy }

```cpp
bool bIsPendingDestroy = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:207

True if this entry is in PendingDestroyEntries (popped but still evaluating as a reference leaf during a transition).

---

#### TreeNodes { #treenodes }

```cpp
TArray< FComposableCameraTreeNodeSnapshot > TreeNodes
```

Type: TArray< [`FComposableCameraTreeNodeSnapshot`](FComposableCameraTreeNodeSnapshot.md#fcomposablecameratreenodesnapshot) >

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:210

DFS pre-order flattened tree nodes for this context's Director.

---

#### Patches { #patches-1 }

```cpp
TArray< FComposableCameraPatchSnapshot > Patches
```

Type: TArray< [`FComposableCameraPatchSnapshot`](FComposableCameraPatchSnapshot.md#fcomposablecamerapatchsnapshot) >

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:213

Active patches on this context's Director, in Apply iteration order.

---

#### RunningCameraDisplay { #runningcameradisplay }

```cpp
FString RunningCameraDisplay
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:216

Display name of the director's RunningCamera ("(none)" if null).

---

#### LastPose { #lastpose }

```cpp
FComposableCameraPose LastPose
```

Type: [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:219

Last evaluated pose from this director (for Director::LastEvaluatedPose).
