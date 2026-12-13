
# Noise { #noise }

### Classes

| Name | Description |
|------|-------------|
| [`FPerlinNoise1D`](../structs/FPerlinNoise1D.md#fperlinnoise1d) | Zero-allocation, Arena-embeddable multi-octave 1D smooth value/Perlin noise generator. |
| [`FWaveOscillator1D`](../structs/FWaveOscillator1D.md#fwaveoscillator1d) | Zero-allocation, Arena-embeddable 1D periodic waveform oscillator with phase-continuous frequency modulation. |

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`ResolveExternalAmplitudeScale`](#resolveexternalamplitudescale)  | Resolve external amplitude multiplier from an owning [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) (returns 1.0f when standalone). |
| `void` | [`ApplySpatialOffsetToPose`](#applyspatialoffsettopose)  | Apply location (cm), rotation (deg), and optional FOV (deg) offsets onto InOutPose in the requested PlaySpace, honoring any external PlaySpace override pushed onto OwningEvaluator (e.g. bOrientTowardsEpicenter world shakes). |

---

#### ResolveExternalAmplitudeScale { #resolveexternalamplitudescale }

```cpp
float ResolveExternalAmplitudeScale(const FComposableCameraEvaluator * OwningEvaluator)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:184

Resolve external amplitude multiplier from an owning [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) (returns 1.0f when standalone).

---

#### ApplySpatialOffsetToPose { #applyspatialoffsettopose }

```cpp
void ApplySpatialOffsetToPose(FComposableCameraPose & InOutPose, const FVector & LocationOffset, const FRotator & RotationOffset, float FOVOffset, bool bApplyFOV, EComposableCameraNoisePlaySpace PlaySpace, const FRotator & UserPlaySpaceRotation, const FComposableCameraEvaluator * OwningEvaluator)
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraNoise.h:190

Apply location (cm), rotation (deg), and optional FOV (deg) offsets onto InOutPose in the requested PlaySpace, honoring any external PlaySpace override pushed onto OwningEvaluator (e.g. bOrientTowardsEpicenter world shakes).
