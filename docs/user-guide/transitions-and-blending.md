# Transitions & Blending

Start by choosing a blend that fits the cut. Set reusable defaults on the camera assets and use the transition table for specific camera pairs. For the runtime details, see [Transitions](concepts/transitions.md).

## Picking a transition

Choose based on what you want the player to see.

| If you want… | Use | Why |
|---|---|---|
| A physically-plausible blend that respects the source camera's velocity | `InertializedTransition` | 5th-order polynomial blend; initial velocity recovered from `(Current − Previous) / DeltaTime`; arrives at target with zero velocity and zero acceleration. The default for most gameplay transitions. |
| A simple, cheap, uniform blend | `LinearTransition` | Straight lerp. Rarely visually satisfying on its own, but fast, predictable, and a reasonable baseline. |
| A smooth start-and-end blend without velocity awareness | `CubicTransition` or `SmoothTransition` | Cubic easing or Hermite smoothstep. Use when the source isn't moving or when velocity continuity doesn't matter (e.g. UI-triggered cuts). |
| Custom easing exponent | `EaseTransition` | `EaseInOut` with a tunable exponent. Crank the exponent for snappier ends, dial it down for softer ones. |
| An arc around a pivot instead of a straight blend | `CylindricalTransition` | Useful for orbital feels — pivot is derived from ray intersection of the two view frusta. |
| A cinematic swoop along a rail | `PathGuidedTransition` | Three-phase: inertialized enter onto the rail → follow a `CameraRig_Rail` spline → inertialized exit to the target. The evaluator samples the rail directly. |
| A spline blend with configurable tangents | `SplineTransition` | Camera follows a computed spline (Hermite, Bezier, Catmull-Rom, Arc) with configurable evaluation curves. |
| To keep a subject framed while another transition drives motion | `CompositionPreservingTransition` | Wraps a driving transition, keeps the subject's source-camera composition through the blend, and converges to the live target pose at completion. |
| To preserve the target line-of-sight even when something blocks it | `DynamicDeocclusionTransition` | Wraps another transition and scales its blend weight down when the target is occluded, up when it's clear. |

See the [Reference → Transitions](../reference/transitions.md) catalog for the full list including per-parameter defaults.

### Rotation path stability

Built-in transitions lock the initial rotation path. Changes to live endpoint rotations are weighted as offsets along that path. This avoids a visible flip when a moving camera would otherwise choose a new shortest path midway through the blend. A frozen source supplies its cached pose.

### Choosing duration

A few rules of thumb:

- **Gameplay transitions**: 0.2–0.5s. Longer feels sluggish; shorter reads as a cut.
- **ADS / aim-in / aim-out**: 0.1–0.2s. The player wants the zoom to feel instant but not jarring.
- **Cinematic enters**: 0.5–1.0s. Players have time to notice the transition — use it to build tone.
- **Cinematic exits**: 0.3–0.6s. Getting back to gameplay should feel decisive, not cinematic.
- **Death cams / reaction shots**: 0.1–0.3s on both enter and exit. Short enough that the player doesn't lose input feel.

An inertialized transition uses `TransitionTime` by default. Enable `bAutoTransitionTime` to compute duration from motion, distance and `MaxAcceleration`. With a positive acceleration limit this calculation starts at one second. Leave automatic timing off for a short, precisely timed switch.

## Preserving pivot motion

When a player starts sprinting, the follow camera may still be catching up. A new camera normally starts damping from the current pivot. Give matching nodes a **State Key** to keep the existing lag and prediction through a cut or blend.

1. In both **Follow** and **Sprint**, put **Receive Pivot Actor → Pivot Damping → Pivot Look Ahead** on the top-level Start chain. Connect the **Pivot Position** data pins in the same order and follow the same pawn.
2. In each **Pivot Damping** node's Details, set **State Key** to `Follow`. Set both **Pivot Look Ahead** keys to `Predict`. Each key must be unique within each camera. Leave a key at `None` for a fresh start.
3. Enable **Default Preserve Camera Pose** on the destination Camera Type Asset and **Preserve Camera Pose** in **Activate Camera → Activation Params**. Both default to on. For a teleport of the same pawn, turn off pose preservation on that activation.

The destination checks the actual actors on its first tick, after upstream pins resolve. A different pawn, a missing target, a duplicate key or a different node class starts that node fresh. Muted nodes and nodes inside sub-graphs do not participate.

