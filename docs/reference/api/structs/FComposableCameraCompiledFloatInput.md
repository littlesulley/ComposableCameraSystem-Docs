
# FComposableCameraCompiledFloatInput { #fcomposablecameracompiledfloatinput }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledFloatInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:56

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-1)  |  |
| `float` | [`Constant`](#constant)  |  |

---

#### DataOffset { #dataoffset-1 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:58

---

#### Constant { #constant }

```cpp
float Constant = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:59

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`Read`](#read-1) `const` `inline` |  |

---

#### Read { #read-1 }

`const` `inline`

```cpp
inline float Read(const uint8 * StorageData, int32 StorageSize) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:61
