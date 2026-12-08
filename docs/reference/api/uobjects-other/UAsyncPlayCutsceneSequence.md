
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

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:86

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnCutsceneSequenceFinished` | [`OnFinished`](#onfinished)  | Fires when the level sequence finishes playing naturally (not fired on infinite loop, manual stop, or setup failure). |
| `FOnCutsceneSequenceFinished` | [`OnCancelled`](#oncancelled)  | Fires when playback is stopped early (StopCutsceneSequence / SequencePlayer->Stop / world teardown) or cancelled due to invalid setup. |

---

#### OnFinished { #onfinished }

```cpp
FOnCutsceneSequenceFinished OnFinished
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:76

Fires when the level sequence finishes playing naturally (not fired on infinite loop, manual stop, or setup failure).

---

#### OnCancelled { #oncancelled }

```cpp
FOnCutsceneSequenceFinished OnCancelled
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:80

Fires when playback is stopped early (StopCutsceneSequence / SequencePlayer->Stop / world teardown) or cancelled due to invalid setup.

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

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:83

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
| `TWeakObjectPtr< UWorld >` | [`CachedWorld`](#cachedworld-1)  | Cached from the WorldContextObject in the factory. GetWorld() on the base class is unreliable. |
| TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) > | [`OwnedContextDirector`](#ownedcontextdirector)  | Only this Director instance may be popped by this action. |
| TWeakObjectPtr< class [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) > | [`InitialCamera`](#initialcamera)  |  |
| `bool` | [`bCapturingContext`](#bcapturingcontext)  |  |
| `bool` | [`bCleaningUp`](#bcleaningup)  |  |
| `FName` | [`CutsceneContextName`](#cutscenecontextname)  |  |
| `FMovieSceneSequencePlaybackSettings` | [`CachedPlaybackSettings`](#cachedplaybacksettings)  |  |
| `FDelegateHandle` | [`WorldCleanupHandle`](#worldcleanuphandle)  |  |
| `bool` | [`bIsActive`](#bisactive)  |  |

---

#### LevelSequence { #levelsequence }

```cpp
TObjectPtr< ULevelSequence > LevelSequence
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:106

---

#### SequencePlayer { #sequenceplayer }

```cpp
TObjectPtr< ULevelSequencePlayer > SequencePlayer
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:109

---

#### SequenceActor { #sequenceactor }

```cpp
TObjectPtr< ALevelSequenceActor > SequenceActor
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:112

---

#### EnterTransition { #entertransition }

```cpp
TObjectPtr< UComposableCameraTransitionDataAsset > EnterTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:115

---

#### CachedPCM { #cachedpcm }

```cpp
TWeakObjectPtr< AComposableCameraPlayerCameraManager > CachedPCM
```

Type: TWeakObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:118

---

#### CachedWorld { #cachedworld-1 }

```cpp
TWeakObjectPtr< UWorld > CachedWorld
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:121

Cached from the WorldContextObject in the factory. GetWorld() on the base class is unreliable.

---

#### OwnedContextDirector { #ownedcontextdirector }

```cpp
TWeakObjectPtr< UComposableCameraDirector > OwnedContextDirector
```

Type: TWeakObjectPtr< [`UComposableCameraDirector`](../core/UComposableCameraDirector.md#ucomposablecameradirector) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:124

Only this Director instance may be popped by this action.

---

#### InitialCamera { #initialcamera }

```cpp
TWeakObjectPtr< class UComposableCameraInstance > InitialCamera
```

Type: TWeakObjectPtr< class [`UComposableCameraInstance`](UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:125

---

#### bCapturingContext { #bcapturingcontext }

```cpp
bool bCapturingContext = false
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:126

---

#### bCleaningUp { #bcleaningup }

```cpp
bool bCleaningUp = false
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:127

---

#### CutsceneContextName { #cutscenecontextname }

```cpp
FName CutsceneContextName
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:129

---

#### CachedPlaybackSettings { #cachedplaybacksettings }

```cpp
FMovieSceneSequencePlaybackSettings CachedPlaybackSettings
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:130

---

#### WorldCleanupHandle { #worldcleanuphandle }

```cpp
FDelegateHandle WorldCleanupHandle
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:131

---

#### bIsActive { #bisactive }

```cpp
bool bIsActive { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:132

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`OnSequenceFinished`](#onsequencefinished)  | Called when the LS player reports playback finished. |
| `void` | [`OnSequenceStopped`](#onsequencestopped)  | Called when the LS player stops externally (e.g. direct SequencePlayer->Stop()). |
| `void` | [`HandleWorldCleanup`](#handleworldcleanup)  |  |
| `void` | [`CaptureContextOwner`](#capturecontextowner)  |  |
| `void` | [`CleanUp`](#cleanup)  | Stop/destroy the player, then pop only the still-owned Context instance. |

---

#### OnSequenceFinished { #onsequencefinished }

```cpp
void OnSequenceFinished()
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:90

Called when the LS player reports playback finished.

---

#### OnSequenceStopped { #onsequencestopped }

```cpp
void OnSequenceStopped()
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:94

Called when the LS player stops externally (e.g. direct SequencePlayer->Stop()).

---

#### HandleWorldCleanup { #handleworldcleanup }

```cpp
void HandleWorldCleanup(UWorld * InWorld, bool bSessionEnded, bool bCleanupResources)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:96

---

#### CaptureContextOwner { #capturecontextowner }

```cpp
void CaptureContextOwner(class UComposableCameraInstance * Camera)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:99

---

#### CleanUp { #cleanup }

```cpp
void CleanUp(UComposableCameraTransitionDataAsset * PopTransition = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncPlayCutsceneSequence.h:102

Stop/destroy the player, then pop only the still-owned Context instance.
