
# FComposableCameraPatchSnapshot { #fcomposablecamerapatchsnapshot }

```cpp
#include <ComposableCameraDebugPanelData.h>
```

```cpp
struct FComposableCameraPatchSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:139

One active Camera Patch surfaced for the Debug Panel / dump commands. The PCM collects the active director, global manager and same-world Sequencer overlays into one list. Each instance keeps its own row and source label.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FString` | [`AssetName`](#assetname)  | Patch asset display name; "(missing)" if the weak ptr resolved null. |
| `int32` | [`LayerIndex`](#layerindex-1)  | Effective layer index (resolved from asset default + AddPatch override). |
| `int8` | [`Phase`](#phase-1)  | Lifecycle phase (0 = Entering, 1 = Active, 2 = Exiting, 3 = Expired). Stored as int8 to keep the snapshot decoupled from the runtime enum. For Sequencer-source entries this is always Active (1) since the envelope is stateless and alpha alone carries phase semantics. |
| `float` | [`Alpha`](#alpha-1)  | Envelope before scale and spatial attenuation. |
| `TOptional< float >` | [`WorldAttenuation`](#worldattenuation)  | Latest distance factor for a world patch, including zero while out of range. |
| `float` | [`ElapsedInPhase`](#elapsedinphase-1)  | Time spent in the current Phase (resets on every transition). 0 for Sequencer-source entries (no stateful phase tracking). |
| `float` | [`ElapsedTimeActive`](#elapsedtimeactive-1)  | Time spent in Active phase total (drives the Duration channel). 0 for Sequencer-source entries. |
| `float` | [`EnterDuration`](#enterduration-1)  | Authored EnterDuration / ExitDuration (in seconds) for ramp progress display. |
| `float` | [`ExitDuration`](#exitduration-1)  |  |
| `float` | [`Duration`](#duration-6)  | Active-phase Duration cap (0 if Duration channel is not enabled). For Sequencer-source entries this is the section's range converted to seconds. |
| `uint8` | [`ExpirationType`](#expirationtype-2)  | Bitmask of [EComposableCameraPatchExpirationType](../enumerations/Enumerations.md#ecomposablecamerapatchexpirationtype). What channels can fire. For Sequencer-source entries this is always 0 (section's TrueRange is the lifetime; no per-channel expiration semantics). |
| `bool` | [`bExpireOnCameraChange`](#bexpireoncamerachange-1)  | Auxiliary "expire when running camera changes" flag. False for Sequencer-source entries. |
| [`EComposableCameraPatchSource`](../enumerations/Enumerations.md#ecomposablecamerapatchsource) | [`Source`](#source)  | Identifies the owning scope even when several scopes play the same asset. |
| `FString` | [`HostActorName`](#hostactorname)  | The bound Level Sequence Actor name shown alongside a Sequencer overlay. Empty for context and global patches. |

---

#### AssetName { #assetname }

```cpp
FString AssetName
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:142

Patch asset display name; "(missing)" if the weak ptr resolved null.

---

#### LayerIndex { #layerindex-1 }

```cpp
int32 LayerIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:145

Effective layer index (resolved from asset default + AddPatch override).

---

#### Phase { #phase-1 }

```cpp
int8 Phase = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:151

Lifecycle phase (0 = Entering, 1 = Active, 2 = Exiting, 3 = Expired). Stored as int8 to keep the snapshot decoupled from the runtime enum. For Sequencer-source entries this is always Active (1) since the envelope is stateless and alpha alone carries phase semantics.

---

#### Alpha { #alpha-1 }

```cpp
float Alpha = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:154

Envelope before scale and spatial attenuation.

---

#### WorldAttenuation { #worldattenuation }

```cpp
TOptional< float > WorldAttenuation
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:157

Latest distance factor for a world patch, including zero while out of range.

---

#### ElapsedInPhase { #elapsedinphase-1 }

```cpp
float ElapsedInPhase = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:161

Time spent in the current Phase (resets on every transition). 0 for Sequencer-source entries (no stateful phase tracking).

---

#### ElapsedTimeActive { #elapsedtimeactive-1 }

```cpp
float ElapsedTimeActive = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:165

Time spent in Active phase total (drives the Duration channel). 0 for Sequencer-source entries.

---

#### EnterDuration { #enterduration-1 }

```cpp
float EnterDuration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:168

Authored EnterDuration / ExitDuration (in seconds) for ramp progress display.

---

#### ExitDuration { #exitduration-1 }

```cpp
float ExitDuration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:169

---

#### Duration { #duration-6 }

```cpp
float Duration = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:173

Active-phase Duration cap (0 if Duration channel is not enabled). For Sequencer-source entries this is the section's range converted to seconds.

---

#### ExpirationType { #expirationtype-2 }

```cpp
uint8 ExpirationType = 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:178

Bitmask of [EComposableCameraPatchExpirationType](../enumerations/Enumerations.md#ecomposablecamerapatchexpirationtype). What channels can fire. For Sequencer-source entries this is always 0 (section's TrueRange is the lifetime; no per-channel expiration semantics).

---

#### bExpireOnCameraChange { #bexpireoncamerachange-1 }

```cpp
bool bExpireOnCameraChange = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:182

Auxiliary "expire when running camera changes" flag. False for Sequencer-source entries.

---

#### Source { #source }

```cpp
EComposableCameraPatchSource Source = EComposableCameraPatchSource::BlueprintLibrary
```

Type: [`EComposableCameraPatchSource`](../enumerations/Enumerations.md#ecomposablecamerapatchsource)

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:185

Identifies the owning scope even when several scopes play the same asset.

---

#### HostActorName { #hostactorname }

```cpp
FString HostActorName
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraDebugPanelData.h:189

The bound Level Sequence Actor name shown alongside a Sequencer overlay. Empty for context and global patches.
