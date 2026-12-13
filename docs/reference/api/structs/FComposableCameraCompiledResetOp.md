
# FComposableCameraCompiledResetOp { #fcomposablecameracompiledresetop }

```cpp
#include <ComposableCameraCompiledLayout.h>
```

```cpp
struct FComposableCameraCompiledResetOp
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:443

Pre-compiled per-frame reset operation for [FComposableCameraInternalVariable](FComposableCameraInternalVariable.md#fcomposablecamerainternalvariable) with bResetEveryFrame == true.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`VariableName`](#variablename-1)  |  |
| `int32` | [`Offset`](#offset-2)  |  |
| `int32` | [`ByteSize`](#bytesize)  |  |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-3)  |  |
| `bool` | [`bIsExposedVariable`](#bisexposedvariable)  |  |

---

#### VariableName { #variablename-1 }

```cpp
FName VariableName
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:445

---

#### Offset { #offset-2 }

```cpp
int32 Offset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:446

---

#### ByteSize { #bytesize }

```cpp
int32 ByteSize = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:447

---

#### PinType { #pintype-3 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:448

---

#### bIsExposedVariable { #bisexposedvariable }

```cpp
bool bIsExposedVariable = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraCompiledLayout.h:449
