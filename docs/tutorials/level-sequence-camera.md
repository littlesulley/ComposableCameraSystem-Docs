# Tutorial: Level Sequence Integration

Use **Play Cutscene Sequence** to blend from gameplay into a Level Sequence and back. Start with a [working gameplay camera](follow-camera.md). The walkthrough also shows how to set up a Level Sequence with a CineCameraActor and a Camera Cut track.

## 0. What we're actually building

1. Blueprint calls **Play Cutscene Sequence**, which pushes a cutscene context onto the CCS context stack.
2. The sequence player sends camera changes to `SetViewTarget` on the PCM. CCS activates a proxy camera for the view target and uses a transition when the supplied blend time is positive.
3. The gameplay tree can supply the live source during the entry blend. It then stays available to resume.
4. With the default playback settings, finishing the sequence pops the cutscene context. A resolved exit blend takes you back to gameplay.

## 1. Author the level sequence

If you already have a suitable level sequence, skip to step 2. Otherwise:

1. Content Browser → right-click → **Cinematics → Level Sequence**. Name it `LS_HeroIntro`.
2. Open it in Sequencer. Click the **camera icon** ("Create a new camera and set it as the current cut") — this creates a `CineCameraActor` binding with transform and camera component tracks.
3. Keyframe the camera's transform over your desired duration. For this tutorial, a simple 3-second dolly from left to right works fine.
4. Add a **CameraCut track** (if one wasn't created automatically) and assign your `CineCameraActor` to it. The CameraCut track tells the engine which camera is active at each point in the sequence — this is how CCS knows which camera to activate.
5. Save and close Sequencer.

![[assets/images/Pasted image 20260419151034.png]]

!!! tip "Multi-camera sequences"
    Give each CineCameraActor its own Camera Cut section. A cut can replace the destination camera while the [entry blend keeps its original ID and endpoints](../user-guide/transitions-and-blending.md#tracking-overlapping-blends).

## 2. Wire up the Blueprint

### Activation (trigger enter)

In a trigger actor's `OnComponentBeginOverlap`:

```
On Trigger Overlap Begin
  └─> Play Cutscene Sequence
        Level Sequence:      LS_HeroIntro
        Context Name:        Cutscene
        Enter Transition:    (optional) a TransitionDataAsset for the gameplay→cutscene blend
        Playback Settings:   (default is fine for most cases)
      ├─ Cutscene Action ──> (cache in a variable if you need to stop early)
      └─ On Finished ──> (fires when the sequence ends naturally)
```

![[assets/images/Pasted image 20260419151117.png]]

Keep the **Cutscene Action** output if players can skip the sequence or dismiss a shot that holds on its last frame.

**On Finished** reports sequence playback. To react when the view finishes blending back, bind [transition events](../user-guide/blueprint-api.md#transition-events) on the player camera manager before playback. Track the return blend by its destination context and ID. A cut has no completion event.

### Stopping early

If you need to stop the sequence before it finishes (e.g. the player presses a skip button), call **Stop Cutscene Sequence** on the cached Cutscene Action:

```
On Skip Button Pressed
  └─> Stop Cutscene Sequence
        Target:              (the cached Cutscene Action)
        Exit Transition:     (optional) a TransitionDataAsset for the cutscene→gameplay blend
```

This stops playback, pops the cutscene context, and triggers the inter-context transition back to gameplay.

### Hold on last frame

If you want the camera to hold on the sequence's last frame after playback ends (e.g. for a dialogue UI that appears after the intro shot):

1. In the **Play Cutscene Sequence** node, expand **Playback Settings** and set `bPauseAtEnd = true`.
2. The **On Finished** exec pin still fires when the sequence reaches its end — use it to show your UI.
3. When the player dismisses the UI, call **Stop Cutscene Sequence** to tear down the cutscene context.

![[assets/images/Pasted image 20260419151212.png]]

The cutscene context stays active on the last frame until you call **Stop Cutscene Sequence**.

## 3. Context name setup

Make sure the context name you pass to **Play Cutscene Sequence** is declared in Project Settings:

**Project Settings → ComposableCameraSystem → Context Names.** Add `Cutscene` if it isn't already there:

```
Context Names
  - Gameplay        (base context — always index 0)
  - Cutscene
```

The context name dropdown on the K2 node is sourced from this list.

## 4. Play and verify

Enter PIE. Walk into the trigger. You should see:

1. With **Enter Transition** configured and a running gameplay camera, the view blends to the first sequence camera.
2. The camera follows the keys. At a Camera Cut boundary, a zero blend time switches the proxy immediately.
3. With **Pause at End** disabled, the cutscene context pops at the end and the gameplay camera resumes. Check the exit settings below if you want a blend.

![[assets/images/CustomModifiers.gif]]

Open `showdebug camera` or enable `CCS.Debug.Panel 1`. During the sequence:

```
Context Stack (depth 2)
  [1] Cutscene     ← active
  [0] Gameplay
```

## 5. Enter and exit transitions

The **Enter Transition** pin controls the blend from gameplay into the cutscene. Try an `InertializedTransition` asset with **Transition Time** of `0.6` seconds. It carries the gameplay camera's motion into the blend.

The **Exit Transition** pin on `StopCutsceneSequence` controls the blend back to gameplay when the cutscene ends. If left empty, the system falls back to the resume camera's default enter transition via the [five-tier resolution chain](../user-guide/concepts/transitions.md#the-five-tier-resolution-chain).

![[assets/images/Pasted image 20260419151331.png]]

For sequences that end naturally (not via `StopCutsceneSequence`), the exit transition comes from the resolution chain — typically the gameplay camera's `EnterTransition`.

## 6. Infinite loop sequences

For sequences that should loop indefinitely (e.g. an ambient camera in a menu screen), set `LoopCount = -1` in Playback Settings. The **On Finished** pin will never fire. Call **Stop Cutscene Sequence** when you're ready to leave.

## Common pitfalls

- **Sequence plays but camera doesn't change.** The level sequence has no CameraCut track. The CameraCut track is what fires `SetViewTarget` on the PCM — without it, CCS doesn't know about the LS cameras.
- **Camera snaps instead of blending at sequence start.** Supply a Transition Data Asset to **Enter Transition** and verify that a gameplay camera is already running.
- **Gameplay camera snaps on return.** Confirm the resumed context has a running camera and check the exit rule. Try setting `EnterTransition` on the gameplay camera or supply **Exit Transition** for a manual stop.
- **Context name not found.** The context name passed to the node isn't declared in Project Settings → Context Names. Add it.
- **Sequence doesn't stop on skip.** You didn't cache the **Cutscene Action** output pin. Store it in a variable so you can call `StopCutsceneSequence` later.
- **Camera holds after sequence ends.** `bPauseAtEnd = true` in Playback Settings keeps the cutscene context alive. Call `StopCutsceneSequence` to tear it down, or set `bPauseAtEnd = false` for automatic cleanup.

## Where next

- [Cutscene Context](cutscene-context.md) — manual context pushing with a hand-authored camera type asset, for cases where you want full control over the cutscene camera's node composition.
- [Concepts → Context Stack](../user-guide/concepts/context-stack.md) — full conceptual model for context pushing and inter-context blending.
- [Blueprint API](../user-guide/blueprint-api.md) — activation and context controls.
