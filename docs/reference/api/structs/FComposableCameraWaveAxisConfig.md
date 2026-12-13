
# FComposableCameraWaveAxisConfig { #fcomposablecamerawaveaxisconfig }

```cpp
#include <ComposableCameraNoise.h>
```

```cpp
struct FComposableCameraWaveAxisConfig
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:79

Authored per-axis configuration for periodic harmonic wave camera shakes.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bEnabled`](#benabled-1)  |  |
| `float` | [`Amplitude`](#amplitude)  | Peak amplitude for this axis (cm for location, degrees for rotation/FOV). |
| `float` | [`Frequency`](#frequency-1)  | Oscillation frequency in cycles per second (Hz). |
| [`EComposableCameraWaveInitialPhase`](../enumerations/Enumerations.md#ecomposablecamerawaveinitialphase) | [`InitialPhase`](#initialphase)  |  |
| `float` | [`PhaseOffsetDegrees`](#phaseoffsetdegrees)  | Phase offset in degrees added when InitialPhase != Random (or explicitly authored). |

---

#### bEnabled { #benabled-1 }

```cpp
bool bEnabled = false
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:84

---

#### Amplitude { #amplitude }

```cpp
float Amplitude = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:88

Peak amplitude for this axis (cm for location, degrees for rotation/FOV).

---

#### Frequency { #frequency-1 }

```cpp
float Frequency = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:92

Oscillation frequency in cycles per second (Hz).

---

#### InitialPhase { #initialphase }

```cpp
EComposableCameraWaveInitialPhase InitialPhase = EComposableCameraWaveInitialPhase::Zero
```

Type: [`EComposableCameraWaveInitialPhase`](../enumerations/Enumerations.md#ecomposablecamerawaveinitialphase)

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:95

---

#### PhaseOffsetDegrees { #phaseoffsetdegrees }

```cpp
float PhaseOffsetDegrees = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:99

Phase offset in degrees added when InitialPhase != Random (or explicitly authored).
