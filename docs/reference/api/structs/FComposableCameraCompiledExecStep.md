
# FComposableCameraCompiledExecStep { #fcomposablecameracompiledexecstep }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledExecStep
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:288

Single pre-compiled step in either the per-frame camera chain or BeginPlay compute chain.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraCompiledStepKind`](../enumerations/Enumerations.md#ecomposablecameracompiledstepkind) | [`Kind`](#kind-1)  |  |
| `int32` | [`NodeIndex`](#nodeindex-2)  |  |
| `int32` | [`SourceOffset`](#sourceoffset)  |  |
| `int32` | [`TargetOffset`](#targetoffset)  |  |
| `int32` | [`ByteSize`](#bytesize-1)  |  |
| `int32` | [`MathPayloadIndex`](#mathpayloadindex)  |  |

---

#### Kind { #kind-1 }

```cpp
EComposableCameraCompiledStepKind Kind = EComposableCameraCompiledStepKind::CameraNode
```

Type: [`EComposableCameraCompiledStepKind`](../enumerations/Enumerations.md#ecomposablecameracompiledstepkind)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:290

---

#### NodeIndex { #nodeindex-2 }

```cpp
int32 NodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:291

---

#### SourceOffset { #sourceoffset }

```cpp
int32 SourceOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:292

---

#### TargetOffset { #targetoffset }

```cpp
int32 TargetOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:293

---

#### ByteSize { #bytesize-1 }

```cpp
int32 ByteSize = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:294

---

#### MathPayloadIndex { #mathpayloadindex }

```cpp
int32 MathPayloadIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:295
