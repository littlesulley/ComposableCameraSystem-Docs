
# FComposableCameraCompiledFloatInput { #fcomposablecameracompiledfloatinput }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledFloatInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:60

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-7)  |  |
| `float` | [`Constant`](#constant)  |  |

---

#### DataOffset { #dataoffset-7 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:62

---

#### Constant { #constant }

```cpp
float Constant = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:63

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

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:65
