
# UAsyncPlayCutsceneSequence { #uasyncplaycutscenesequence }

```cpp
#include <AsyncPlayCutsceneSequence.h>
```

```cpp
class UAsyncPlayCutsceneSequence
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:43

> **Inherits:** `UBlueprintAsyncActionBase`

Action that plays a level sequence as a CCS cutscene.

This is the high-level entry point for Level Sequence integration. It handles:

1. Pushing a cutscene context (inter-context transition from gameplay).
1. Starting ULevelSequencePlayer playback with user-provided settings.
1. Popping the cutscene context when the LS ends (or is manually stopped). The configured context name must be unused. Cleanup pops only the Director instance acquired by this action, never a later same-name replacement.

Camera cuts within the LS are handled by the engine's CameraCut track, which calls SetViewTarget on the PCM at each section boundary. The PCM's overridden SetViewTarget creates transient proxy cameras for each LS camera actor and activates them in the cutscene context's director with CCS transitions converted from FViewTargetTransitionParams (implicit camera activation).

Blueprint usage: The "Play Cutscene Sequence" K2 node (UK2Node_PlayCutsceneSequence) provides a "Cutscene Action" output pin and an "On Finished" exec pin. Cache the Cutscene Action to call [StopCutsceneSequence()](#stopcutscenesequence) later.

### Friends

| Name | Description |
|------|-------------|
| [`FComposableCameraCutsceneOwnershipTest`](#fcomposablecameracutsceneownershiptest)  |  |

---

#### FComposableCameraCutsceneOwnershipTest { #fcomposablecameracutsceneownershiptest }

```cpp
friend class FComposableCameraCutsceneOwnershipTest
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:82

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnCutsceneSequenceFinished` | [`OnFinished`](#onfinished)  | Fires when the level sequence finishes playing (not fired on infinite loop or manual stop). |

---

#### OnFinished { #onfinished }

```cpp
FOnCutsceneSequenceFinished OnFinished
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:76

