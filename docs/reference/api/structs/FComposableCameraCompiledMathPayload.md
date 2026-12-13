
# FComposableCameraCompiledMathPayload { #fcomposablecameracompiledmathpayload }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledMathPayload
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:172

Pure POD inline math operator lowered from stateless math camera nodes (Scalar, Clamp, Remap, Lerp, Select, FloatToDouble, DoubleToFloat, Compare, BooleanLogic, Vector, MakeVector, BreakVector). Executes directly on RuntimeDataBlock::Storage without touching UObjects or TMap lookups.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`ResultOffset`](#resultoffset)  |  |
| `int32` | [`ResultOffset1`](#resultoffset1)  |  |
| `int32` | [`ResultOffset2`](#resultoffset2)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float0`](#float0)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float1`](#float1)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float2`](#float2)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float3`](#float3)  |  |
| [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput) | [`Float4`](#float4)  |  |
| [`FComposableCameraCompiledDoubleInput`](FComposableCameraCompiledDoubleInput.md#fcomposablecameracompileddoubleinput) | [`Double0`](#double0)  |  |
| [`FComposableCameraCompiledBoolInput`](FComposableCameraCompiledBoolInput.md#fcomposablecameracompiledboolinput) | [`Bool0`](#bool0)  |  |
| [`FComposableCameraCompiledBoolInput`](FComposableCameraCompiledBoolInput.md#fcomposablecameracompiledboolinput) | [`Bool1`](#bool1)  |  |
| [`FComposableCameraCompiledInt64Input`](FComposableCameraCompiledInt64Input.md#fcomposablecameracompiledint64input) | [`Int0`](#int0)  |  |
| [`FComposableCameraCompiledVectorInput`](FComposableCameraCompiledVectorInput.md#fcomposablecameracompiledvectorinput) | [`Vec0`](#vec0)  |  |
| [`FComposableCameraCompiledVectorInput`](FComposableCameraCompiledVectorInput.md#fcomposablecameracompiledvectorinput) | [`Vec1`](#vec1)  |  |

---

#### ResultOffset { #resultoffset }

```cpp
int32 ResultOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:174

---

#### ResultOffset1 { #resultoffset1 }

```cpp
int32 ResultOffset1 = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:175

---

#### ResultOffset2 { #resultoffset2 }

```cpp
int32 ResultOffset2 = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:176

---

#### Float0 { #float0 }

```cpp
FComposableCameraCompiledFloatInput Float0
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:177

---

#### Float1 { #float1 }

```cpp
FComposableCameraCompiledFloatInput Float1
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:178

---

#### Float2 { #float2 }

```cpp
FComposableCameraCompiledFloatInput Float2
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:179

---

#### Float3 { #float3 }

```cpp
FComposableCameraCompiledFloatInput Float3
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:180

---

#### Float4 { #float4 }

```cpp
FComposableCameraCompiledFloatInput Float4
```

Type: [`FComposableCameraCompiledFloatInput`](FComposableCameraCompiledFloatInput.md#fcomposablecameracompiledfloatinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:181

---

#### Double0 { #double0 }

```cpp
FComposableCameraCompiledDoubleInput Double0
```

Type: [`FComposableCameraCompiledDoubleInput`](FComposableCameraCompiledDoubleInput.md#fcomposablecameracompileddoubleinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:182

---

#### Bool0 { #bool0 }

```cpp
FComposableCameraCompiledBoolInput Bool0
```

Type: [`FComposableCameraCompiledBoolInput`](FComposableCameraCompiledBoolInput.md#fcomposablecameracompiledboolinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:183

---

#### Bool1 { #bool1 }

```cpp
FComposableCameraCompiledBoolInput Bool1
```

Type: [`FComposableCameraCompiledBoolInput`](FComposableCameraCompiledBoolInput.md#fcomposablecameracompiledboolinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:184

---

#### Int0 { #int0 }

```cpp
FComposableCameraCompiledInt64Input Int0
```

Type: [`FComposableCameraCompiledInt64Input`](FComposableCameraCompiledInt64Input.md#fcomposablecameracompiledint64input)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:185

---

#### Vec0 { #vec0 }

```cpp
FComposableCameraCompiledVectorInput Vec0
```

Type: [`FComposableCameraCompiledVectorInput`](FComposableCameraCompiledVectorInput.md#fcomposablecameracompiledvectorinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:186

---

#### Vec1 { #vec1 }

```cpp
FComposableCameraCompiledVectorInput Vec1
```

Type: [`FComposableCameraCompiledVectorInput`](FComposableCameraCompiledVectorInput.md#fcomposablecameracompiledvectorinput)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:187

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`WriteFloatResult`](#writefloatresult) `const` `inline` |  |
| `void` | [`WriteBoolResult`](#writeboolresult) `const` `inline` |  |
| `void` | [`WriteVectorResult`](#writevectorresult) `const` `inline` |  |
| `void` | [`Execute`](#execute) `const` `inline` |  |

---

#### WriteFloatResult { #writefloatresult }

`const` `inline`

```cpp
inline void WriteFloatResult(uint8 * StorageData, int32 StorageSize, float Value) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:198

---

#### WriteBoolResult { #writeboolresult }

`const` `inline`

```cpp
inline void WriteBoolResult(uint8 * StorageData, int32 StorageSize, bool bValue) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:203

---

#### WriteVectorResult { #writevectorresult }

`const` `inline`

```cpp
inline void WriteVectorResult(uint8 * StorageData, int32 StorageSize, const FVector & Value) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:212

---

#### Execute { #execute }

`const` `inline`

```cpp
inline void Execute(EComposableCameraCompiledStepKind Kind, uint8 * StorageData, int32 StorageSize) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:221

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`WriteFloatAtOffset`](#writefloatatoffset) `static` `inline` |  |

---

#### WriteFloatAtOffset { #writefloatatoffset }

`static` `inline`

```cpp
static inline void WriteFloatAtOffset(uint8 * StorageData, int32 StorageSize, int32 Offset, float Value)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:189
