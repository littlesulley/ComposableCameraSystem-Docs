
# FComposableCameraTracePose { #fcomposablecameratracepose }

```cpp
#include <ComposableCameraTraceTypes.h>
```

```cpp
struct FComposableCameraTracePose
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:37

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Location`](#location)  |  |
| `FRotator` | [`Rotation`](#rotation-1)  |  |
| `float` | [`FieldOfView`](#fieldofview-1)  |  |
| `TEnumAsByte< ECameraProjectionMode::Type >` | [`ProjectionMode`](#projectionmode-1)  |  |
| `float` | [`OrthoWidth`](#orthowidth)  |  |
| `float` | [`OrthoNearClipPlane`](#orthonearclipplane-1)  |  |
| `float` | [`OrthoFarClipPlane`](#orthofarclipplane-1)  |  |
| `bool` | [`bConstrainAspectRatio`](#bconstrainaspectratio)  |  |

---

#### Location { #location }

```cpp
FVector Location = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:39

---

#### Rotation { #rotation-1 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:40

---

#### FieldOfView { #fieldofview-1 }

```cpp
float FieldOfView = 90.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:41

---

#### ProjectionMode { #projectionmode-1 }

```cpp
TEnumAsByte< ECameraProjectionMode::Type > ProjectionMode = ECameraProjectionMode::Perspective
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:42

---

#### OrthoWidth { #orthowidth }

```cpp
float OrthoWidth = 512.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:43

---

#### OrthoNearClipPlane { #orthonearclipplane-1 }

```cpp
float OrthoNearClipPlane = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:44

---

#### OrthoFarClipPlane { #orthofarclipplane-1 }

```cpp
float OrthoFarClipPlane = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:45

---

#### bConstrainAspectRatio { #bconstrainaspectratio }

```cpp
bool bConstrainAspectRatio = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:46

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Serialize`](#serialize-1)  |  |

---

#### Serialize { #serialize-1 }

```cpp
void Serialize(FArchive & Ar)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTraceTypes.h:48
