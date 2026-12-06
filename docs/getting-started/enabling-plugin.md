# Enabling the Plugin

After [installing the plugin](installation.md), enable it and configure your project's Player Camera Manager.

## 1. Enable the plugin in Project Settings

1. Open the editor.
2. Go to **Edit → Plugins**.
3. In the search box, type `ComposableCameraSystem`.
4. Tick the **Enabled** checkbox next to the plugin.
5. Click **Restart Now** when prompted.

After restarting, check that ComposableCameraSystem is enabled under **Edit → Plugins → Installed → Other**. Unreal also enables `EngineCameras`, `EnhancedInput`, and `ActorSequence`.

## 2. Swap in the Composable Camera Player Camera Manager

Set `AComposableCameraPlayerCameraManager` on your default PlayerController class so that each player uses CCS.

### If you're using a Blueprint PlayerController

1. Open your project's PlayerController Blueprint (often `BP_PlayerController` or similar — check **Project Settings → Maps & Modes → Default Modes → Selected GameMode → Player Controller Class**).
2. In the Class Defaults, find the **Camera** category.
3. Set **Player Camera Manager Class** to `AComposableCameraPlayerCameraManager`.
4. Compile and save.

### If you're using a C++ PlayerController

In the constructor of your PlayerController:

```cpp
#include "ComposableCameraPlayerCameraManager.h"

AMyPlayerController::AMyPlayerController()
{
    PlayerCameraManagerClass = AComposableCameraPlayerCameraManager::StaticClass();
}
```

Make sure the file that includes this lists `ComposableCameraSystem` in its module `.Build.cs`:

```csharp
PublicDependencyModuleNames.AddRange(new[]
{
    "Core", "CoreUObject", "Engine", "InputCore",
    "ComposableCameraSystem",
});
```

### If you haven't customized the PlayerController at all

You'll need a custom one for this setup. The quickest path is to create a small Blueprint subclass of `PlayerController`, set its **Player Camera Manager Class** as above, and then in **Project Settings → Maps & Modes**, set **Default Modes → Selected GameMode → Player Controller Class** (or your game mode's Player Controller Class) to your new Blueprint.

### Setups for the Composable Camera Player Camera Manager

To change `bSyncToControlRotation`, create a Blueprint subclass of `AComposableCameraPlayerCameraManager`. In Class Defaults, look for **Camera Manager → Sync to Control Rotation**.

![[assets/images/Pasted image 20260509135001.png]]

It defaults to `true`. To turn it off, clear the checkbox and set the new subclass as your PlayerController's **Player Camera Manager Class**.

## 3. Verify in PIE

1. Open any level in your project.
2. Press **Play** (Alt+P or the toolbar's Play button) to enter Play-In-Editor.
3. Open the console (backtick `` ` ``) and type:

    ```
    showdebug camera
    ```

    You should see an on-screen debug overlay showing the active camera context stack, the current camera, and the current evaluation tree.

    You can also type `CCS.Debug.Panel 1` to enable the always-on debug panel — it shows the same information in a richer layout and stays on across PIE restarts until you turn it off with `CCS.Debug.Panel 0`.

If the overlay doesn't appear:

- **Nothing at all on screen** — the `showdebug` command is typo-sensitive. Make sure you typed `camera` with no spaces.
- **Debug says "No Composable Camera PCM"** — your PlayerController is still using the default `APlayerCameraManager`. Re-check step 2 and confirm that the PlayerController you set the class on is actually the one your GameMode spawns.
- **Editor crashes or fails to PIE** — check the output log for `LogComposableCameraSystem` errors. The most common cause is a missing transitive engine plugin dependency; re-enable `EngineCameras`, `EnhancedInput`, and `ActorSequence`.

## What's happening under the hood

`AComposableCameraPlayerCameraManager` replaces the default per-frame camera update logic with a pipeline that owns:

- a **Context Stack** (gameplay / cutscene / UI-style modes),
- a **Director** per context, and
- an **Evaluation Tree** per director that blends cameras and nodes into the final pose each frame.

Camera activation sets up this pipeline for you. Once the overlay appears, [author your first camera](your-first-camera.md) or read how the parts fit together in [Concepts](../user-guide/concepts/index.md).
