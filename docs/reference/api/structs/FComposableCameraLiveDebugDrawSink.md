
# FComposableCameraLiveDebugDrawSink { #fcomposablecameralivedebugdrawsink }

```cpp
#include <ComposableCameraDebugDrawSink.h>
```

```cpp
class FComposableCameraLiveDebugDrawSink
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:64

> **Inherits:** [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink)

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`FComposableCameraLiveDebugDrawSink`](#fcomposablecameralivedebugdrawsink-1) | `function` | Declared here |
| [`DrawLine`](#drawline-1) | `function` | Declared here |
| [`DrawPoint`](#drawpoint-1) | `function` | Declared here |
| [`DrawSphere`](#drawsphere-1) | `function` | Declared here |
| [`DrawBox`](#drawbox-1) | `function` | Declared here |
| [`DrawPlane`](#drawplane-1) | `function` | Declared here |
| [`DrawCameraFrustum`](#drawcamerafrustum-1) | `function` | Declared here |
| [`World`](#world) | `variable` | Declared here |
| [`~FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink-1) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`ShouldForceDrawAllNodeGizmos`](FComposableCameraDebugDrawSink.md#shouldforcedrawallnodegizmos) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`ShouldForceDrawAllTransitionGizmos`](FComposableCameraDebugDrawSink.md#shouldforcedrawalltransitiongizmos) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`DrawLine`](FComposableCameraDebugDrawSink.md#drawline) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`DrawPoint`](FComposableCameraDebugDrawSink.md#drawpoint) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`DrawSphere`](FComposableCameraDebugDrawSink.md#drawsphere) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`DrawBox`](FComposableCameraDebugDrawSink.md#drawbox) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`DrawPlane`](FComposableCameraDebugDrawSink.md#drawplane) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |
| [`DrawCameraFrustum`](FComposableCameraDebugDrawSink.md#drawcamerafrustum) | `function` | Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink) |

### Inherited from [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`~FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink-1) `virtual` | Defaulted destructor. |
| `function` | [`ShouldForceDrawAllNodeGizmos`](FComposableCameraDebugDrawSink.md#shouldforcedrawallnodegizmos) `virtual` `const` `inline` |  |
| `function` | [`ShouldForceDrawAllTransitionGizmos`](FComposableCameraDebugDrawSink.md#shouldforcedrawalltransitiongizmos) `virtual` `const` `inline` |  |
| `function` | [`DrawLine`](FComposableCameraDebugDrawSink.md#drawline) `virtual` |  |
| `function` | [`DrawPoint`](FComposableCameraDebugDrawSink.md#drawpoint) `virtual` |  |
| `function` | [`DrawSphere`](FComposableCameraDebugDrawSink.md#drawsphere) `virtual` |  |
| `function` | [`DrawBox`](FComposableCameraDebugDrawSink.md#drawbox) `virtual` |  |
| `function` | [`DrawPlane`](FComposableCameraDebugDrawSink.md#drawplane) `virtual` |  |
| `function` | [`DrawCameraFrustum`](FComposableCameraDebugDrawSink.md#drawcamerafrustum) `virtual` |  |

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraLiveDebugDrawSink`](#fcomposablecameralivedebugdrawsink-1) `explicit` |  |
| `void` | [`DrawLine`](#drawline-1) `virtual` `override` |  |
| `void` | [`DrawPoint`](#drawpoint-1) `virtual` `override` |  |
| `void` | [`DrawSphere`](#drawsphere-1) `virtual` `override` |  |
| `void` | [`DrawBox`](#drawbox-1) `virtual` `override` |  |
| `void` | [`DrawPlane`](#drawplane-1) `virtual` `override` |  |
| `void` | [`DrawCameraFrustum`](#drawcamerafrustum-1) `virtual` `override` |  |

---

#### FComposableCameraLiveDebugDrawSink { #fcomposablecameralivedebugdrawsink-1 }

`explicit`

```cpp
explicit FComposableCameraLiveDebugDrawSink(UWorld * InWorld)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:67

---

#### DrawLine { #drawline-1 }

`virtual` `override`

```cpp
virtual void DrawLine(const FVector & Start, const FVector & End, const FColor & Color, float Thickness, uint8 DepthPriority) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:69

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawLine`](FComposableCameraDebugDrawSink.md#drawline)

---

#### DrawPoint { #drawpoint-1 }

`virtual` `override`

```cpp
virtual void DrawPoint(const FVector & Location, const FColor & Color, float Size, uint8 DepthPriority) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:76

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawPoint`](FComposableCameraDebugDrawSink.md#drawpoint)

---

#### DrawSphere { #drawsphere-1 }

`virtual` `override`

```cpp
virtual void DrawSphere(const FVector & Center, float Radius, const FColor & Color, uint8 Alpha, uint8 DepthPriority, bool bSolid, int32 Segments = 12, float Thickness = 0.0f, const TCHAR * Label = nullptr) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:82

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawSphere`](FComposableCameraDebugDrawSink.md#drawsphere)

---

#### DrawBox { #drawbox-1 }

`virtual` `override`

```cpp
virtual void DrawBox(const FVector & Center, const FVector & Extent, const FQuat & Rotation, const FColor & Color, uint8 DepthPriority, float Thickness = 0.0f) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:93

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawBox`](FComposableCameraDebugDrawSink.md#drawbox)

---

#### DrawPlane { #drawplane-1 }

`virtual` `override`

```cpp
virtual void DrawPlane(const FVector & Center, const FVector & Normal, const FVector2D & Extents, const FColor & Color, uint8 DepthPriority) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:101

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawPlane`](FComposableCameraDebugDrawSink.md#drawplane)

---

#### DrawCameraFrustum { #drawcamerafrustum-1 }

`virtual` `override`

```cpp
virtual void DrawCameraFrustum(const FComposableCameraTracePose & Pose, const FColor & Color, uint8 DepthPriority, float Scale) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:108

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawCameraFrustum`](FComposableCameraDebugDrawSink.md#drawcamerafrustum)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `UWorld *` | [`World`](#world)  |  |

---

#### World { #world }

```cpp
UWorld * World = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:115
