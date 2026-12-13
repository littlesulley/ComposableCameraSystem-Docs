
# TComposableCameraNodeEnumInput { #tcomposablecameranodeenuminput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename EnumType>
struct TComposableCameraNodeEnumInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:77

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-2)  |  |
| `EnumType` | [`Fallback`](#fallback-1)  |  |

---

#### DataOffset { #dataoffset-2 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:79

---

#### Fallback { #fallback-1 }

```cpp
EnumType Fallback {}
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:80

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `EnumType` | [`Get`](#get-2) `const` `inline` |  |

---

#### Get { #get-2 }

`const` `inline`

```cpp
inline EnumType Get(const FComposableCameraRuntimeDataBlock * DataBlock) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:82
