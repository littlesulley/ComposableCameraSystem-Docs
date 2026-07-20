# FComposableCameraDebugSnapshot { #fcomposablecameradebugsnapshot }

```cpp
#include <ComposableCameraDebugSnapshot.h>
```

Complete debug snapshot of a running camera instance, captured on demand by the editor during PIE.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bIsValid`](#bisvalid) | False until the first successful snapshot. |
| `FComposableCameraPose` | [`FinalPose`](#finalpose) | Final camera pose after all nodes and post-tick work. |
| `TArray< FComposableCameraNodeDebugEntry >` | [`NodeEntries`](#nodeentries) | Per-node debug entries in execution order. |
| `TArray< TPair< FName, FString > >` | [`ExposedParameterValues`](#exposedparametervalues) | Current exposed parameter values. |
| `TArray< TPair< FName, FString > >` | [`InternalVariableValues`](#internalvariablevalues) | Current internal variable values. |
| `FName` | [`ContextName`](#contextname) | Context this camera is running in. |
| `bool` | [`bIsActiveCamera`](#bisactivecamera) | Whether this is the active evaluated camera. |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset) `inline` | Resets the snapshot to an invalid empty state. |

---

#### bIsValid { #bisvalid }

```cpp
bool bIsValid = false
```

---

#### FinalPose { #finalpose }

```cpp
FComposableCameraPose FinalPose
```

---

#### NodeEntries { #nodeentries }

```cpp
TArray< FComposableCameraNodeDebugEntry > NodeEntries
```

---

#### ExposedParameterValues { #exposedparametervalues }

```cpp
TArray< TPair< FName, FString > > ExposedParameterValues
```

---

#### InternalVariableValues { #internalvariablevalues }

```cpp
TArray< TPair< FName, FString > > InternalVariableValues
```

---

#### ContextName { #contextname }

```cpp
FName ContextName
```

---

#### bIsActiveCamera { #bisactivecamera }

```cpp
bool bIsActiveCamera = false
```

---

#### Reset { #reset }

`inline`

```cpp
inline void Reset()
```
