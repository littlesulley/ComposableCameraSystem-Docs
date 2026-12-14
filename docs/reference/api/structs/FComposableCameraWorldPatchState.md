
# FComposableCameraWorldPatchState { #fcomposablecameraworldpatchstate }

```cpp
#include "Patches/ComposableCameraPatchInstance.h"
```

```cpp
struct FComposableCameraWorldPatchState
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:17

Per-listener state of one emission. Scale and the envelope stay independent of distance. Each global pass measures attenuation from the input camera position to the fixed [epicenter](../../../user-guide/camera-patches.md#world-shakes).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Epicenter`](#epicenter)  |  |
| `float` | [`InnerRadius`](#innerradius)  |  |
| `float` | [`OuterRadius`](#outerradius)  |  |
| `float` | [`Falloff`](#falloff)  |  |
| `bool` | [`bOrientTowardsEpicenter`](#borienttowardsepicenter)  |  |
| `float` | [`Attenuation`](#attenuation)  |  |

---

#### Epicenter { #epicenter }

```cpp
FVector Epicenter = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:19

---

#### InnerRadius { #innerradius }

```cpp
float InnerRadius = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:20

---

#### OuterRadius { #outerradius }

```cpp
float OuterRadius = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:21

---

#### Falloff { #falloff }

```cpp
float Falloff = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:22

---

#### bOrientTowardsEpicenter { #borienttowardsepicenter }

```cpp
bool bOrientTowardsEpicenter = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:23

---

#### Attenuation { #attenuation }

```cpp
float Attenuation = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchInstance.h:24
