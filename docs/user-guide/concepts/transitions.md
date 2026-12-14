# Transitions

A transition blends the source and target poses into one output each frame. The same transition class works when switching cameras in one context or blending across contexts.

## Lifecycle

The asset holds a shared transition definition. Each active blend has a separate [transition evaluator](../../reference/api/structs/FComposableCameraTransitionEvaluator.md). Built-in transitions keep their state in C++. Custom UObject transitions use the following callbacks through an adapter.

```
TransitionEnabled(InitParams)   — once, when the tree gets rewritten
OnBeginPlay()                    — once, on the first Evaluate frame
OnEvaluate()                     — each step with time remaining
OnFinished()                     — once, when RemainingTime ≤ 0
```

- **`TransitionEnabled(InitParams)`** fires the moment the transition is first wired into a tree inner node (see [Evaluation Tree](evaluation-tree.md#how-the-tree-grows-when-you-activate-a-camera)). It receives a small struct describing the world state *at the instant the transition was created*, not at the first frame it evaluates.
- **`OnBeginPlay()`** fires just before the first `OnEvaluate()`. Transitions use it to set up internal state that depends on the live source/target cameras — spline control points derived from both poses, polynomial coefficients for inertialization, and so on.
- **`OnEvaluate()`** receives delta time and the live source and target poses. It computes the blend weight and returns a pose. Once time runs out the base returns the target directly.
- **`OnFinished()`** fires once when `RemainingTime` drops to zero. The inner node that owns this transition will be collapsed on the same frame (see [Evaluation Tree → collapse rule](evaluation-tree.md#the-collapse-rule-why-trees-stay-small)).

For gameplay callbacks, [bind transition events](../blueprint-api.md#transition-events) on the camera instance or player camera manager. The tree tracks one logical blend across snapshots. The manager delivers its result after evaluation, including interruptions where the evaluator never reaches `OnFinished()`.

## InitParams — why velocity matters

`FComposableCameraTransitionInitParams` is the snapshot passed to `TransitionEnabled` and carried into `OnBeginPlay`. It contains:

- **`CurrentSourcePose`** — the blended output the player was just seeing (the Director's `LastEvaluatedPose`).
- **`PreviousSourcePose`** — what the player saw the frame before (the Director's `PreviousEvaluatedPose`).
- **`DeltaTime`** — the frame delta at the moment of creation.

Velocity-aware transitions use `(Current - Previous) / DeltaTime` to carry the source camera's motion into the blend. Linear, cubic, and smooth transitions can ignore these values.

## Locked rotation paths

Built-in transitions lock the first-frame source-to-target rotation delta. Later changes to live endpoints accumulate as offsets weighted by the current source and target blend weights. A frozen source continues to supply its cached pose.

Custom transitions that use the base helper `BlendPosesByLockedRotationPath(Source, Target, Alpha)` get the same behavior while preserving the normal `FComposableCameraPose::BlendBy` rules for FOV, projection, physical camera fields, and post-process blending.

## The five-tier resolution chain

When the PCM is asked to switch from camera A (built from `SourceTypeAsset`) to camera B (built from `TargetTypeAsset`), it needs to pick **which transition to run**. `AComposableCameraPlayerCameraManager::ResolveTransition` walks a five-tier priority chain; the first tier that produces a non-null transition wins.

1. **Caller-supplied override** — whatever you passed to `TransitionOverride` on the activation call (`ActivateCamera`, `ActivateComposableCameraFromTypeAsset`, `PopCameraContext`, `TerminateCurrentCamera`). Always wins. Use this when a specific gameplay event needs a specific blend regardless of the cameras involved.
	![[assets/images/Pasted image 20260416203601.png]]
2. **Transition table lookup** — the [Routing Matrix](../transitions-and-blending.md#authoring-the-transition-table) scores each endpoint by exact asset, tag query, or explicit wildcard. The highest combined score with a usable transition wins. Array order breaks ties.
3. **Source's `ExitTransition`** — declared on `SourceTypeAsset`. "Whenever this camera leaves, blend out like this, regardless of target."
	![[assets/images/Pasted image 20260416203631.png]]
4. **Target's `EnterTransition`** — declared on `TargetTypeAsset`. "Whenever this camera is activated, blend in like this, regardless of source."
	![[assets/images/Pasted image 20260416203648.png]]
5. **Hard cut** — no transition resolved; the new camera appears instantly and the tree is replaced (no inner node is created).

A matching wildcard can override both camera defaults. Check both directions if you enable **Bidirectional**. Without a usable source pose, the tree cuts directly to the target.

The resolution call is identical for in-context activations (inside one context) and inter-context pops (across a context boundary). If you add an entry to the transition table for `(CutsceneA, Gameplay)`, it will fire on the pop from a cutscene context back to gameplay.

## Built-in transitions

| Transition | Shape |
|---|---|
| `LinearTransition` | Straight linear interpolation of the pose. |
| `CubicTransition` | Cubic easing, smooth start and end. |
| `EaseTransition` | `EaseInOut` with a tunable exponent. |
| `SmoothTransition` | Hermite smoothstep `t²(3-2t)` or smoother-step `t³(t(6t-15)+10)`. |
| `CylindricalTransition` | Arc around a pivot derived from ray intersection — good for orbital feels. |
| `InertializedTransition` | Velocity-aware 5th-order polynomial blends for position and rotation. Optional auto-computed duration from a max-acceleration bound. Optional additive curve for shape control. |
| `SplineTransition` | Camera follows a computed spline (Hermite, Bezier, Catmull-Rom, or Arc) with configurable evaluation curves. |
| `PathGuidedTransition` | Three-phase (inertialized enter → follow a rail → inertialized exit), sampling the rail directly. Good for cinematic swoops. |
| `CompositionPreservingTransition` | Wrapper that keeps a selected subject's source-camera composition while a nested transition drives rotation and timing. |
| `DynamicDeocclusionTransition` | Wrapper over another transition; scales blend weight down when the target would be occluded, up when clear. |

See the [Reference → Transitions](../../reference/transitions.md) catalog for details on each.

## Pose-only, restated

Because transitions never touch cameras or Directors, these things all work with any transition type without extra plumbing:

- blending in the middle of a context,
- blending across a context pop,
- stacking blends (the source might itself be a blend in progress — the transition's left input is just a pose either way),
- pausing the source camera's node evaluation — the transition wouldn't notice as long as it still gets a pose.

To write your own blend, implement `OnEvaluate` with delta time and the two poses. See [Custom Transitions](../../extending/custom-transitions.md).

Next: [how modifiers tweak a camera's behavior without building new cameras](modifiers.md).
