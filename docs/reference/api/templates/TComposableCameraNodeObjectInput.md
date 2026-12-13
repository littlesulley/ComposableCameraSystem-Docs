
# TComposableCameraNodeObjectInput { #tcomposablecameranodeobjectinput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename ObjectType = UObject>
struct TComposableCameraNodeObjectInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:113

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-4)  |  |
| `TWeakObjectPtr< ObjectType >` | [`Fallback`](#fallback-3)  |  |

---

#### DataOffset { #dataoffset-4 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:115

---

#### Fallback { #fallback-3 }

```cpp
TWeakObjectPtr< ObjectType > Fallback
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:116

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `ObjectType *` | [`Get`](#get-6) `const` `inline` |  |

---

#### Get { #get-6 }

`const` `inline`

```cpp
inline ObjectType * Get(const FComposableCameraRuntimeDataBlock * DataBlock) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:118
