
# FComposableCameraBuildMessage { #fcomposablecamerabuildmessage }

```cpp
#include <ComposableCameraTypeAsset.h>
```

```cpp
struct FComposableCameraBuildMessage
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:35

A single message from the build/validation pipeline.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint8` | [`Severity`](#severity)  |  |
| `FText` | [`Message`](#message-1)  |  |
| `int32` | [`NodeIndex`](#nodeindex-1)  | Which node the message relates to (-1 for asset-level). |
| `bool` | [`bIsComputeChain`](#biscomputechain)  | True when NodeIndex refers to ComputeNodeTemplates; false for NodeTemplates. |
| `FName` | [`PinName`](#pinname-2)  | Which pin the message relates to (None for node-level). |

---

#### Severity { #severity }

```cpp
uint8 Severity = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:40

---

#### Message { #message-1 }

```cpp
FText Message
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:43

---

#### NodeIndex { #nodeindex-1 }

```cpp
int32 NodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:47

Which node the message relates to (-1 for asset-level).

---

#### bIsComputeChain { #biscomputechain }

```cpp
bool bIsComputeChain = false
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:51

True when NodeIndex refers to ComputeNodeTemplates; false for NodeTemplates.

---

#### PinName { #pinname-2 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:55

Which pin the message relates to (None for node-level).
