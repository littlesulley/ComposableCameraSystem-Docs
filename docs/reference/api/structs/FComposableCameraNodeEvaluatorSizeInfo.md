
# FComposableCameraNodeEvaluatorSizeInfo { #fcomposablecameranodeevaluatorsizeinfo }

```cpp
#include <ComposableCameraNodeEvaluatorStorage.h>
```

```cpp
struct FComposableCameraNodeEvaluatorSizeInfo
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:15

Compile-time size & alignment descriptor for pre-sizing [FComposableCameraNodeEvaluatorStorage](../helpers/Typedefs.md#fcomposablecameranodeevaluatorstorage) inside [FComposableCameraCompiledLayout](FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout) so camera activation performs a single slab allocation.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint32` | [`Size`](#size-3)  |  |
| `uint32` | [`Alignment`](#alignment-1)  |  |

---

#### Size { #size-3 }

```cpp
uint32 Size = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:17

---

#### Alignment { #alignment-1 }

```cpp
uint32 Alignment = 32
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:18

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraNodeEvaluatorSizeInfo`](#fcomposablecameranodeevaluatorsizeinfo) | [`For`](#for) `static` `inline` `constexpr` |  |

---

#### For { #for }

`static` `inline` `constexpr`

```cpp
template<typename EvaluatorType> constexpr static inline FComposableCameraNodeEvaluatorSizeInfo For()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:21
