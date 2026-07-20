# FComposableCameraNodeDebugEntry { #fcomposablecameranodedebugentry }

```cpp
#include <ComposableCameraDebugSnapshot.h>
```

Per-node debug entry captured by `AComposableCameraCameraBase::SnapshotDebugState()` for editor runtime inspection.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FString` | [`NodeDisplayName`](#nodedisplayname) | Display name of the runtime node class. |
| `int32` | [`NodeIndex`](#nodeindex) | Index in the type asset's `NodeTemplates` array. |
| `bool` | [`bWasTicked`](#bwasticked) | True if the node ticked in the captured frame. |
| `FComposableCameraPose` | [`PoseAfterNode`](#poseafternode) | Pose captured immediately after the node completed. |
| `TArray< FComposableCameraNodeParameterDebugValue >` | [`ParameterValues`](#parametervalues) | Current formatted values for authored parameters and editable properties. |
| `TArray< TPair< FName, FString > >` | [`OutputPinValues`](#outputpinvalues) | Current formatted output-pin values. |

---

#### NodeDisplayName { #nodedisplayname }

```cpp
FString NodeDisplayName
```

---

#### NodeIndex { #nodeindex }

```cpp
int32 NodeIndex = INDEX_NONE
```

---

#### bWasTicked { #bwasticked }

```cpp
bool bWasTicked = false
```

---

#### PoseAfterNode { #poseafternode }

```cpp
FComposableCameraPose PoseAfterNode
```

---

#### ParameterValues { #parametervalues }

```cpp
TArray< FComposableCameraNodeParameterDebugValue > ParameterValues
```

---

#### OutputPinValues { #outputpinvalues }

```cpp
TArray< TPair< FName, FString > > OutputPinValues
```
