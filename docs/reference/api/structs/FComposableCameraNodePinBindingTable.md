
# FComposableCameraNodePinBindingTable { #fcomposablecameranodepinbindingtable }

```cpp
#include <ComposableCameraCameraNodeBase.h>
```

```cpp
struct FComposableCameraNodePinBindingTable
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:61

Class-level binding table for a camera node UClass.

Built lazily per concrete class layout and cached module-locally. Editor recompilation invalidates the cached layout before its fields are consumed. The node's TickNode prologue uses this to re-resolve every input pin into its matching UPROPERTY field each frame, so subclass code can just read members directly instead of calling GetInputPinValue<T>(FName).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraNodePinBinding`](FComposableCameraNodePinBinding.md#fcomposablecameranodepinbinding) > | [`InputBindings`](#inputbindings)  | All input pins that have a matched top-level UPROPERTY on the node. |

---

#### InputBindings { #inputbindings }

```cpp
TArray< FComposableCameraNodePinBinding > InputBindings
```

Type: TArray< [`FComposableCameraNodePinBinding`](FComposableCameraNodePinBinding.md#fcomposablecameranodepinbinding) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:64

All input pins that have a matched top-level UPROPERTY on the node.
