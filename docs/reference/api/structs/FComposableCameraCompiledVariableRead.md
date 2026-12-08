
# FComposableCameraCompiledVariableRead { #fcomposablecameracompiledvariableread }

```cpp
#include <ComposableCameraTypeAsset.h>
```

```cpp
struct FComposableCameraCompiledVariableRead
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:219

Cooked compact record for a Variable Get -> Node Input Pin connection so editor-heavy VariableNodes (positions, GUIDs, setter UI state) stays editor-only.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`VariableName`](#variablename-4)  |  |
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex-1)  |  |
| `FName` | [`TargetPinName`](#targetpinname-2)  |  |

---

#### VariableName { #variablename-4 }

```cpp
FName VariableName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:224

---

#### RuntimeNodeIndex { #runtimenodeindex-1 }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:227

---

#### TargetPinName { #targetpinname-2 }

```cpp
FName TargetPinName
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraTypeAsset.h:230
