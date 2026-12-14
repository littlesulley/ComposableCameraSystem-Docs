# Context Stack

The Context Stack is **Tier 1**. It lets a mode such as a cutscene take over while keeping the previous mode available to resume.

A **context** is a named slot such as `Gameplay`, `Cutscene` or `UI`. Each has its own [Director and Evaluation Tree](evaluation-tree.md). The stack evaluates the top context directly. A suspended context can still supply a pose through a reference leaf while blending.

## Context names are configured, not free-form

Regular context names are `FName`s and must be declared in **Project Settings → ComposableCameraSystem → Context Names**. The first entry in that list is the **base context** — typically `Gameplay` — and is initialized automatically before any actor's `BeginPlay`.
![[assets/images/Pasted image 20260416170548.png]]
Temporary contexts, including those allocated by the [Auto-Director](../auto-director.md), get their own runtime names. In Blueprint, the `Activate Camera` node and related helpers show a dropdown sourced from this list to prevent typos.
![[assets/images/Pasted image 20260416170621.png]]
## Push, pop, and "ensure"

Contexts are manipulated by the system, not by user code directly. When gameplay code activates a camera in a named context (via the K2 node's `Context Name` pin), the PCM internally calls `EnsureContext(ContextName)`:

- If the context **doesn't exist** on the stack → create a new entry with a fresh Director and push it on top.
- If the context **does** exist but isn't on top → move it to the top. Position matters: only the top context is evaluated.
- If the context **is already on top** → return its Director unchanged.

!!! warning "'Ensure' means 'move to top'"
    Activating a `Gameplay` camera while `Cutscene` is on top brings `Gameplay` to the top immediately.

Popping works through `TerminateCurrentCamera`, `PopCameraContext(Name)`, or automatic pop (below). When the popped context is the current top, the PCM doesn't immediately throw it away — it sets up an **inter-context transition** first, described below.
![[assets/images/Pasted image 20260416170800.png]]
The **base context is protected**: it cannot be popped. It can be empty. If no CCS camera is running, the manager uses Unreal's current view target.

## Transient cameras auto-pop

Set `bIsTransient` and a `LifeTime` for a one-shot camera. After evaluating the top camera, the stack checks whether it has finished. A finished transient camera on a non-base context triggers an automatic pop.

Give the shot its own context so the gameplay camera underneath can resume. Setting **Is Transient** alone does not create a separate context. Activating in `None` uses the current top context, and the base cannot auto-pop.

## Inter-context transitions: why the old context keeps evaluating

When a cutscene pops, the stack captures its outgoing tree and source patch manager. The gameplay Director blends from a **reference leaf** containing this snapshot back to its preserved gameplay camera. A push uses the same mechanism in the other direction.

A live source continues to animate during the blend. With `bFreezeSourceCamera`, the reference can reuse a cached pose. If the source is empty or loses its [required destination](evaluation-tree.md#the-collapse-rule-why-trees-stay-small), the system cuts to the target. The outgoing context's patches remain available until the last snapshot releases them.

Push and pop blends have separate [transition events](../blueprint-api.md#transition-events). The destination context is the one being entered or resumed. Removing a buried context starts no blend. Returning to an empty context leaves Unreal's current view target in control.

## When you actually interact with the stack

For most users, contexts are an implementation detail exposed through the `Context Name` pin on `Activate Camera`:

- **Leave it empty** to activate in the current top context. This is the common case.
- **Set it to a declared name** to push (or move-to-top) that context as part of the activation.

Explicit pop calls are rare — transient cameras auto-pop, and `TerminateCurrentCamera` handles the "end this cutscene now" case. Power users can also call `PopCameraContext(Name)` to target a specific context by name: if it's the active top, the previous context resumes with the same optional transition as `Terminate`; if it's buried below the top, it's removed immediately with no transition (there was no blend to perform — it wasn't the one the player was seeing).

## In summary

Use contexts for modes you want to suspend and resume. Give a one-shot camera a transient lifetime when you want its context to pop automatically.

Next: [how one context produces a single pose each frame, by walking its Evaluation Tree](evaluation-tree.md).
