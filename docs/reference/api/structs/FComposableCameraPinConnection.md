
# FComposableCameraPinConnection { #fcomposablecamerapinconnection }

```cpp
#include <ComposableCameraNodePinTypes.h>
```

```cpp
struct FComposableCameraPinConnection
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:224

Describes a data-pin connection between two nodes in a camera type asset.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`SourceNodeIndex`](#sourcenodeindex)  | Index of the source node in the camera type's NodeTemplates array. |
| `FName` | [`SourcePinName`](#sourcepinname-1)  | Name of the output pin on the source node. |
| `int32` | [`TargetNodeIndex`](#targetnodeindex)  | Index of the target node in the camera type's NodeTemplates array. |
| `FName` | [`TargetPinName`](#targetpinname)  | Name of the input pin on the target node. |

---

#### SourceNodeIndex { #sourcenodeindex }

```cpp
int32 SourceNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:230

Index of the source node in the camera type's NodeTemplates array.

---

#### SourcePinName { #sourcepinname-1 }

```cpp
FName SourcePinName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:234

Name of the output pin on the source node.

---

#### TargetNodeIndex { #targetnodeindex }

```cpp
int32 TargetNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:238

Index of the target node in the camera type's NodeTemplates array.

---

#### TargetPinName { #targetpinname }

```cpp
FName TargetPinName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:242

Name of the input pin on the target node.
