
# TComposableCameraNodeDelegateInput { #tcomposablecameranodedelegateinput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
struct TComposableCameraNodeDelegateInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:175

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PinName`](#pinname-6)  |  |
| `const FScriptDelegate *` | [`FallbackPtr`](#fallbackptr-1)  |  |

---

#### PinName { #pinname-6 }

```cpp
FName PinName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:177

---

#### FallbackPtr { #fallbackptr-1 }

```cpp
const FScriptDelegate * FallbackPtr = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:178

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `const FScriptDelegate *` | [`Get`](#get-7) `const` `inline` |  |

---

#### Get { #get-7 }

`const` `inline`

```cpp
inline const FScriptDelegate * Get(const FComposableCameraRuntimeDataBlock * DataBlock, int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:180
