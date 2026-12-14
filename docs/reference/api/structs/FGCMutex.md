
# FGCMutex { #fgcmutex }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FGCMutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:536

Copyable wrapper so the layout stays copy/move-constructible. Copies get a fresh mutex.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `UE::FMutex` | [`Mutex`](#mutex)  |  |

---

#### Mutex { #mutex }

```cpp
UE::FMutex Mutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:538

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FGCMutex`](#fgcmutex-1)  | Defaulted constructor. |
|  | [`FGCMutex`](#fgcmutex-2) `inline` |  |
| [`FGCMutex`](#fgcmutex-1) & | [`operator=`](#operator-13) `inline` |  |

---

#### FGCMutex { #fgcmutex-1 }

```cpp
FGCMutex() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:539

Defaulted constructor.

---

#### FGCMutex { #fgcmutex-2 }

`inline`

```cpp
inline FGCMutex(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:540

---

#### operator= { #operator-13 }

`inline`

```cpp
inline FGCMutex & operator=(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:541

## FGCMutex { #fgcmutex-3 }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FGCMutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:211

Copyable per-node mutex: SnapshotRoot subtrees are shared across EvaluationTree UObjects, so parallel GC may walk the same node from two AROs concurrently. Copies get a fresh mutex.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `UE::FMutex` | [`Mutex`](#mutex-1)  |  |

---

#### Mutex { #mutex-1 }

```cpp
UE::FMutex Mutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:213

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FGCMutex`](#fgcmutex-4)  | Defaulted constructor. |
|  | [`FGCMutex`](#fgcmutex-5) `inline` |  |
| [`FGCMutex`](#fgcmutex-4) & | [`operator=`](#operator-14) `inline` |  |

---

#### FGCMutex { #fgcmutex-4 }

```cpp
FGCMutex() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:214

Defaulted constructor.

---

#### FGCMutex { #fgcmutex-5 }

`inline`

```cpp
inline FGCMutex(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:215

---

#### operator= { #operator-14 }

`inline`

```cpp
inline FGCMutex & operator=(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:216

## FGCMutex { #fgcmutex }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FGCMutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:536

Copyable wrapper so the layout stays copy/move-constructible. Copies get a fresh mutex.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `UE::FMutex` | [`Mutex`](#mutex)  |  |

---

#### Mutex { #mutex }

```cpp
UE::FMutex Mutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:538

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FGCMutex`](#fgcmutex-1)  | Defaulted constructor. |
|  | [`FGCMutex`](#fgcmutex-2) `inline` |  |
| [`FGCMutex`](#fgcmutex-1) & | [`operator=`](#operator-13) `inline` |  |

---

#### FGCMutex { #fgcmutex-1 }

```cpp
FGCMutex() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:539

Defaulted constructor.

---

#### FGCMutex { #fgcmutex-2 }

`inline`

```cpp
inline FGCMutex(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:540

---

#### operator= { #operator-13 }

`inline`

```cpp
inline FGCMutex & operator=(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:541

## FGCMutex { #fgcmutex-3 }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FGCMutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:211

Copyable per-node mutex: SnapshotRoot subtrees are shared across EvaluationTree UObjects, so parallel GC may walk the same node from two AROs concurrently. Copies get a fresh mutex.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `UE::FMutex` | [`Mutex`](#mutex-1)  |  |

---

#### Mutex { #mutex-1 }

```cpp
UE::FMutex Mutex
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:213

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FGCMutex`](#fgcmutex-4)  | Defaulted constructor. |
|  | [`FGCMutex`](#fgcmutex-5) `inline` |  |
| [`FGCMutex`](#fgcmutex-4) & | [`operator=`](#operator-14) `inline` |  |

---

#### FGCMutex { #fgcmutex-4 }

```cpp
FGCMutex() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:214

Defaulted constructor.

---

#### FGCMutex { #fgcmutex-5 }

`inline`

```cpp
inline FGCMutex(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:215

---

#### operator= { #operator-14 }

`inline`

```cpp
inline FGCMutex & operator=(const FGCMutex &)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:216
