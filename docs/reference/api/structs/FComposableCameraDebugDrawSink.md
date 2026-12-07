
# FComposableCameraDebugDrawSink { #fcomposablecameradebugdrawsink }

```cpp
#include <ComposableCameraDebugDrawSink.h>
```

```cpp
class FComposableCameraDebugDrawSink
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:10

> **Subclassed by:** [`FComposableCameraLiveDebugDrawSink`](FComposableCameraLiveDebugDrawSink.md#fcomposablecameralivedebugdrawsink), [`FComposableCameraPrimitiveCaptureSink`](FComposableCameraPrimitiveCaptureSink.md#fcomposablecameraprimitivecapturesink)

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`~FComposableCameraDebugDrawSink`](#fcomposablecameradebugdrawsink-1) `virtual` | Defaulted destructor. |
| `bool` | [`ShouldForceDrawAllNodeGizmos`](#shouldforcedrawallnodegizmos) `virtual` `const` `inline` |  |
| `bool` | [`ShouldForceDrawAllTransitionGizmos`](#shouldforcedrawalltransitiongizmos) `virtual` `const` `inline` |  |
| `void` | [`DrawLine`](#drawline) `virtual` |  |
| `void` | [`DrawPoint`](#drawpoint) `virtual` |  |
| `void` | [`DrawSphere`](#drawsphere) `virtual` |  |
| `void` | [`DrawBox`](#drawbox) `virtual` |  |
| `void` | [`DrawPlane`](#drawplane) `virtual` |  |
| `void` | [`DrawCameraFrustum`](#drawcamerafrustum) `virtual` |  |

---

#### ~FComposableCameraDebugDrawSink { #fcomposablecameradebugdrawsink-1 }

`virtual`

```cpp
virtual ~FComposableCameraDebugDrawSink() = default
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:13

Defaulted destructor.

---

#### ShouldForceDrawAllNodeGizmos { #shouldforcedrawallnodegizmos }

`virtual` `const` `inline`

```cpp
virtual inline bool ShouldForceDrawAllNodeGizmos() const
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:15

##### Reimplemented by

- [`FComposableCameraPrimitiveCaptureSink::ShouldForceDrawAllNodeGizmos`](FComposableCameraPrimitiveCaptureSink.md#shouldforcedrawallnodegizmos-1)

---

#### ShouldForceDrawAllTransitionGizmos { #shouldforcedrawalltransitiongizmos }

`virtual` `const` `inline`

```cpp
virtual inline bool ShouldForceDrawAllTransitionGizmos() const
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:16

##### Reimplemented by

- [`FComposableCameraPrimitiveCaptureSink::ShouldForceDrawAllTransitionGizmos`](FComposableCameraPrimitiveCaptureSink.md#shouldforcedrawalltransitiongizmos-1)

---

#### DrawLine { #drawline }

`virtual`

```cpp
virtual void DrawLine(const FVector & Start, const FVector & End, const FColor & Color, float Thickness, uint8 DepthPriority)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:18

##### Reimplemented by

- [`FComposableCameraLiveDebugDrawSink::DrawLine`](FComposableCameraLiveDebugDrawSink.md#drawline-1)
- [`FComposableCameraPrimitiveCaptureSink::DrawLine`](FComposableCameraPrimitiveCaptureSink.md#drawline-2)

---

#### DrawPoint { #drawpoint }

`virtual`

```cpp
virtual void DrawPoint(const FVector & Location, const FColor & Color, float Size, uint8 DepthPriority)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:25

##### Reimplemented by

- [`FComposableCameraLiveDebugDrawSink::DrawPoint`](FComposableCameraLiveDebugDrawSink.md#drawpoint-1)
- [`FComposableCameraPrimitiveCaptureSink::DrawPoint`](FComposableCameraPrimitiveCaptureSink.md#drawpoint-2)

---

#### DrawSphere { #drawsphere }

`virtual`

```cpp
virtual void DrawSphere(const FVector & Center, float Radius, const FColor & Color, uint8 Alpha, uint8 DepthPriority, bool bSolid, int32 Segments = 12, float Thickness = 0.0f, const TCHAR * Label = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:31

##### Reimplemented by

- [`FComposableCameraLiveDebugDrawSink::DrawSphere`](FComposableCameraLiveDebugDrawSink.md#drawsphere-1)
- [`FComposableCameraPrimitiveCaptureSink::DrawSphere`](FComposableCameraPrimitiveCaptureSink.md#drawsphere-2)

---

#### DrawBox { #drawbox }

`virtual`

```cpp
virtual void DrawBox(const FVector & Center, const FVector & Extent, const FQuat & Rotation, const FColor & Color, uint8 DepthPriority, float Thickness = 0.0f)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:42

##### Reimplemented by

- [`FComposableCameraLiveDebugDrawSink::DrawBox`](FComposableCameraLiveDebugDrawSink.md#drawbox-1)
- [`FComposableCameraPrimitiveCaptureSink::DrawBox`](FComposableCameraPrimitiveCaptureSink.md#drawbox-2)

---

#### DrawPlane { #drawplane }

`virtual`

```cpp
virtual void DrawPlane(const FVector & Center, const FVector & Normal, const FVector2D & Extents, const FColor & Color, uint8 DepthPriority)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:50

##### Reimplemented by

- [`FComposableCameraLiveDebugDrawSink::DrawPlane`](FComposableCameraLiveDebugDrawSink.md#drawplane-1)
- [`FComposableCameraPrimitiveCaptureSink::DrawPlane`](FComposableCameraPrimitiveCaptureSink.md#drawplane-2)

---

#### DrawCameraFrustum { #drawcamerafrustum }

`virtual`

```cpp
virtual void DrawCameraFrustum(const FComposableCameraTracePose & Pose, const FColor & Color, uint8 DepthPriority, float Scale = 1.0f)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:57

##### Reimplemented by

- [`FComposableCameraLiveDebugDrawSink::DrawCameraFrustum`](FComposableCameraLiveDebugDrawSink.md#drawcamerafrustum-1)
- [`FComposableCameraPrimitiveCaptureSink::DrawCameraFrustum`](FComposableCameraPrimitiveCaptureSink.md#drawcamerafrustum-2)
