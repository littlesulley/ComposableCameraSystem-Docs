# FAQ

Start here if a camera snaps, a pin disappears, or a modifier has no effect.

## Installation and project setup

### Do I need a C++ project?

Yes, if you're building the plugin from source. In a Blueprint-only project, use **File → New C++ Class** to add a small class and enable C++ builds.

### Which engine versions does it support?

UE 5.6 or later. The source includes compatibility fixes for the UE 5.7 Fab build.

### Which platforms?

**Win64, Android, Linux, LinuxArm64** are supported. macOS, iOS, and consoles have not been tested. If you hit a platform-specific build break, open an issue with the error output.

### How do I switch the PCM?

Set `PlayerCameraManagerClass` on your player controller class or Blueprint to `AComposableCameraPlayerCameraManager`. See [Enabling the Plugin](../getting-started/enabling-plugin.md).

### `Activate Camera` has no parameter pins. Where did they go?

Select a Camera Type Asset with exposed parameters or variables. Required parameters appear automatically. For optional inputs, right-click the node and choose **Add Override Pin**. If your changes to the asset haven't appeared, save it and choose **Refresh Node**.

## Behavior and semantics

### Why did my camera snap instead of blend?

CCS checks the caller override, transition table, source `ExitTransition`, and target `EnterTransition`, in that order. It cuts if none resolve or there is no usable source pose, as on first activation. Use the [Routing Matrix](../user-guide/transitions-and-blending.md#authoring-the-transition-table) to see winning rules and fallbacks. Set a target `EnterTransition` to give the camera a default blend. See [Transitions & Blending](../user-guide/transitions-and-blending.md#five-tier-resolution-chain-in-practice).

### Why did my transition callback never fire?

First activation and hard cuts start no blend. Bind [transition events](../user-guide/blueprint-api.md#transition-events) immediately after activation and listen for **Interrupted** as well as **Completed**. Check `Role` and `TransitionId`. A camera activated mid-blend can leave the older blend [running as a source](../user-guide/transitions-and-blending.md#tracking-overlapping-blends). For all blends, bind on the player camera manager.

### Why did my stacked modifiers not combine their effects?

Node Type modifiers can affect different properties on the same node. If two target the same property, the higher `Priority` wins, with later registration breaking ties. A Custom Modifier Class claims the whole node. See [Matching and Priority](../reference/modifiers.md#matching-and-priority).

### My modifier isn't applying to the camera.

- Check `bIsTransient` in the activation parameters. Transient cameras skip modifier resolution.
- Compare the asset's `CameraTagQuery` with the camera's `CameraTags`. An empty query matches every camera.
- Check which modifier owns the property in the [Debug Panel](../reference/debugging/debug-panel.md).

### I popped a context but nothing blended — the cutscene just disappeared.

Check that you popped the top context and the resumed context has a running camera. Removing a buried context changes no view. With a usable source and target, set `ExitTransition` on the cutscene's type asset to blend out. The resumed camera's `EnterTransition` is the fallback.

### My camera tracks the target one frame behind.

Check when the camera reads the target's transform. If a node reads it before the target finishes moving, it sees the previous pose. Check the target's tick order and whether the graph reads the position on the per-frame chain.

## Performance

### How expensive is each camera?

Cost depends on the nodes you use and how many cameras are active. A blend evaluates both cameras, and collision sweeps can dominate a simple follow graph. Measure your graph on target hardware with Unreal Insights. See [Profiling & Performance](../user-guide/profiling.md).

### Why is my node allocating in the hot path?

You probably violated the [hot-path rule](../extending/custom-nodes.md#the-hot-path-rule-repeated-because-it-matters). Common offenders:

- `FString::Printf` inside `OnTickNode_Implementation`.
- `TArray::Add` on a result buffer every frame — preallocate and use `SetNumUninitialized()` instead.
- `NewObject` inside tick — cache the subobject in `OnInitialize`.
- Implicit `FString` construction from `UE_LOG` at `Verbose` level (the format string is still built even when the log category is disabled). Gate verbose logs behind `if (UE_LOG_ACTIVE(LogComposableCameraSystem, Verbose))` explicitly.

### Blueprint nodes are slow, right?

`BlueprintCameraNode` runs through the Blueprint VM. It's a good fit for prototypes and one-off behavior. If a frequently evaluated node shows up in your profile, consider moving it to C++. See [Custom Nodes](../extending/custom-nodes.md).

## Editor

### My node's default value in the Details panel appears twice.

Compare the pin declaration with its `UPROPERTY` name, including the `b` prefix on booleans. A mismatch can create two rows. Match the names exactly, or let reflection provide the pin.

### The graph editor's palette doesn't show my new node.

Make sure the module is loaded and the class is a concrete subclass of `UComposableCameraCameraNodeBase` or `UComposableCameraComputeNodeBase`. Restart the editor after adding a new native class if the palette hasn't picked it up.

### Right-click on a pin says "Refresh", but my pins don't change.

Save the type asset first, then use **Refresh Node** on the Blueprint node. This rebuilds exposed pins from the selected asset's current schema.

## Extending

### Where do new nodes live?

Put node headers under `Public/Nodes/` and implementations under `Private/Nodes/` in their module. See [Extending](../extending/index.md) for the plugin's folder conventions.

### Can I add a node in my project module without modifying the plugin?

Yes. Add a dependency on `ComposableCameraSystem` in your project module and derive from the CCS node base class. The editor discovers loaded subclasses through reflection.

### How do I ship a set of project-specific cameras without polluting the plugin?

Keep camera and modifier assets in your project's Content folder and custom C++ nodes in a project module. That makes plugin upgrades easier.

### Can I write a node in Blueprint?

Yes. Subclass `BlueprintCameraNode` and implement `OnTickNode`.

### What about a custom transition in Blueprint?

Write custom transitions in C++ and use `UPROPERTY(EditAnywhere)` for settings authors should be able to tune. See [Custom Transitions](../extending/custom-transitions.md).

## Troubleshooting

### "No camera is active" overlay, but I called `ActivateComposableCamera`.

- The `BeginPlay` wiring fires before the follow target exists — delay activation until the target spawns.
- The `GameMode` isn't using `AComposableCameraPlayerCameraManager`. Revisit [Enabling the Plugin](../getting-started/enabling-plugin.md).
- A custom `PlayerController` overrides the PCM class elsewhere. Grep for `PlayerCameraManagerClass = ...`.
- The K2 node never ran — drop a print-string on its exec output to confirm.

### `showdebug camera` shows garbage in the overlay (NaN positions, missing fields).

Run `CCS.Debug.Panel 1` and follow the Running Camera chain to find the first invalid value. Use `CCS.Dump.Camera` to capture a text snapshot. If the issue starts in a shipped node, include the graph and its settings when you report it.

### A Fab or unity build points at `Module.ComposableCameraSystem.*.cpp`.

UnrealBuildTool combines multiple source files into each generated `Module.*.cpp`. Apply fixes to the original source files. If a unity build reports duplicate anonymous-namespace helpers, update the plugin to pick up the known Fab fixes. In your own source, use file-specific helper names so they stay distinct when compiled together.

### My C++ modifier fails to apply — `Cast<MyNodeClass>(Node)` returns null.

Open the modifier class defaults, set `NodeClass` to the class you intend to cast to, and recompile. The manager uses the class default to match nodes.

### My in-place modifier does not blend.

Check the data asset's `ApplyMode`. `ReactivateCamera` uses camera-pose transitions and rebuilds the camera. `ModifyExistingInstance` uses `OverrideEnterValueTransition`, `OverrideReplaceValueTransition`, and `OverrideExitValueTransition`, and can only continuously blend property types that the runtime marks blendable. Other eligible properties switch at the transition's `DiscreteSwitchWeight`.

## Anything else

For runtime behavior, see [Concepts](../user-guide/concepts/index.md). For a specific node, transition, or command, see [Reference](../reference/index.md).
