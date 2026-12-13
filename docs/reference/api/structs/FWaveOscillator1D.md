
# FWaveOscillator1D { #fwaveoscillator1d }

```cpp
#include <ComposableCameraNoise.h>
```

```cpp
struct FWaveOscillator1D
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:162

Zero-allocation, Arena-embeddable 1D periodic waveform oscillator with phase-continuous frequency modulation.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Initialize`](#initialize-9)  |  |
| `float` | [`AdvanceNormalized`](#advancenormalized)  | Advance phase by 2*PI * Frequency * DeltaTime and evaluate Waveform in [-1, 1]. |

---

#### Initialize { #initialize-9 }

```cpp
void Initialize(EComposableCameraWaveInitialPhase PhaseMode, float PhaseOffsetDegrees, uint32 InSeed, bool bDeterministic)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:165

---

#### AdvanceNormalized { #advancenormalized }

```cpp
float AdvanceNormalized(float DeltaTime, float Frequency, EComposableCameraNoiseWaveform Waveform)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:172

Advance phase by 2*PI * Frequency * DeltaTime and evaluate Waveform in [-1, 1].

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`PhaseRadians`](#phaseradians)  |  |

---

#### PhaseRadians { #phaseradians }

```cpp
double PhaseRadians = 0.0
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:178
