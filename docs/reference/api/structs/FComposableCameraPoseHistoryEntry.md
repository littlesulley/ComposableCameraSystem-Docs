
# FComposableCameraPoseHistoryEntry { #fcomposablecameraposehistoryentry }

```cpp
#include <ComposableCameraPoseHistoryData.h>
```

```cpp
struct FComposableCameraPoseHistoryEntry
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraPoseHistoryData.h:21

One frame's worth of pose snapshot captured by the PCM for the debug panel's "Pose History" sparklines + scrub tooltip.

Deliberately narrower than [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose): we only keep the fields the sparkline rows and tooltip display. Skipping `FPostProcessSettings` matters because it embeds `TObjectPtr<UTexture>` references. And the history ring buffer is NOT a `UPROPERTY`, so any UObject refs it held would escape GC tracking. Same GC-safety pattern as [`UComposableCameraTransitionBase::FTransitionDebugSnapshot`](FTransitionDebugSnapshot.md#ftransitiondebugsnapshot).

~48 bytes per entry x 120-entry capacity = ~6 KB of ring memory per PCM. Negligible.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Position`](#position-3)  | World position at capture. |
| `FRotator` | [`Rotation`](#rotation-5)  | Rotation at capture (Pitch / Yaw / Roll). |
| `float` | [`FOVDegrees`](#fovdegrees-1)  | Resolved FOV in degrees (via [`FComposableCameraPose::GetEffectiveFieldOfView`](FComposableCameraPose.md#geteffectivefieldofview)). |
| `float` | [`GameTime`](#gametime)  | Game-world time in seconds at capture (`UWorld::GetTimeSeconds`). Pauses with the game so the timeline doesn't drift while paused - that's the semantic users expect when scrubbing history. |
| `FName` | [`ContextName`](#contextname-2)  | Active-context name at capture. Used both for the context-switch marker strip (vertical line across sparklines whenever this changes between adjacent entries) and for the hover tooltip. |

---

#### Position { #position-3 }

```cpp
FVector Position = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraPoseHistoryData.h:24

World position at capture.

---

#### Rotation { #rotation-5 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraPoseHistoryData.h:27

Rotation at capture (Pitch / Yaw / Roll).

---

#### FOVDegrees { #fovdegrees-1 }

```cpp
float FOVDegrees = 90.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraPoseHistoryData.h:30

Resolved FOV in degrees (via [`FComposableCameraPose::GetEffectiveFieldOfView`](FComposableCameraPose.md#geteffectivefieldofview)).

---

#### GameTime { #gametime }

```cpp
float GameTime = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraPoseHistoryData.h:34

Game-world time in seconds at capture (`UWorld::GetTimeSeconds`). Pauses with the game so the timeline doesn't drift while paused - that's the semantic users expect when scrubbing history.

---

#### ContextName { #contextname-2 }

```cpp
FName ContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraPoseHistoryData.h:39

Active-context name at capture. Used both for the context-switch marker strip (vertical line across sparklines whenever this changes between adjacent entries) and for the hover tooltip.
