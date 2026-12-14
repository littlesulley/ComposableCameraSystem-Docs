# Tutorial: Cutscene Context

Blend from a gameplay camera into a three-second orbit around a statue and back. You can use the camera from [Follow Camera](follow-camera.md) or any working gameplay camera.

## 0. What we're actually building

1. The player camera manager (PCM) initializes the base `Gameplay` context. Your `BeginPlay` logic activates the follow camera there.
2. The trigger calls `Activate Camera` with `Context Name = Cutscene`. Because `Cutscene` isn't on the stack yet, activation **auto-pushes** it onto the top — there is no separate `PushCameraContext` function, pushing is implicit in activation.
3. A reference leaf supplies the outgoing gameplay pose during the entry blend. After the blend, the gameplay camera stays suspended until it resumes.
4. A timer fires `TerminateCurrentCamera` (or `PopCameraContext("Cutscene")`), which triggers an [inter-context transition](../user-guide/concepts/context-stack.md#inter-context-transitions-why-the-old-context-keeps-evaluating) back to gameplay.

You'll author the cinematic camera and wire up the trigger and timer.

## 1. Declare the `Cutscene` context name

**Project Settings → ComposableCameraSystem → Context Names**. This is an ordered list of `FName`s. If it doesn't already contain `Cutscene`, add it:

```
Context Names
  - Gameplay        (base context — always index 0)
  - Cutscene
  - UI              (if you have one; not used here)
```

Context names must be declared up front — you cannot push a context whose name isn't in this list.

![[assets/images/Pasted image 20260417103503.png]]

## 2. Author the cinematic camera

The camera follows a spline around the statue and keeps looking at it.

Content Browser → right-click → **Composable Camera System → Composable Camera Type**. Name it `CT_StatueOrbit`.

In the graph editor:

- Add an exposed Actor Reference variable named `FocusActor` for the statue.
- Add a **Spline** node and set `SplineType` to **BuiltInSpline**. Expose its `Rail` pin for the level actor that carries the spline, and set `Duration` to `3.0` seconds.
- Add **Look At**, set its type to **By Actor**, and connect **Get FocusActor** to **Look At Actor**. Use a **Hard** constraint so the shot controls rotation.
- Drop a **FieldOfView** node. `FieldOfView` = `45` for a tighter cinematic lens.
- Wire the last node's output into the Output node.

![[assets/images/Pasted image 20260417113207.png]]

Save.

## 3. Author a gentle enter transition on `CT_StatueOrbit`

Open `CT_StatueOrbit` and scroll the Details panel to **Transitions**. Set:

- `EnterTransition` = a new `InertializedTransition` instance (instanced subobject). `TransitionTime` = 1
- `ExitTransition` = another new `InertializedTransition`. `TransitionTime` = `1`.

These are fallbacks — they'll be used whenever nothing else wins the [five-tier resolution chain](../user-guide/concepts/transitions.md#the-five-tier-resolution-chain). For this tutorial they're enough; in production you'd typically route specific `(Source, Target)` pairs through the transition table.

!!! note "Why inertialized"
    The gameplay camera is *moving* when the cutscene pushes — the player was presumably walking into the trigger. A velocity-aware blend (inertialized) avoids the kink that a linear blend would produce at `t=0` by matching the source's momentum. See [Transitions → InitParams](../user-guide/concepts/transitions.md#initparams-why-velocity-matters).

## 4. Trigger the activation (which auto-pushes the context)

This is a Blueprint call. Find or create a trigger actor with a `BoxComponent` for the scripted zone. In its `OnComponentBeginOverlap`:

1. Cast the overlapping actor to your player character; bail if the cast fails.
2. Get the statue actor reference (level-placed `BP_Statue`).
3. Drop an **Activate Camera** node from the palette. Wire:
    - `Player Index` = `0`
    - `Camera Type Asset` = `CT_StatueOrbit`
    - `Context Name` = `Cutscene` (dropdown — sourced from Project Settings)
    - `Transition Override` = leave empty (we'll let the type asset's `EnterTransition` drive it)
    - `Activation Params` = enable **Preserve Camera Pose** and **Is Transient**, then set **Life Time** to `5.0`. The **Delay** in the next step ends the shot after three seconds.
    - `Rail` = the level actor that carries the spline.
    - `Focus Actor` = the statue. Add it through **Add Override Pin** if the pin isn't visible.

![[assets/images/Pasted image 20260417114851.png]]

The screenshot uses `Cube7` as the focus actor. Substitute your statue. The **Return Value** pin on the right is where you can [bind the blend events](#watch-the-entry-and-return).

Activation brings `Cutscene` to the top of the stack. When the higher-priority transition slots are empty, CCS uses `CT_StatueOrbit.EnterTransition`.

## 5. Trigger the pop

Start the three-second timer immediately after activation. The entry blend counts toward the three seconds. The five-second transient lifetime provides a fallback if the timer never fires.

1. Drop a **Delay** node. `Duration` = `3.0`.
2. Drop a **Get Composable Camera Player Camera Manager** node. `Index` = `0`. Store its return value.
3. Drop a **Terminate Current Camera** node. Wire the PCM reference into its `Player Camera Manager` pin. Leave `Transition Override` empty.

!!! note "Terminate vs PopCameraContext"
    `TerminateCurrentCamera` always pops the current top context — clean and typical for "end this cutscene now" gameplay. `PopCameraContext(Name)` is more targeted: it pops a specific context whether it's on top or buried. If buried, it's removed with no transition (there was no blend to perform); if on top, it behaves like `Terminate`. For this tutorial either works.

![[assets/images/Pasted image 20260417115019.png]]

CCS uses `CT_StatueOrbit.ExitTransition` if no higher-priority transition wins. Both cameras keep evaluating during the blend, so the follow camera returns to the character's current position and facing.

### Watch the entry and return

To check the timing, insert [transition event bindings](../user-guide/blueprint-api.md#transition-events) before **Delay**. Drag from the returned camera instance, bind all three events and print the event name, `TransitionId`, `Role` and `ContextName` in each handler. Keep the timer on the activation execution path so a cut still starts it.

| Blend | Role on the orbit instance | Destination | Expected result |
|---|---|---|---|
| Gameplay → orbit | `Target` | `Cutscene` | Started and Completed share an ID. |
| Orbit → gameplay | `Source` | `Gameplay` | Started and Completed share a second ID. |

If the blend loses its last active path before finishing, expect **Interrupted** for its ID. A cut starts no event pair. Keep the return timer independent of these notifications.

## 6. Play

Walk your character into the trigger. You should see:

1. A smooth inertialized blend from the follow camera into the orbit.
2. The orbit runs until the timer reaches three seconds from activation.
3. A smooth inertialized blend back to the follow camera, *tracking your character's current position*.

![[assets/images/CutsceneContext.gif]]

During the entry blend, open `showdebug camera` or the Debug Panel's **Context Stack & Blend Tree** card (`CCS.Debug.Panel 1`). Look for the following entries.

- Context Stack top: `Cutscene`
- Full stack: `Gameplay, Cutscene`
- Active tree with `CT_StatueOrbit` as the target and a reference to the gameplay tree as the source. Once entry finishes, only the orbit leaf should remain in the active tree.

## Common pitfalls

- **Context name not found.** Check **Project Settings → Context Names**. An undeclared name can make activation fall back to the active context, leaving no `Cutscene` entry to pop.
- **Cutscene snaps in, no blend** — `CT_StatueOrbit.EnterTransition` is null, and nothing else supplied a transition. Either set the enter transition as in step 3, or pass a caller override via the `Transition Override` pin on `Activate Camera`.
- **Pop-back snaps.** Check the follow target is still valid, the `Gameplay` context still has a running camera and a usable exit blend resolved. The gameplay tree can pause between the two blends.
- **Player input still rotates the cutscene camera** — `LookAtNode.ConstraintType` is **Soft**, which lets the player override the look direction. Set it to **Hard** for cutscene use, or remove `ControlRotateNode` from the cutscene camera entirely.
- **Cutscene stays active.** Confirm the delay reaches **Terminate Current Camera** with `Cutscene` on top. For automatic expiry, check **Is Transient** and **Life Time** on the orbit instance. The [base context](../user-guide/concepts/context-stack.md#transient-cameras-auto-pop) cannot auto-pop.

## Where next

- [Custom Transitions](../extending/custom-transitions.md) — authoring a bespoke blend shape (includes a worked bounce-and-settle example) and wiring it into the transition table for a specific `(gameplay, cutscene)` pair.
- [Transitions & Blending](../user-guide/transitions-and-blending.md) — the full authoring guide for enter/exit transitions and the transition table.
- [Context Stack](../user-guide/concepts/context-stack.md) — context lifetimes, suspension and resume.
