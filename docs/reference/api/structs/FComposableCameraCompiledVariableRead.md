
# FComposableCameraCompiledVariableRead { #fcomposablecameracompiledvariableread }

```cpp
#include <ComposableCameraTypeAsset.h>
```

```cpp
struct FComposableCameraCompiledVariableRead
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:220

Cooked compact record for a Variable Get -> Node Input Pin connection so editor-heavy VariableNodes (positions, GUIDs, setter UI state) stays editor-only.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`VariableName`](#variablename-4)  |  |
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex-4)  |  |
| `FName` | [`TargetPinName`](#targetpinname-2)  |  |

---

#### VariableName { #variablename-4 }

```cpp
FName VariableName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:225

---

#### RuntimeNodeIndex { #runtimenodeindex-4 }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:228

---

#### TargetPinName { #targetpinname-2 }

```cpp
FName TargetPinName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:231
