
# FComposableCameraActiveTraceFrame { #fcomposablecameraactivetraceframe }

```cpp
#include <ComposableCameraTraceTypes.h>
```

```cpp
struct FComposableCameraActiveTraceFrame
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:115

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint64` | [`FrameCycle`](#framecycle)  |  |
| `double` | [`RecordingTime`](#recordingtime)  |  |
| `uint64` | [`WorldId`](#worldid)  |  |
| `uint64` | [`PlayerControllerId`](#playercontrollerid)  |  |
| `uint64` | [`PawnId`](#pawnid)  |  |
| `uint64` | [`PlayerCameraManagerId`](#playercameramanagerid)  |  |
| `uint64` | [`ViewTargetActorId`](#viewtargetactorid)  |  |
| `uint64` | [`CameraComponentId`](#cameracomponentid)  |  |
| [`EComposableCameraTraceSourceKind`](../enumerations/Enumerations.md#ecomposablecameratracesourcekind) | [`SourceKind`](#sourcekind)  |  |
| [`FComposableCameraTracePose`](FComposableCameraTracePose.md#fcomposablecameratracepose) | [`RenderedPose`](#renderedpose)  |  |

---

#### FrameCycle { #framecycle }

```cpp
uint64 FrameCycle = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:117

---

#### RecordingTime { #recordingtime }

```cpp
double RecordingTime = 0.0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:118

---

#### WorldId { #worldid }

```cpp
uint64 WorldId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:119

---

#### PlayerControllerId { #playercontrollerid }

```cpp
uint64 PlayerControllerId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:120

---

#### PawnId { #pawnid }

```cpp
uint64 PawnId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:121

---

#### PlayerCameraManagerId { #playercameramanagerid }

```cpp
uint64 PlayerCameraManagerId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:122

---

#### ViewTargetActorId { #viewtargetactorid }

```cpp
uint64 ViewTargetActorId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:123

---

#### CameraComponentId { #cameracomponentid }

```cpp
uint64 CameraComponentId = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:124

---

#### SourceKind { #sourcekind }

```cpp
EComposableCameraTraceSourceKind SourceKind = EComposableCameraTraceSourceKind::Unknown
```

Type: [`EComposableCameraTraceSourceKind`](../enumerations/Enumerations.md#ecomposablecameratracesourcekind)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:125

---

#### RenderedPose { #renderedpose }

```cpp
FComposableCameraTracePose RenderedPose
```

Type: [`FComposableCameraTracePose`](FComposableCameraTracePose.md#fcomposablecameratracepose)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:126
