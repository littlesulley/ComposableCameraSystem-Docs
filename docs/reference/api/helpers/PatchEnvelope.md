
# PatchEnvelope { #patchenvelope }

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`ApplyEase`](#applyease)  | Apply the 5-curve enum ease shape to a normalized time t in [0, 1]. Returns f(t) in [0, 1]. |
| `float` | [`ComputeStatelessAlpha`](#computestatelessalpha)  | Stateless envelope alpha at a given frame, computed purely from time + section bounds + ease parameters. No Phase / ElapsedInPhase / ExitStartAlpha fields, no per-call mutation. |
| `float` | [`ComputeStatelessAlpha`](#computestatelessalpha-1)  |  |

---

#### ApplyEase { #applyease }

```cpp
float ApplyEase(EComposableCameraPatchEase Ease, float t)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchEnvelope.h:23

Apply the 5-curve enum ease shape to a normalized time t in [0, 1]. Returns f(t) in [0, 1].

Pulled out of UComposableCameraPatchManager.cpp's anonymous namespace so the runtime stateful envelope (`AdvancePatchEnvelope` in PatchManager.cpp) and the editor-preview stateless envelope ([`ComputeStatelessAlpha`](#computestatelessalpha) below) agree on the curve shape to a single canonical implementation. Adding a new ease type means editing one switch instead of two.

---

#### ComputeStatelessAlpha { #computestatelessalpha }

```cpp
float ComputeStatelessAlpha(FFrameTime CurrentTime, FFrameNumber SectionStart, FFrameNumber SectionEnd, float EnterDurationSeconds, float ExitDurationSeconds, EComposableCameraPatchEase Ease, FFrameRate TickRate)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchEnvelope.h:61

Stateless envelope alpha at a given frame, computed purely from time + section bounds + ease parameters. No Phase / ElapsedInPhase / ExitStartAlpha fields, no per-call mutation.

Used by the Sequencer **editor preview** path (LS Component's TickComponent applies the result onto its InternalCamera's pose before projecting to the CineCamera). The runtime PIE path keeps the stateful machine on [UComposableCameraPatchInstance](../uobjects-other/UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) because it needs to handle real-time Manual / Condition / OnCameraChange channels. Sequencer editor scrub doesn't have those. Computing alpha as a pure function of time also makes scrub-backwards correct: dragging the playhead to the section's exit window shows the fade-out, no matter how the user got there.

Curve shape: playhead < SectionStart ->0 playhead in [Start, Start + EnterDuration] ->ease(t) // ramp up playhead in [Start + Enter, End - Exit] ->1 playhead in [End - ExitDuration, End] ->1 - ease(t) // ramp down playhead >= SectionEnd ->0

EnterDuration / ExitDuration <=0 short-circuit (no ramp on that side).

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `SectionStart` | `FFrameNumber` | Section's inclusive lower bound. |
| `SectionEnd` | `FFrameNumber` | Section's exclusive upper bound. |
| `EnterDurationSeconds` | `float` | Resolved enter duration (asset default OR overridden by Params; section easing is folded in upstream by the caller). |
| `ExitDurationSeconds` | `float` | Same shape as EnterDurationSeconds. |
| `Ease` | [`EComposableCameraPatchEase`](../enumerations/Enumerations.md#ecomposablecamerapatchease) | Patch asset's authored ease type. |
| `TickRate` | `FFrameRate` | Owning movie scene's tick resolution; used to convert enter/exit seconds ->tick counts for the in-tick-space comparison. |

---

#### ComputeStatelessAlpha { #computestatelessalpha-1 }

```cpp
float ComputeStatelessAlpha(FFrameNumber CurrentFrame, FFrameNumber SectionStart, FFrameNumber SectionEnd, float EnterDurationSeconds, float ExitDurationSeconds, EComposableCameraPatchEase Ease, FFrameRate TickRate)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchEnvelope.h:70
