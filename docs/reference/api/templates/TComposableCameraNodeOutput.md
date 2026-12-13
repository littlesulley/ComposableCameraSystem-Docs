
# TComposableCameraNodeOutput { #tcomposablecameranodeoutput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename T>
struct TComposableCameraNodeOutput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:248

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-1)  |  |

---

#### DataOffset { #dataoffset-1 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:250

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Write`](#write) `const` `inline` |  |

---

#### Write { #write }

`const` `inline`

```cpp
inline void Write(FComposableCameraRuntimeDataBlock * DataBlock, const T & Value) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:252
