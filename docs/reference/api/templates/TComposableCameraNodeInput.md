
# TComposableCameraNodeInput { #tcomposablecameranodeinput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename T>
struct TComposableCameraNodeInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:46

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset)  |  |
| `T` | [`Fallback`](#fallback)  |  |

---

#### DataOffset { #dataoffset }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:48

---

#### Fallback { #fallback }

```cpp
T Fallback {}
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:49

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `T` | [`Get`](#get-1) `const` `inline` |  |

---

#### Get { #get-1 }

`const` `inline`

```cpp
inline T Get(const FComposableCameraRuntimeDataBlock * DataBlock) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:51
