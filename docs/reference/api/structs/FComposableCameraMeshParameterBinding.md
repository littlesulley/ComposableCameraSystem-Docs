
# FComposableCameraMeshParameterBinding { #fcomposablecamerameshparameterbinding }

```cpp
#include <ComposableCameraMeshProfile.h>
```

```cpp
struct FComposableCameraMeshParameterBinding
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:40

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraMeshParameterSource`](../enumerations/Enumerations.md#ecomposablecamerameshparametersource) | [`Source`](#source-2)  |  |
| `FName` | [`FunctionName`](#functionname)  | Delegate only. Function must match the selected Action property's signature. |

---

#### Source { #source-2 }

```cpp
EComposableCameraMeshParameterSource Source = EComposableCameraMeshParameterSource::Pawn
```

Type: [`EComposableCameraMeshParameterSource`](../enumerations/Enumerations.md#ecomposablecamerameshparametersource)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:45

---

#### FunctionName { #functionname }

```cpp
FName FunctionName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraMeshProfile.h:49

Delegate only. Function must match the selected Action property's signature.
