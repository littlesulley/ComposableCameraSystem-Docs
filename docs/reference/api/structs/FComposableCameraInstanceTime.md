
# FComposableCameraInstanceTime { #fcomposablecamerainstancetime }

```cpp
#include <ComposableCameraInstanceTime.h>
```

```cpp
struct FComposableCameraInstanceTime
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceTime.h:10

Sequence-time clock shared by draft and runtime instances. Never advances on a viewport tick.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FSample`](FSample.md#fsample) | [`Sample`](#sample) `inline` |  |
| `void` | [`Reset`](#reset) `inline` |  |

---

#### Sample { #sample }

`inline`

```cpp
inline FSample Sample(FFrameTime Time, FFrameRate Rate, bool bDiscontinuity, bool bInvalidated)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceTime.h:18

---

#### Reset { #reset }

`inline`

```cpp
inline void Reset()
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceTime.h:28

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsDiscontinuousStatus`](#isdiscontinuousstatus) `static` `inline` |  |

---

#### IsDiscontinuousStatus { #isdiscontinuousstatus }

`static` `inline`

```cpp
static inline bool IsDiscontinuousStatus(EMovieScenePlayerStatus::Type Status)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceTime.h:29

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FFrameTime` | [`Previous`](#previous)  |  |
| `bool` | [`bHasTime`](#bhastime)  |  |

---

#### Previous { #previous }

```cpp
FFrameTime Previous
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceTime.h:35

---

#### bHasTime { #bhastime }

```cpp
bool bHasTime = false
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceTime.h:36
