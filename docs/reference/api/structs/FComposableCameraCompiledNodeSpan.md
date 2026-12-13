
# FComposableCameraCompiledNodeSpan { #fcomposablecameracompilednodespan }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledNodeSpan
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:50

Contiguous slice indices into [FComposableCameraCompiledLayout](FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout)'s flat op arrays for one runtime node.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`PinCopyOpStart`](#pincopyopstart)  |  |
| `int32` | [`PinCopyOpCount`](#pincopyopcount)  |  |
| `int32` | [`OutputPinStart`](#outputpinstart)  |  |
| `int32` | [`OutputPinCount`](#outputpincount)  |  |
| `uint64` | [`CompiledClassChainLayoutHash`](#compiledclasschainlayouthash)  | Class-chain layout hash captured when this span's PinCopyOps were compiled. |

---

#### PinCopyOpStart { #pincopyopstart }

```cpp
int32 PinCopyOpStart = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:52

---

#### PinCopyOpCount { #pincopyopcount }

```cpp
int32 PinCopyOpCount = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:53

---

#### OutputPinStart { #outputpinstart }

```cpp
int32 OutputPinStart = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:54

---

#### OutputPinCount { #outputpincount }

```cpp
int32 OutputPinCount = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:55

---

#### CompiledClassChainLayoutHash { #compiledclasschainlayouthash }

```cpp
uint64 CompiledClassChainLayoutHash = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:57

Class-chain layout hash captured when this span's PinCopyOps were compiled.
