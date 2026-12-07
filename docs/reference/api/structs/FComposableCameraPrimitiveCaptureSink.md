
# FComposableCameraPrimitiveCaptureSink { #fcomposablecameraprimitivecapturesink }

```cpp
#include <ComposableCameraDebugDrawSink.h>
```

```cpp
class FComposableCameraPrimitiveCaptureSink
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:118

> **Inherits:** [`FComposableCameraDebugDrawSink`](FComposableCameraDebugDrawSink.md#fcomposablecameradebugdrawsink)

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`FComposableCameraPrimitiveCaptureSink`](#fcomposablecameraprimitivecapturesink-1) | `function` | Declared here |
| [`ShouldForceDrawAllNodeGizmos`](#shouldforcedrawallnodegizmos-1) | `function` | Declared here |
| [`ShouldForceDrawAllTransitionGizmos`](#shouldforcedrawalltransitiongizmos-1) | `function` | Declared here |
| [`DrawLine`](#drawline-2) | `function` | Declared here |
| [`DrawPoint`](#drawpoint-2) | `function` | Declared here |
| [`DrawSphere`](#drawsphere-2) | `function` | Declared here |
| [`DrawBox`](#drawbox-2) | `function` | Declared here |
| [`DrawPlane`](#drawplane-2) | `function` | Declared here |
| [`DrawCameraFrustum`](#drawcamerafrustum-2) | `function` | Declared here |
| [`Primitives`](#primitives) | `variable` | Declared here |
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
|  | [`FComposableCameraPrimitiveCaptureSink`](#fcomposablecameraprimitivecapturesink-1) `explicit` |  |
| `bool` | [`ShouldForceDrawAllNodeGizmos`](#shouldforcedrawallnodegizmos-1) `virtual` `const` `inline` `override` |  |
| `bool` | [`ShouldForceDrawAllTransitionGizmos`](#shouldforcedrawalltransitiongizmos-1) `virtual` `const` `inline` `override` |  |
| `void` | [`DrawLine`](#drawline-2) `virtual` `override` |  |
| `void` | [`DrawPoint`](#drawpoint-2) `virtual` `override` |  |
| `void` | [`DrawSphere`](#drawsphere-2) `virtual` `override` |  |
| `void` | [`DrawBox`](#drawbox-2) `virtual` `override` |  |
| `void` | [`DrawPlane`](#drawplane-2) `virtual` `override` |  |
| `void` | [`DrawCameraFrustum`](#drawcamerafrustum-2) `virtual` `override` |  |

---

#### FComposableCameraPrimitiveCaptureSink { #fcomposablecameraprimitivecapturesink-1 }

`explicit`

```cpp
explicit FComposableCameraPrimitiveCaptureSink(TArray< FComposableCameraDebugPrimitive > & InPrimitives)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:121

---

#### ShouldForceDrawAllNodeGizmos { #shouldforcedrawallnodegizmos-1 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool ShouldForceDrawAllNodeGizmos() const override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:123

##### Reimplements

- [`FComposableCameraDebugDrawSink::ShouldForceDrawAllNodeGizmos`](FComposableCameraDebugDrawSink.md#shouldforcedrawallnodegizmos)

---

#### ShouldForceDrawAllTransitionGizmos { #shouldforcedrawalltransitiongizmos-1 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool ShouldForceDrawAllTransitionGizmos() const override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:124

##### Reimplements

- [`FComposableCameraDebugDrawSink::ShouldForceDrawAllTransitionGizmos`](FComposableCameraDebugDrawSink.md#shouldforcedrawalltransitiongizmos)

---

#### DrawLine { #drawline-2 }

`virtual` `override`

```cpp
virtual void DrawLine(const FVector & Start, const FVector & End, const FColor & Color, float Thickness, uint8 DepthPriority) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:126

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawLine`](FComposableCameraDebugDrawSink.md#drawline)

---

#### DrawPoint { #drawpoint-2 }

`virtual` `override`

```cpp
virtual void DrawPoint(const FVector & Location, const FColor & Color, float Size, uint8 DepthPriority) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:133

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawPoint`](FComposableCameraDebugDrawSink.md#drawpoint)

---

#### DrawSphere { #drawsphere-2 }

`virtual` `override`

```cpp
virtual void DrawSphere(const FVector & Center, float Radius, const FColor & Color, uint8 Alpha, uint8 DepthPriority, bool bSolid, int32 Segments = 12, float Thickness = 0.0f, const TCHAR * Label = nullptr) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:139

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawSphere`](FComposableCameraDebugDrawSink.md#drawsphere)

---

#### DrawBox { #drawbox-2 }

`virtual` `override`

```cpp
virtual void DrawBox(const FVector & Center, const FVector & Extent, const FQuat & Rotation, const FColor & Color, uint8 DepthPriority, float Thickness = 0.0f) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:150

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawBox`](FComposableCameraDebugDrawSink.md#drawbox)

---

#### DrawPlane { #drawplane-2 }

`virtual` `override`

```cpp
virtual void DrawPlane(const FVector & Center, const FVector & Normal, const FVector2D & Extents, const FColor & Color, uint8 DepthPriority) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:158

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawPlane`](FComposableCameraDebugDrawSink.md#drawplane)

---

#### DrawCameraFrustum { #drawcamerafrustum-2 }

`virtual` `override`

```cpp
virtual void DrawCameraFrustum(const FComposableCameraTracePose & Pose, const FColor & Color, uint8 DepthPriority, float Scale) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:165

##### Reimplements

- [`FComposableCameraDebugDrawSink::DrawCameraFrustum`](FComposableCameraDebugDrawSink.md#drawcamerafrustum)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraDebugPrimitive`](FComposableCameraDebugPrimitive.md#fcomposablecameradebugprimitive) > & | [`Primitives`](#primitives)  |  |

---

#### Primitives { #primitives }

```cpp
TArray< FComposableCameraDebugPrimitive > & Primitives
```

Type: TArray< [`FComposableCameraDebugPrimitive`](FComposableCameraDebugPrimitive.md#fcomposablecameradebugprimitive) > &

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugDrawSink.h:172