Fires when the level sequence finishes playing (not fired on infinite loop or manual stop).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`StopCutsceneSequence`](#stopcutscenesequence)  | Stop the cutscene, pop the cutscene context, and clean up all resources. Triggers an inter-context transition back to gameplay using ExitTransition. |
| `void` | [`Activate`](#activate) `virtual` `override` |  |

---

#### StopCutsceneSequence { #stopcutscenesequence }

```cpp
void StopCutsceneSequence(UComposableCameraTransitionDataAsset * ExitTransition = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:72

Stop the cutscene, pop the cutscene context, and clean up all resources. Triggers an inter-context transition back to gameplay using ExitTransition.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ExitTransition` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition for the context pop back to gameplay. If nullptr, falls back to the resume camera's default enter transition. |

---

#### Activate { #activate }

`virtual` `override`

```cpp
virtual void Activate() override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:79

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`UAsyncPlayCutsceneSequence`](#uasyncplaycutscenesequence) * | [`Create`](#create) `static` | Create the action and register it with the game instance. Does NOT call [Activate()](#activate). The K2 node's ExpandNode handles that after delegate binding. |

---

#### Create { #create }

`static`

```cpp
static UAsyncPlayCutsceneSequence * Create(UObject * WorldContextObject, ULevelSequence * InLevelSequence, FName ContextName, UComposableCameraTransitionDataAsset * InEnterTransition, FMovieSceneSequencePlaybackSettings PlaybackSettings)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:57

Create the action and register it with the game instance. Does NOT call [Activate()](#activate). The K2 node's ExpandNode handles that after delegate binding.

This is a plain C++ static, not a UFUNCTION. The Blueprint entry point is [UComposableCameraBlueprintLibrary::PlayCutsceneSequence](../blueprint/UComposableCameraBlueprintLibrary.md#playcutscenesequence), which the K2 node calls via ExpandNode.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< ULevelSequence >` | [`LevelSequence`](#levelsequence)  |  |
| `TObjectPtr< ULevelSequencePlayer >` | [`SequencePlayer`](#sequenceplayer)  |  |
| `TObjectPtr< ALevelSequenceActor >` | [`SequenceActor`](#sequenceactor)  |  |
| TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`EnterTransition`](#entertransition)  |  |
| TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`CachedPCM`](#cachedpcm)  |  |
| `TWeakObjectPtr< UWorld >` | [`CachedWorld`](#cachedworld)  | Cached from the WorldContextObject in the factory. GetWorld() on the base class is unreliable. |
| TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) > | [`OwnedContextDirector`](#ownedcontextdirector)  | Only this Director instance may be popped by this action. |
| TWeakObjectPtr< class [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) > | [`InitialCamera`](#initialcamera)  |  |
| `bool` | [`bCapturingContext`](#bcapturingcontext)  |  |
| `bool` | [`bCleaningUp`](#bcleaningup)  |  |
| `FName` | [`CutsceneContextName`](#cutscenecontextname)  |  |
| `FMovieSceneSequencePlaybackSettings` | [`CachedPlaybackSettings`](#cachedplaybacksettings)  |  |
| `bool` | [`bIsActive`](#bisactive)  |  |

---

#### LevelSequence { #levelsequence }

```cpp
TObjectPtr< ULevelSequence > LevelSequence
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:96

---

#### SequencePlayer { #sequenceplayer }

```cpp
TObjectPtr< ULevelSequencePlayer > SequencePlayer
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:99

---

#### SequenceActor { #sequenceactor }

```cpp
TObjectPtr< ALevelSequenceActor > SequenceActor
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:102

---

#### EnterTransition { #entertransition }

```cpp
TObjectPtr< UComposableCameraTransitionDataAsset > EnterTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:105

---

#### CachedPCM { #cachedpcm }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > CachedPCM
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:108

---

#### CachedWorld { #cachedworld }

```cpp
TWeakObjectPtr< UWorld > CachedWorld
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:111

Cached from the WorldContextObject in the factory. GetWorld() on the base class is unreliable.

---

#### OwnedContextDirector { #ownedcontextdirector }

```cpp
TWeakObjectPtr< UComposableCameraDirector > OwnedContextDirector
```

Type: TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:114

Only this Director instance may be popped by this action.

---

#### InitialCamera { #initialcamera }

```cpp
TWeakObjectPtr< class UComposableCameraInstance > InitialCamera
```

Type: TWeakObjectPtr< class [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:115

---

#### bCapturingContext { #bcapturingcontext }

```cpp
bool bCapturingContext = false
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:116

---

#### bCleaningUp { #bcleaningup }

```cpp
bool bCleaningUp = false
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:117

---

#### CutsceneContextName { #cutscenecontextname }

```cpp
FName CutsceneContextName
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:119

---

#### CachedPlaybackSettings { #cachedplaybacksettings }

```cpp
FMovieSceneSequencePlaybackSettings CachedPlaybackSettings
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:120

---

#### bIsActive { #bisactive }

```cpp
bool bIsActive { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:121

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnSequenceFinished`](#onsequencefinished)  | Called when the LS player reports playback finished. |
| `void` | [`CaptureContextOwner`](#capturecontextowner)  |  |
| `void` | [`CleanUp`](#cleanup)  | Stop/destroy the player, then pop only the still-owned Context instance. |

---

#### OnSequenceFinished { #onsequencefinished }

```cpp
void OnSequenceFinished()
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:86

Called when the LS player reports playback finished.

---

#### CaptureContextOwner { #capturecontextowner }

```cpp
void CaptureContextOwner(class UComposableCameraInstance * Camera)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:89

---

#### CleanUp { #cleanup }

```cpp
void CleanUp(UComposableCameraTransitionDataAsset * PopTransition = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:92

Stop/destroy the player, then pop only the still-owned Context instance.
