
# FComposableCameraCompiledMathPayload { #fcomposablecameracompiledmathpayload }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledMathPayload
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:145

Pure POD inline math operator lowered from stateless math camera nodes (Scalar, Clamp, Remap, Lerp, Select, FloatToDouble, DoubleToFloat). Executes directly on RuntimeDataBlock::Storage without touching UObjects or TMap lookups.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`ResultOffset`](#resultoffset)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float0`](#float0)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float1`](#float1)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float2`](#float2)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float3`](#float3)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float4`](#float4)  |  |
| [`FComposableCameraCompiledDoubleInput`](FComposableCameraCompiledDoubleInput.md#fcomposablecameracompileddoubleinput) | [`Double0`](#double0)  |  |
| [`FComposableCameraCompiledBoolInput`](FComposableCameraCompiledBoolInput.md#fcomposablecameracompiledboolinput) | [`Bool0`](#bool0)  |  |
| [`FComposableCameraCompiledInt64Input`](FComposableCameraCompiledInt64Input.md#fcomposablecameracompiledint64input) | [`Int0`](#int0)  |  |

---

#### ResultOffset { #resultoffset }

```cpp
int32 ResultOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:147

---

#### Float0 { #float0 }

```cpp
FComposableCameraCompiledFloatInput Float0
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:148

---

#### Float1 { #float1 }

```cpp
FComposableCameraCompiledFloatInput Float1
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:149

---

#### Float2 { #float2 }

```cpp
FComposableCameraCompiledFloatInput Float2
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:150

---

#### Float3 { #float3 }

```cpp
FComposableCameraCompiledFloatInput Float3
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:151

---

#### Float4 { #float4 }

```cpp
FComposableCameraCompiledFloatInput Float4
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:152

---

#### Double0 { #double0 }

```cpp
FComposableCameraCompiledDoubleInput Double0
```

Type: [`FComposableCameraCompiledDoubleInput`](FComposableCameraCompiledDoubleInput.md#fcomposablecameracompileddoubleinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:153

---

#### Bool0 { #bool0 }

```cpp
FComposableCameraCompiledBoolInput Bool0
```

Type: [`FComposableCameraCompiledBoolInput`](FComposableCameraCompiledBoolInput.md#fcomposablecameracompiledboolinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:154

---

#### Int0 { #int0 }

```cpp
FComposableCameraCompiledInt64Input Int0
```

Type: [`FComposableCameraCompiledInt64Input`](FComposableCameraCompiledInt64Input.md#fcomposablecameracompiledint64input)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:155

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`WriteFloatResult`](#writefloatresult) `const` `inline` |  |
| `void` | [`Execute`](#execute) `const` `inline` |  |

---

#### WriteFloatResult { #writefloatresult }

`const` `inline`

```cpp
inline void WriteFloatResult(uint8 * StorageData, int32 StorageSize, float Value) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:157

---

#### Execute { #execute }

`const` `inline`

```cpp
inline void Execute(EComposableCameraCompiledStepKind Kind, uint8 * StorageData, int32 StorageSize) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:166
