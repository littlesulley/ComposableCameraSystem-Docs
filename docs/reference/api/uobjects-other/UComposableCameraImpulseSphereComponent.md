
# UComposableCameraImpulseSphereComponent { #ucomposablecameraimpulsespherecomponent }

```cpp
#include <ComposableCameraImpulseResolutionNode.h>
```

```cpp
class UComposableCameraImpulseSphereComponent
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraImpulseResolutionNode.h:20

> **Inherits:** `USphereComponent`

Lightweight overlap sphere component linking world trigger overlaps directly back to its owning [UComposableCameraImpulseResolutionNode](../nodes/UComposableCameraImpulseResolutionNode.md#ucomposablecameraimpulseresolutionnode) without requiring an [AComposableCameraCameraBase](../actors/AComposableCameraCameraBase.md#acomposablecameracamerabase) actor.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`UComposableCameraImpulseResolutionNode`](../nodes/UComposableCameraImpulseResolutionNode.md#ucomposablecameraimpulseresolutionnode) > | [`OwningImpulseNode`](#owningimpulsenode)  |  |

---

#### OwningImpulseNode { #owningimpulsenode }

```cpp
TWeakObjectPtr< UComposableCameraImpulseResolutionNode > OwningImpulseNode
```

Type: TWeakObjectPtr< [`UComposableCameraImpulseResolutionNode`](../nodes/UComposableCameraImpulseResolutionNode.md#ucomposablecameraimpulseresolutionnode) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraImpulseResolutionNode.h:25
