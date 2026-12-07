
# FTransitionDebugSnapshot { #ftransitiondebugsnapshot }

```cpp
#include <ComposableCameraTransitionBase.h>
```

```cpp
struct FTransitionDebugSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:182

Per-frame pose snapshot captured for debug visualization.

Deliberately narrower than [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose). We only keep the fields [`DrawStandardTransitionDebug`](../transitions/UComposableCameraTransitionBase.md#drawstandardtransitiondebug) actually reads (position, rotation, resolved FOV in degrees). Skipping `FPostProcessSettings` matters: that struct embeds `TObjectPtr<UTexture>` / similar UObject references through its color-grading / vignette / bloom sub-structs, and our cache is NOT a UPROPERTY, so those references wouldn't be tracked by the GC. Caching only POD-like fields sidesteps the issue entirely AND shrinks each transition's per-frame debug memory from ~3x sizeof(FPostProcessSettings) to a few dozen bytes.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Position`](#position-1)  |  |
| `FRotator` | [`Rotation`](#rotation-2)  |  |
| `float` | [`FOVDegrees`](#fovdegrees)  |  |

---

#### Position { #position-1 }

```cpp
FVector Position { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:184

---

#### Rotation { #rotation-2 }

```cpp
FRotator Rotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:185

---

#### FOVDegrees { #fovdegrees }

```cpp
float FOVDegrees { 90.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:186

## FTransitionDebugSnapshot { #ftransitiondebugsnapshot }

```cpp
#include <ComposableCameraTransitionBase.h>
```

```cpp
struct FTransitionDebugSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:182

Per-frame pose snapshot captured for debug visualization.

Deliberately narrower than [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose). We only keep the fields [`DrawStandardTransitionDebug`](../transitions/UComposableCameraTransitionBase.md#drawstandardtransitiondebug) actually reads (position, rotation, resolved FOV in degrees). Skipping `FPostProcessSettings` matters: that struct embeds `TObjectPtr<UTexture>` / similar UObject references through its color-grading / vignette / bloom sub-structs, and our cache is NOT a UPROPERTY, so those references wouldn't be tracked by the GC. Caching only POD-like fields sidesteps the issue entirely AND shrinks each transition's per-frame debug memory from ~3x sizeof(FPostProcessSettings) to a few dozen bytes.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Position`](#position-1)  |  |
| `FRotator` | [`Rotation`](#rotation-2)  |  |
| `float` | [`FOVDegrees`](#fovdegrees)  |  |

---

#### Position { #position-1 }

```cpp
FVector Position { FVector::ZeroVector }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:184

---

#### Rotation { #rotation-2 }

```cpp
FRotator Rotation { FRotator::ZeroRotator }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:185

---

#### FOVDegrees { #fovdegrees }

```cpp
float FOVDegrees { 90.f }
```

Defined in Source/ComposableCameraSystem/Public/Transitions/ComposableCameraTransitionBase.h:186
