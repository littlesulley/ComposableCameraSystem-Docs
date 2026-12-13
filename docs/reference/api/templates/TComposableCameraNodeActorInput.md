
# TComposableCameraNodeActorInput { #tcomposablecameranodeactorinput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename ActorType = AActor>
struct TComposableCameraNodeActorInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:96

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-3)  |  |
| `TWeakObjectPtr< ActorType >` | [`Fallback`](#fallback-2)  |  |

---

#### DataOffset { #dataoffset-3 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:98

---

#### Fallback { #fallback-2 }

```cpp
TWeakObjectPtr< ActorType > Fallback
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:99

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `ActorType *` | [`Get`](#get-5) `const` `inline` |  |

---

#### Get { #get-5 }

`const` `inline`

```cpp
inline ActorType * Get(const FComposableCameraRuntimeDataBlock * DataBlock) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:101
