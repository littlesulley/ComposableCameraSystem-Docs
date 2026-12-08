
# FComposableCameraEvaluationTraceFrame { #fcomposablecameraevaluationtraceframe }

```cpp
#include <ComposableCameraTraceTypes.h>
```

```cpp
struct FComposableCameraEvaluationTraceFrame
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:129

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint64` | [`FrameCycle`](#framecycle-1)  |  |
| `double` | [`RecordingTime`](#recordingtime-1)  |  |
| `uint64` | [`WorldId`](#worldid-1)  |  |
| `uint64` | [`SourceObjectId`](#sourceobjectid)  |  |
| `uint64` | [`OwnerPawnId`](#ownerpawnid)  |  |
| `uint64` | [`PlayerControllerId`](#playercontrollerid-1)  |  |
| `uint64` | [`ViewTargetActorId`](#viewtargetactorid-1)  |  |
| [`EComposableCameraTraceSourceKind`](../enumerations/Enumerations.md#ecomposablecameratracesourcekind) | [`SourceKind`](#sourcekind-1)  |  |
| [`EComposableCameraTraceProjectionStatus`](../enumerations/Enumerations.md#ecomposablecameratraceprojectionstatus) | [`ProjectionStatus`](#projectionstatus)  |  |
| `FName` | [`CameraTypeAssetName`](#cameratypeassetname)  |  |
| `FName` | [`ContextName`](#contextname-4)  |  |
| `int32` | [`ContextStackDepth`](#contextstackdepth)  |  |
| `FName` | [`TransitionName`](#transitionname)  |  |
| `float` | [`TransitionBlendWeight`](#transitionblendweight)  |  |
| [`FComposableCameraTracePose`](FComposableCameraTracePose.md#fcomposablecameratracepose) | [`CCSPose`](#ccspose)  |  |
| TArray< [`FComposableCameraDebugPrimitive`](FComposableCameraDebugPrimitive.md#fcomposablecameradebugprimitive) > | [`Primitives`](#primitives-1)  |  |

---

#### FrameCycle { #framecycle-1 }

```cpp
uint64 FrameCycle = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:131

---

#### RecordingTime { #recordingtime-1 }

```cpp
double RecordingTime = 0.0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:132

---

#### WorldId { #worldid-1 }

```cpp
uint64 WorldId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:133

---

#### SourceObjectId { #sourceobjectid }

```cpp
uint64 SourceObjectId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:134

---

#### OwnerPawnId { #ownerpawnid }

```cpp
uint64 OwnerPawnId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:135

---

#### PlayerControllerId { #playercontrollerid-1 }

```cpp
uint64 PlayerControllerId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:136

---

#### ViewTargetActorId { #viewtargetactorid-1 }

```cpp
uint64 ViewTargetActorId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:137

---

#### SourceKind { #sourcekind-1 }

```cpp
EComposableCameraTraceSourceKind SourceKind = EComposableCameraTraceSourceKind::Unknown
```

Type: [`EComposableCameraTraceSourceKind`](../enumerations/Enumerations.md#ecomposablecameratracesourcekind)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:138

---

#### ProjectionStatus { #projectionstatus }

```cpp
EComposableCameraTraceProjectionStatus ProjectionStatus = EComposableCameraTraceProjectionStatus::None
```

Type: [`EComposableCameraTraceProjectionStatus`](../enumerations/Enumerations.md#ecomposablecameratraceprojectionstatus)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:139

---

#### CameraTypeAssetName { #cameratypeassetname }

```cpp
FName CameraTypeAssetName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:140

---

#### ContextName { #contextname-4 }

```cpp
FName ContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:141

---

#### ContextStackDepth { #contextstackdepth }

```cpp
int32 ContextStackDepth = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:142

---

#### TransitionName { #transitionname }

```cpp
FName TransitionName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:143

---

#### TransitionBlendWeight { #transitionblendweight }

```cpp
float TransitionBlendWeight = -1.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:144

---

#### CCSPose { #ccspose }

```cpp
FComposableCameraTracePose CCSPose
```

Type: [`FComposableCameraTracePose`](FComposableCameraTracePose.md#fcomposablecameratracepose)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:145

---

#### Primitives { #primitives-1 }

```cpp
TArray< FComposableCameraDebugPrimitive > Primitives
```

Type: TArray< [`FComposableCameraDebugPrimitive`](FComposableCameraDebugPrimitive.md#fcomposablecameradebugprimitive) >

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:146
