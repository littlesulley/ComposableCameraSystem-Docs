
# FComposableCameraCompiledVectorInput { #fcomposablecameracompiledvectorinput }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledVectorInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:128

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`DataOffset`](#dataoffset-10)  |  |
| `FVector` | [`Constant`](#constant-3)  |  |

---

#### DataOffset { #dataoffset-10 }

```cpp
int32 DataOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:130

---

#### Constant { #constant-3 }

```cpp
FVector Constant = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:131

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Read`](#read-4) `const` `inline` |  |

---

#### Read { #read-4 }

`const` `inline`

```cpp
inline FVector Read(const uint8 * StorageData, int32 StorageSize) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:133
