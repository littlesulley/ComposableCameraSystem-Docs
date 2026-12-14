
# FComposableCameraDebugPrimitive { #fcomposablecameradebugprimitive }

```cpp
#include <ComposableCameraTraceTypes.h>
```

```cpp
struct FComposableCameraDebugPrimitive
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:51

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraDebugPrimitiveKind`](../enumerations/Enumerations.md#ecomposablecameradebugprimitivekind) | [`Kind`](#kind-1)  |  |
| `FVector` | [`A`](#a-4)  |  |
| `FVector` | [`B`](#b-4)  |  |
| `FVector` | [`C`](#c)  |  |
| `FVector` | [`Extent`](#extent)  |  |
| `FRotator` | [`Rotation`](#rotation-3)  |  |
| `FColor` | [`Color`](#color)  |  |
| `float` | [`Radius`](#radius-2)  |  |
| `float` | [`Size`](#size)  |  |
| `float` | [`Thickness`](#thickness)  |  |
| `uint8` | [`Alpha`](#alpha-2)  |  |
| `uint8` | [`DepthPriority`](#depthpriority)  |  |
| `FName` | [`Label`](#label)  |  |

---

#### Kind { #kind-1 }

```cpp
EComposableCameraDebugPrimitiveKind Kind = EComposableCameraDebugPrimitiveKind::Line
```

Type: [`EComposableCameraDebugPrimitiveKind`](../enumerations/Enumerations.md#ecomposablecameradebugprimitivekind)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:53

---

#### A { #a-4 }

```cpp
FVector A = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:54

---

#### B { #b-4 }

```cpp
FVector B = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:55

---

#### C { #c }

```cpp
FVector C = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:56

---

#### Extent { #extent }

```cpp
FVector Extent = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:57

---

#### Rotation { #rotation-3 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:58

---

#### Color { #color }

```cpp
FColor Color = FColor::White
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:59

---

#### Radius { #radius-2 }

```cpp
float Radius = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:60

---

#### Size { #size }

```cpp
float Size = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:61

---

#### Thickness { #thickness }

```cpp
float Thickness = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:62

---

#### Alpha { #alpha-2 }

```cpp
uint8 Alpha = 255
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:63

---

#### DepthPriority { #depthpriority }

```cpp
uint8 DepthPriority = SDPG_World
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:64

---

#### Label { #label }

```cpp
FName Label = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:65

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Serialize`](#serialize-3)  |  |

---

#### Serialize { #serialize-3 }

```cpp
void Serialize(FArchive & Ar, uint8 StreamVersion)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:112

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraDebugPrimitive`](#fcomposablecameradebugprimitive) | [`MakeLine`](#makeline) `static` |  |
| [`FComposableCameraDebugPrimitive`](#fcomposablecameradebugprimitive) | [`MakePoint`](#makepoint) `static` |  |
| [`FComposableCameraDebugPrimitive`](#fcomposablecameradebugprimitive) | [`MakeSphere`](#makesphere) `static` |  |
| [`FComposableCameraDebugPrimitive`](#fcomposablecameradebugprimitive) | [`MakeBox`](#makebox) `static` |  |
| [`FComposableCameraDebugPrimitive`](#fcomposablecameradebugprimitive) | [`MakeCameraFrustum`](#makecamerafrustum) `static` |  |
| [`FComposableCameraDebugPrimitive`](#fcomposablecameradebugprimitive) | [`MakePlane`](#makeplane) `static` |  |

---

#### MakeLine { #makeline }

`static`

```cpp
static FComposableCameraDebugPrimitive MakeLine(const FVector & Start, const FVector & End, const FColor & InColor, float InThickness, uint8 InDepthPriority)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:67

---

#### MakePoint { #makepoint }

`static`

```cpp
static FComposableCameraDebugPrimitive MakePoint(const FVector & Location, const FColor & InColor, float InSize, uint8 InDepthPriority)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:74

---

#### MakeSphere { #makesphere }

`static`

```cpp
static FComposableCameraDebugPrimitive MakeSphere(const FVector & Center, float InRadius, const FColor & InColor, uint8 InAlpha, uint8 InDepthPriority, bool bSolid, int32 InSegments = 12, float InThickness = 0.0f, FName InLabel = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:80

---

#### MakeBox { #makebox }

`static`

```cpp
static FComposableCameraDebugPrimitive MakeBox(const FVector & Center, const FVector & InExtent, const FQuat & InRotation, const FColor & InColor, uint8 InDepthPriority, float InThickness = 0.0f)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:91

---

#### MakeCameraFrustum { #makecamerafrustum }

`static`

```cpp
static FComposableCameraDebugPrimitive MakeCameraFrustum(const FComposableCameraTracePose & Pose, const FColor & InColor, uint8 InDepthPriority, float InScale = 1.0f)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:99

---

#### MakePlane { #makeplane }

`static`

```cpp
static FComposableCameraDebugPrimitive MakePlane(const FVector & Center, const FVector & Normal, const FVector2D & Extents, const FColor & InColor, uint8 InDepthPriority)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:105
