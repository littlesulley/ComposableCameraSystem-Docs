
# FComposableCameraCompiledBoolInput { #fcomposablecameracompiledboolinput }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledBoolInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:90

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset)  |  |
| `bool` | [`bConstant`](#bconstant)  |  |

---

#### DataOffset { #dataoffset }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:92

---

#### bConstant { #bconstant }

```cpp
bool bConstant = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:93

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`Read`](#read) `const` `inline` |  |

---

#### Read { #read }

`const` `inline`

```cpp
inline bool Read(const uint8 * StorageData, int32 StorageSize) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:95
