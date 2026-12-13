
# FPerlinNoise1D { #fperlinnoise1d }

```cpp
#include <ComposableCameraNoise.h>
```

```cpp
struct FPerlinNoise1D
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:113

Zero-allocation, Arena-embeddable multi-octave 1D smooth value/Perlin noise generator.

* Supports up to 4 octaves with configurable Lacunarity and Persistence.
* Preserves relative interval phase on dynamic SetFrequency() changes so driving frequency from live gameplay pins (vehicle speed, stamina, sprint ratio) never causes position pops.
* Supports both deterministic SplitMix32 lattice hashing (reproducible across Sequencer scrubs and unit tests) and local PCG-seeded runtime randomness (zero global RNG lock/state).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Initialize`](#initialize-8)  |  |
| `void` | [`UpdateParameters`](#updateparameters)  | Update tuning parameters mid-flight while preserving per-octave interval phase continuity. |
| `float` | [`GenerateNormalized`](#generatenormalized)  | Advance by DeltaTime and return a normalized multi-octave sample in approximately [-1, 1]. |

---

#### Initialize { #initialize-8 }

```cpp
void Initialize(float InBaseFrequency, int32 InNumOctaves, float InLacunarity, float InPersistence, uint32 InSeed, bool bInDeterministic)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:118

---

#### UpdateParameters { #updateparameters }

```cpp
void UpdateParameters(float InBaseFrequency, int32 InNumOctaves, float InLacunarity, float InPersistence)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:127

Update tuning parameters mid-flight while preserving per-octave interval phase continuity.

---

#### GenerateNormalized { #generatenormalized }

```cpp
float GenerateNormalized(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:134

Advance by DeltaTime and return a normalized multi-octave sample in approximately [-1, 1].

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`MaxOctaves`](#maxoctaves) `static` `constexpr` |  |

---

#### MaxOctaves { #maxoctaves }

`static` `constexpr`

```cpp
int32 MaxOctaves = 4
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:116

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOctaveState` | [`Octaves`](#octaves-1)  |  |
| `float` | [`BaseFrequency`](#basefrequency)  |  |
| `float` | [`Lacunarity`](#lacunarity-1)  |  |
| `float` | [`Persistence`](#persistence-1)  |  |
| `int32` | [`NumOctaves`](#numoctaves)  |  |
| `uint32` | [`BaseSeed`](#baseseed)  |  |
| `uint32` | [`RngState`](#rngstate)  |  |
| `bool` | [`bDeterministic`](#bdeterministic)  |  |
| `bool` | [`bInitialized`](#binitialized)  |  |

---

#### Octaves { #octaves-1 }

```cpp
FOctaveState Octaves[MaxOctaves]
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:148

---

#### BaseFrequency { #basefrequency }

```cpp
float BaseFrequency = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:149

---

#### Lacunarity { #lacunarity-1 }

```cpp
float Lacunarity = 2.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:150

---

#### Persistence { #persistence-1 }

```cpp
float Persistence = 0.5f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:151

---

#### NumOctaves { #numoctaves }

```cpp
int32 NumOctaves = 1
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:152

---

#### BaseSeed { #baseseed }

```cpp
uint32 BaseSeed = 0u
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:153

---

#### RngState { #rngstate }

```cpp
uint32 RngState = 0x853C49E6u
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:154

---

#### bDeterministic { #bdeterministic }

```cpp
bool bDeterministic = false
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:155

---

#### bInitialized { #binitialized }

```cpp
bool bInitialized = false
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:156

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`SampleEndpoint`](#sampleendpoint)  |  |

---

#### SampleEndpoint { #sampleendpoint }

```cpp
float SampleEndpoint(int32 OctaveIndex, uint32 LatticeIndex)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:146
