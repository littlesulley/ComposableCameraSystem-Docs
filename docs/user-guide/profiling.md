# Profiling & Performance

Camera evaluation runs on the game thread every frame. Measure it on your target hardware, both with one camera and during a blend.

## The budget

Record three cases on the same hardware and map. Hold one camera steady, trigger a single blend, then switch again during the blend. Compare game-thread time against your project's frame budget. Two cameras with very different node chains can have very different costs. A frozen or shared subtree can reuse a cached pose, so counting transitions alone cannot predict frame time.

## Quick checks before profiling

### Debug overlay tools

Use [`showdebug camera`](../reference/debugging/showdebug.md) to check the running camera, context stack, actions and modifiers. The [Slate HUD](../reference/debugging/debug-panel.md) (`CCS.Debug.Panel 1`) also shows blend curves, execution order, property owners and patches. Look for a transition still in progress or patches that remain active after an effect should have ended. A pending context can be normal while a blend references it.

For a clean baseline, set both `CCS.Debug.Panel` and `CCS.Debug.Panel.PoseHistory` to `0` to remove the Slate overlay. If you need live cards while checking GPU timing, use `CCS.Debug.Panel.Blur 0` to disable the background blur. Turn off 3D gizmos and Shot Zones separately. Use `CCS.Dump.All` outside the timed interval to capture the setup for comparison.

### `stat game`

Unreal's built-in `stat game` shows the game thread's per-frame breakdown. Look for the `CameraSystem` or `PlayerCameraManager` rows — these capture the PCM's `DoUpdateCamera` cost. If the camera row is a small fraction of the total frame, you probably don't have a camera performance problem.

### `stat CCS`

```
stat CCS
```

Enable the plugin's `STATGROUP_CCS` counters in a build with engine stats enabled. Several counters include work measured by their children. Use the call tree in Insights to avoid counting it twice.

| Counter | What it measures |
|---|---|
| `PCM DoUpdateCamera` | Player camera manager update, including engine work |
| `PCM UpdateActions` | Camera action updates |
| `ContextStack Evaluate` | Stack evaluation, including director evaluation |
| `Director Evaluate` | Director evaluation including its tree |
| `EvalTree Evaluate` | Evaluation tree traversal |
| `EvalTree InnerNode Evaluate` | A blend node, including work on its branches |
| `Evaluator TickEvaluator` | Evaluation of a camera graph |
| `NodeEvaluator Tick` | Individual node evaluation, including wrapper dispatch |
| `Node TickNode`, `Node ResolveAllInputPins` | UObject node and pin-resolution paths |
| `TransitionEvaluator Evaluate` | Native transition evaluation |
| `Transition Evaluate` | UObject transition evaluation |
| `PatchManager Apply`, `Patch TickEvaluator` | Patch application and individual patch graph evaluation |
| `ModifierManager UpdateEffective` | Effective modifier selection |

If `PatchManager Apply` grows, run `CCS.Dump.Patches` to check for overlapping sources and expiration. If modifier selection dominates, inspect **Modifiers · By Target Node** to see how many candidates compete on each property.

## Unreal Insights

Use Unreal Insights for per-function timing. The camera evaluation scopes appear automatically in a CPU trace.

### Recording a trace

1. In the editor's **Trace** menu, enable the CPU channel and choose **Start Trace**, or launch with `-trace=default,cpu`.
2. Play through the scenario you want to profile (camera activation, transition, rapid-fire switches).
3. Stop tracing and open the `.utrace` file in **Unreal Insights** (standalone app shipped with the engine).

![[assets/images/Pasted image 20260417085705.png]]

### What to look for

In **Timing Insights**, filter by `CCS_`. Start with `CCS_PCM_DoUpdateCamera` and expand the expensive frames.

