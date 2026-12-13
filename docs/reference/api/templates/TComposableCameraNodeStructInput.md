
# TComposableCameraNodeStructInput { #tcomposablecameranodestructinput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename StructType>
struct TComposableCameraNodeStructInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:145

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-5)  |  |
| `const StructType *` | [`FallbackPtr`](#fallbackptr)  |  |

---

#### DataOffset { #dataoffset-5 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:147

---

#### FallbackPtr { #fallbackptr }

```cpp
const StructType * FallbackPtr = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:148

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `const StructType &` | [`GetRef`](#getref) `const` `inline` | Zero-copy struct reader for non-POD StructSlots (copies into ScratchPod only when backed by POD byte storage). |

---

#### GetRef { #getref }

`const` `inline`

```cpp
inline const StructType & GetRef(const FComposableCameraRuntimeDataBlock * DataBlock, StructType & ScratchPod) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:153

Zero-copy struct reader for non-POD StructSlots (copies into ScratchPod only when backed by POD byte storage).