| Node | What must match |
|---|---|
| [Pivot Damping](../reference/nodes.md#pivotdampingnode) | The **Pivot Position** wires must lead back to **Receive Pivot Actor** sampling the same actor. Match **Maintain Camera Space Pivot Position** and **Use Airborne Z Damping**. Each direction keeps its velocity and target history only if the interpolator kind matches. |
| [Pivot Look Ahead](../reference/nodes.md#pivotlookaheadnode) | Match the pivot actor and the resolved **Velocity Actor**. Both cameras can estimate velocity from pivot movement if neither supplies a velocity actor. With **Pivot Position** unwired, the same valid velocity actor can identify the target on its own. |

The new camera keeps its own tuning. Activating a new camera in another context can copy history from the outgoing context's running camera. Resuming a preserved context reuses its original instance.

## Where transitions come from

Four authoring surfaces produce transitions:

1. **Per-camera `EnterTransition`** — the default on the camera type asset. "Whenever this camera is activated, blend in like this."
2. **Per-camera `ExitTransition`** — also on the type asset. "Whenever this camera leaves, blend out like this."
3. **Project-wide transition table** — a `UComposableCameraTransitionTableDataAsset` referenced from *Project Settings → ComposableCameraSystem → TransitionTable*. Holds pair-specific routing: "when going from A to B specifically, use this transition."
	![[assets/images/Pasted image 20260416230341.png]]
4. **Caller-supplied override** — the `TransitionOverride` pin on `Activate Camera`, `TerminateCurrentCamera`, and `PopCameraContext`.

At activation, the first match in the chain below wins.

## Five-tier resolution chain in practice

Think of the chain as a cascade of defaults, most-specific first:

```
Caller override       specific to this exact activation call
   ↓ (not provided)
Transition table      highest-scoring rule for this pair
   ↓ (no matching entry)
Source ExitTransition  specific to this source camera
   ↓ (source didn't set one)
Target EnterTransition  specific to this target camera
   ↓ (target didn't set one)
Hard cut               fallback — the new camera appears instantly
```

Set defaults on the assets first. Use the table when a particular pair needs its own blend, and a caller override when one activation needs special timing.

### When to set what

- **Always set `EnterTransition` on every type asset.** This is the most general catch-all and avoids accidental hard cuts.
- **Set `ExitTransition` only when the camera needs a specific outgoing blend regardless of destination.** Typical users: cutscene cameras, puzzle cameras, UI overlays — cameras whose exit semantics are fixed.
- Use the table to share a blend across a group of cameras. Use a caller override for a single event.

## Authoring the transition table

1. Create **Composable Camera System → Camera Transition Table** in the Content Browser. Assign it in **Project Settings → Plugins → Composable Camera System → Transition Table**.
2. Open the table's **Routing Matrix**. Rows are outgoing cameras and columns are incoming cameras. Enable **Include All Project Camera Types** to find assets that the table does not yet reference. Filter by name if needed.
3. Click an empty cell to add a directed rule with a 0.4 s Smooth transition. Clicking a winning rule selects it in **Rules & Details**. Right-click to create a new rule, toggle **Bidirectional**, or delete the winning rule. To specialize a broad match, right-click the concrete pair and create a rule there.
4. Set the inline **Transition**, or clear it and assign a reusable **Transition Preset**. The inline object takes precedence. Check both directions in the matrix, then save the asset.

### How the matrix picks a rule

Each end of a rule must match. For a tag query, the table reads **Camera Tags** on the Camera Type Asset. The [Auto-Director](auto-director.md) evaluates gameplay tags on the subject and controller separately.

| Matching endpoint | Score |
|---|---:|
| Exact Camera Type Asset and a matching tag query | 4 |
| Exact asset alone | 3 |
| Matching tag query alone | 2 |
| Explicit **Match Any Source** or **Match Any Target** (`* Any`) | 1 |

Leaving an endpoint blank does not enable a wildcard. The table adds the two scores and uses the highest total with a usable transition. A bidirectional entry also tests the reverse pair. Earlier entries win ties.

For example, **Follow → Sprint** scores 6 for two exact assets. **Any → Sprint** scores 4. A tag-only source and tag-only target also score 4, so their order matters if the exact rule is removed. Hover an amber warning to see equal-score rules hidden by the winner or matching entries with no transition. The matrix also shows fallbacks to source exit, target enter and hard cut. A caller override can still change the result at runtime.

## Transitions as standalone data assets

Sometimes you want to reference a configured transition from multiple places — a `TransitionOverride` wired to three different BP nodes, or a transition used both in a table entry and on a type asset's `EnterTransition`. Rather than duplicating the configured transition at each site, wrap it in a **Transition Data Asset**:
![[assets/images/Pasted image 20260416230540.png]]
1. Content Browser → right-click → **Composable Camera System → Camera Transition**.
2. Set its inner `Transition` to an instanced transition of the desired class (e.g. `InertializedTransition` with `Transition Time = 0.8`).
3. Reference the data asset wherever a transition is expected.
![[assets/images/Pasted image 20260416230601.png]]
The K2 node's `Transition Override` pin accepts a `UComposableCameraTransitionDataAsset*`; the transition table's entries can also hold data asset wrappers. This keeps configuration in one place — tune the asset once, and every referencing site updates.

## Multi-camera blends

Because transitions are pose-only and cannot see what's happening above them, several non-obvious patterns work "for free":

- **Blending in the middle of another blend.** If you activate camera C while a blend from A to B is in progress, the tree's inner node for the A→B blend becomes the *source* of a new A→B→C blend. The new transition's left input is the live blended pose of A→B; it doesn't know or care.
- **Blending across a context pop.** Popping from a cutscene context back to gameplay runs the chosen transition with the outgoing camera tree captured in a *reference leaf*. See [Concepts → Context Stack](concepts/context-stack.md) for the mechanics.
- **Pausing a camera mid-blend.** If the source camera's node evaluation is suspended (e.g. by gameplay logic), the transition wouldn't notice as long as it still receives a pose — which the source still emits even when paused.

None of these patterns need special-case transition types. Any transition — linear, inertialized, spline, custom — works in any of them, because each receives the source and target poses.

## Tracking overlapping blends

[Bind the three transition events](blueprint-api.md#transition-events) and track each blend by its manager and `TransitionId`. A second activation alone cannot tell you whether the first blend finished.

| While A → B is running | What happens to the first blend |
|---|---|
| Start a blend to C | A → B can keep evaluating as the source of the new blend. It can still complete. |
| Freeze the source | Its cached pose can feed the new blend while its own progress waits. |
| Cut to C and release the last path to A → B | The unfinished blend reports **Interrupted**. The cut creates no new blend. |
| Replace the target during a cross-context blend | The outer blend keeps its ID and original endpoints. A separate blend inside the destination gets its own ID. |

The player camera manager delivers queued records at the end of its outermost camera update, first to the manager and then to each distinct endpoint. A short blend can start and finish in that batch. A blend created by a handler waits for the next outer update. Shared tree copies produce at most one terminal result per ID, either **Completed** or **Interrupted**.

Retirement stops the camera immediately. Listeners still bound at retirement can receive pending events even after the camera becomes invalid. The manager discards pending events on `EndPlay`. Use [the cutscene example](../tutorials/cutscene-context.md#watch-the-entry-and-return) to check both directions of a context switch.

## Common pitfalls

- **A transition that feels "kinked" at the start** usually means the source camera was mid-motion but the transition doesn't use `InitParams`. Switch to `InertializedTransition`, or author a custom transition that reads `PreviousSourcePose` and `CurrentSourcePose` from `FComposableCameraTransitionInitParams`.
- **An unexpected cut.** Verify a source camera exists. An empty tree or retired live source cuts to the target even if a transition is configured.
- **The wrong transition fires.** Check the caller override, then inspect the winning entry, score and warnings in the Routing Matrix.
- **An inertialized transition overshoots.** Increase `TransitionTime` for a fixed blend or try automatic timing with a lower positive `MaxAcceleration`.

## Authoring your own transition

If none of the shipped transitions cover your case, writing a new one is a small, self-contained task. Subclass `UComposableCameraTransitionBase`, override `OnBeginPlay`, `OnEvaluate`, and (if applicable) `OnFinished`. Your `OnEvaluate` receives delta time and two poses, and returns a pose. The engine handles tree rewriting, collapse, cross-context fan-out, and GC.

See [Extending → Custom Transitions](../extending/custom-transitions.md) for the full recipe, including the InitParams handling pattern for velocity-aware blends.

---

Next: the [Reference](../reference/index.md) catalog of every shipped node, transition, and modifier — with authored descriptions of when to use each.
