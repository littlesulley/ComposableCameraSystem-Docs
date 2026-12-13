
# FComposableCameraPerlinAxisConfig { #fcomposablecameraperlinaxisconfig }

```cpp
#include <ComposableCameraNoise.h>
```

```cpp
struct FComposableCameraPerlinAxisConfig
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:59

Authored per-axis configuration for multi-octave Perlin camera noise.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bEnabled`](#benabled-3)  |  |
| `float` | [`Amplitude`](#amplitude-1)  | Peak amplitude for this axis (cm for location, degrees for rotation/FOV). |
| `float` | [`Frequency`](#frequency-2)  | Base frequency in cycles per second (Hz). |

---

#### bEnabled { #benabled-3 }

```cpp
bool bEnabled = false
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:64

---

#### Amplitude { #amplitude-1 }

```cpp
float Amplitude = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:68

Peak amplitude for this axis (cm for location, degrees for rotation/FOV).

---

#### Frequency { #frequency-2 }

```cpp
float Frequency = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:72

Base frequency in cycles per second (Hz).