- Follow `CCS_ContextStack_Evaluate` → `CCS_Director_Evaluate` → `CCS_EvaluationTree_Evaluate` to inspect the active tree.
- Under `CCS_Evaluator_TickEvaluator`, look for the camera tag scope and `CCS_NodeEvaluator_Tick`. The node's class name identifies the expensive step.
- For a blend, inspect `CCS_EvalTree_InnerNode_Evaluate`. Compare branch work with `CCS_TransitionEvaluator_Evaluate` or `CCS_Transition_Evaluate` to see how much time the transition itself takes.
- Under `CCS_PatchManager_Apply`, inspect `CCS_Patch_TickEvaluator` and the patch asset name. Check `CCS_MeshSurface_Query` separately if using Mesh Camera Layers.

### Reading the timeline

Compare steady frames with frames just before and after the transition finishes. If the update stays expensive, find the scope that grew. Check **Context Stack & Blend Tree** for a continuing blend or a referenced context and compare it with the recorded trace. An expensive target camera can also change the steady-state cost permanently.

## Common bottlenecks

### Collision nodes

`CollisionPushNode` can perform line traces or sphere sweeps. Compare `bTraceUseSphere`, `TraceSphereRadius` and `TraceCollisionChannel` on representative geometry. Verify camera clearance and self-collision after any changes.

### Damping interpolators

If several interpolators run in the same camera, test the effect of removing one stage at a time. Use the 3D trail to check how the changed camera responds on turns and abrupt stops.

### Transition pile-ups

Repeated switches can nest blends and keep earlier cameras alive. An active blend with a valid source evaluates the target and source, but cached branches can return an existing pose. Look at actual evaluator ticks during a rapid switch, and confirm that completed transitions collapse. A hard cut can be appropriate when a visible blend is unnecessary.

### Blueprint nodes on the hot path

Compare the node's class scope with the surrounding evaluator tick. If Blueprint execution takes a significant share of the budget, measure a [C++ version](../extending/custom-nodes.md) under the same conditions.

### Allocations in the hot path

The [hot-path rule](../extending/custom-nodes.md#the-hot-path-rule-repeated-because-it-matters) prohibits allocations inside per-frame evaluation. Common offenders:

- `FString::Printf` inside `OnTickNode` — even for logging.
- `TArray::Add` on a growing result buffer — reserve space up front and reuse the buffer.
- `NewObject` inside tick — cache the subobject in `OnInitialize`.
- Implicit `FString` construction from `UE_LOG` at `Verbose` level — gate behind `if (UE_LOG_ACTIVE(LogComposableCameraSystem, Verbose))`.

To detect allocations, run Unreal Insights with the `memory` trace channel enabled and look for allocation events inside `CCS_Evaluator_TickEvaluator` and `CCS_NodeEvaluator_Tick` scopes.

## `stat` commands reference

These engine-level stat commands are useful alongside the plugin's own diagnostics:

| Command | What it shows |
|---|---|
| `stat game` | Per-frame game thread breakdown — find the camera row |
| `stat slow` | Anything over 1 ms — useful for spotting camera spikes during transitions |
| `stat unit` | Frame, game, draw, GPU times — confirms whether you're game-thread bound |
| `stat CCS` | CCS-specific per-subsystem counters — PCM, context stack, director, tree, camera, node, transition, modifier |
| `stat scenerendering` | Rendering cost — rules out GPU as the bottleneck |

## Performance checklist

A quick list to run through before shipping:

1. Measure the steady-state camera against your game-thread budget on the target device.
2. Verify single and interrupted blends, including the first steady frames after each blend.
3. Check expensive nodes and patches individually, then repeat with diagnostic overlays off.
4. Use a memory trace to distinguish initialization allocations from recurring work.
5. Test collision and camera clearance on representative levels after optimizing.

## See also

- [`showdebug camera`](../reference/debugging/showdebug.md) — the in-game overlay for live state inspection
- [Debug Panel & Dump Commands](../reference/debugging/debug-panel.md) — richer real-time overlay and clipboard dumps
- [User Guide → Debugging](debugging.md) — when to use each debug tool
- [Custom Nodes → Hot-Path Rule](../extending/custom-nodes.md#the-hot-path-rule-repeated-because-it-matters) — the allocation constraint and how to comply
- [FAQ → Performance](../faq/index.md#performance) — common performance questions and answers
