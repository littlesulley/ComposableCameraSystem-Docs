# FComposableCameraNodeParameterDebugValue { #fcomposablecameranodeparameterdebugvalue }

```cpp
#include <ComposableCameraDebugSnapshot.h>
```

One current runtime parameter value captured for a camera node in editor builds.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`ParameterName`](#parametername) | Stable property or pin name. Compound subobject values use `Parent.Child`. |
| `FString` | [`DisplayName`](#displayname) | User-facing label from pin metadata or reflected property display text. |
| `FString` | [`Value`](#value) | Current runtime value formatted for editor display. |

---

#### ParameterName { #parametername }

```cpp
FName ParameterName
```

---

#### DisplayName { #displayname }

```cpp
FString DisplayName
```

---

#### Value { #value }

```cpp
FString Value
```
