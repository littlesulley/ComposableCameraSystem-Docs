
# FComposableCameraCompiledDoubleInput { #fcomposablecameracompileddoubleinput }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledDoubleInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:73

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-3)  |  |
| `double` | [`Constant`](#constant-2)  |  |

---

#### DataOffset { #dataoffset-3 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:75

---

#### Constant { #constant-2 }

```cpp
double Constant = 0.0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:76

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`Read`](#read-3) `const` `inline` |  |

---

#### Read { #read-3 }

`const` `inline`

```cpp
inline double Read(const uint8 * StorageData, int32 StorageSize) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:78
