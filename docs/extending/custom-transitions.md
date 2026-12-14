# Custom Transitions

Derive from `UComposableCameraTransitionBase` to blend two camera poses each frame. The same transition can work across camera pairs and context changes.

## When to write a transition

Use a transition when you need a new blend curve or camera path between two poses. Use a [node](custom-nodes.md) to change the pose during normal camera evaluation.

## The four-phase lifecycle

The example below uses UObject callbacks. The base `BuildTransitionEvaluator` wraps custom transitions in a legacy evaluator. Treat the authored transition as a shared definition. Keep mutable state on the runtime instance.

For a native implementation, override `HasNativeTransitionEvaluator` and `BuildTransitionEvaluator`. Derive from [FComposableCameraTransitionEvaluator](../reference/api/structs/FComposableCameraTransitionEvaluator.md), write to the output pose, and implement `CloneEvaluator()` so a split tree can advance independently. Forward UObject references through `AddReferencedObjects` and release external resources in `OnTransitionRetired`.

| Phase | Override? | Fires |
|---|---|---|
| `TransitionEnabled(InitParams)` | No — base handles it | Once, when the transition is first wired into the tree. Caches `InitParams` (source/previous source poses, delta time) for later. |
| `OnBeginPlay_Implementation(DeltaTime, Source, Target)` | Yes | Once, on the first `Evaluate` frame. Use this to construct internal state derived from the source/target (polynomial coefficients, spline control points). |
| `OnEvaluate_Implementation(DeltaTime, Source, Target)` | Yes — required | Runs after the time step while time remains. Returns the blended pose. |
| `OnFinished` | Optional | Once, when `RemainingTime` drops to zero. Blueprint-implementable event — the C++ base handles the `bFinished` flag. |

The base subtracts `DeltaTime` from `RemainingTime` and returns the target when time runs out. Calculate normalized time from the remaining and total times. Set `Percentage` in your implementation to expose its progress.

## A minimal example

```cpp
// MyEaseTransition.h
#pragma once

#include "CoreMinimal.h"
#include "Transitions/ComposableCameraTransitionBase.h"
#include "MyEaseTransition.generated.h"

UCLASS(meta = (DisplayName = "My Ease"))
class MYPROJECT_API UMyEaseTransition : public UComposableCameraTransitionBase
{
    GENERATED_BODY()

public:
    UPROPERTY(EditAnywhere, meta = (ClampMin = "0.1", ClampMax = "10.0"))
    float Exponent = 2.0f;

protected:
    virtual FComposableCameraPose OnEvaluate_Implementation(
        float DeltaTime,
        const FComposableCameraPose& CurrentSourcePose,
        const FComposableCameraPose& CurrentTargetPose) override;
};
```

```cpp
// MyEaseTransition.cpp
#include "MyEaseTransition.h"

FComposableCameraPose UMyEaseTransition::OnEvaluate_Implementation(
    float DeltaTime,
    const FComposableCameraPose& CurrentSourcePose,
    const FComposableCameraPose& CurrentTargetPose)
{
    const float Time = 1.f - GetRemainingTime() / GetTransitionTime();
    Percentage = FMath::Pow(FMath::Clamp(Time, 0.f, 1.f), Exponent);
    return BlendPosesByLockedRotationPath(CurrentSourcePose, CurrentTargetPose, Percentage);
}
```

The base class owns timing and lifecycle. The same blend can be implemented in Blueprint.

## Working with `InitParams` — velocity and source snapshots

The base class exposes a `UPROPERTY FComposableCameraTransitionInitParams InitParams` populated in `TransitionEnabled`. It carries:

- `CurrentSourcePose` — the blended output the player was just seeing, at the moment the transition was created.
- `PreviousSourcePose` — the frame-before version.
- `DeltaTime` — the frame delta at creation.

Velocity-aware transitions (inertialization, physics-plausible easing) read these in `OnBeginPlay_Implementation` and derive velocity as `(Current − Previous) / DeltaTime`. Without that snapshot, a blend starting while the source camera is mid-motion would visibly kink at `t=0` as velocity snapped to zero.

Transitions that don't care about velocity (linear, cubic, smoothstep) can ignore `InitParams` entirely.

If a custom transition needs the owning player camera manager, use the protected
`GetOwningPlayerCameraManager()` helper after `TransitionEnabled` has run. This
is the correct context for owner-aware actor input resolution, such as
`ControllerControlledPawn`, and avoids falling back to player index 0 in
split-screen or multi-controller worlds. It can be `nullptr` on no-PCM paths
such as Level Sequence, so treat it as optional context.

```cpp
void UMyInertializedTransition::OnBeginPlay_Implementation(
    float DeltaTime,
    const FComposableCameraPose& CurrentSourcePose,
    const FComposableCameraPose& CurrentTargetPose)
{
    const FVector InitialVelocity =
        (InitParams.CurrentSourcePose.Position - InitParams.PreviousSourcePose.Position)
        / FMath::Max(InitParams.DeltaTime, KINDA_SMALL_NUMBER);

    // Build a 5th-order polynomial that matches source position + velocity at t=0
    // and target position with zero velocity/acceleration at t=1...
    ComputePolynomial(
        CurrentSourcePose.Position,
        InitialVelocity,
        CurrentTargetPose.Position,
        GetTransitionTime());
}
```

`OnEvaluate_Implementation` then reads the stored polynomial coefficients and evaluates them at the elapsed time.

## Live source, live target

`OnEvaluate_Implementation` receives the current source and target poses each frame. Use those arguments to follow moving cameras. Use `InitParams` for values that must stay fixed at the start, such as a spline's initial control points.

## The pose-blend helper

`BlendPosesByLockedRotationPath(Source, Target, t)` is the preferred base-class helper for ordinary pose blends. It delegates non-rotation fields to `FComposableCameraPose::BlendBy`, so FOV, projection-mode snapping, lens fields, and post-process blending stay consistent with the built-in transitions. It then writes rotation using the first-frame source-to-target path plus live endpoint offsets, preventing a moving endpoint from making the blend pick a different shortest path mid-transition.

For full control (e.g. inertialization uses the result of a polynomial as the blend weight, not linear time), compute your `t` and hand it to `BlendPosesByLockedRotationPath`. Use `FComposableCameraPose::BlendBy` directly only when your transition intentionally wants rotation to re-solve from the current source and target every frame.

## Wrapping another transition (the `DrivingTransition` pattern)

A wrapper can adjust the output of a nested blend. For example, `DynamicDeocclusionTransition` uses a `DrivingTransition` for the base pose, then pushes that pose away from occluders.

```cpp
UCLASS()
class UMyClampedTransition : public UComposableCameraTransitionBase
{
    GENERATED_BODY()

    UPROPERTY(EditAnywhere, Instanced)
    TObjectPtr<UComposableCameraTransitionBase> DrivingTransition;

protected:
    virtual void OnBeginPlay_Implementation(float Dt, const FComposableCameraPose& S, const FComposableCameraPose& T) override
    {
        if (DrivingTransition)
        {
            DrivingTransition->TransitionEnabled(InitParams);
            DrivingTransition->SetTransitionTime(GetTransitionTime());
        }
    }

    virtual FComposableCameraPose OnEvaluate_Implementation(float Dt, const FComposableCameraPose& S, const FComposableCameraPose& T) override
    {
        Percentage = FMath::Clamp(1.f - GetRemainingTime() / GetTransitionTime(), 0.f, 1.f);
        FComposableCameraPose Base = DrivingTransition
            ? DrivingTransition->Evaluate(Dt, S, T)
            : BlendPosesByLockedRotationPath(S, T, GetPercentage());
        return ApplyMyPostProcess(Base);
    }
};
```

Mark the field `Instanced` so the wrapped transition is authored per-instance in the Details panel, and keep it `Editable` + `Instanced` but **not** `DefaultToInstanced` at the field level — the base class already declares that on the class.

## Class specifiers — match the shipped pattern

```cpp
UCLASS(meta = (DisplayName = "My Transition"))
class MYPROJECT_API UMyTransition : public UComposableCameraTransitionBase
```

The base is declared `UCLASS(Abstract, DefaultToInstanced, EditInlineNew, ClassGroup = ComposableCameraSystem, CollapseCategories)` — your concrete subclass inherits `DefaultToInstanced` / `EditInlineNew`, which is what lets transitions be authored as instanced subobjects on type assets and modifier data assets. Don't override those specifiers on your subclass.

## Folder placement

| File | Location |
|---|---|
| Header | `Source/ComposableCameraSystem/Public/Transitions/MyTransition.h` |
| Source | `Source/ComposableCameraSystem/Private/Transitions/MyTransition.cpp` |

## Testing in isolation

Test a transition with two synthetic poses and a fixed duration.

1. Construct via `NewObject`.
2. Populate an `FComposableCameraTransitionInitParams` by hand.
3. Call `TransitionEnabled(InitParams)` then `SetTransitionTime(1.0f)`.
4. Construct synthetic source/target poses and drive `Evaluate(DeltaTime, Source, Target)` in a loop.
5. Check the returned pose at known elapsed times and verify the final target pose.

## Hot-path rule

`OnEvaluate_Implementation` runs once per frame per active transition, and there can be several during a nested blend. No allocation: preallocate polynomial coefficient arrays, spline control buffers, and feeler result storage in `OnBeginPlay_Implementation`.

## Using your transition

Once compiled, your transition appears in any of the places a transition can be authored:

- The target camera type asset's `EnterTransition` / `ExitTransition` fields.
- A `UComposableCameraTransitionTableDataAsset` row.
- A `UComposableCameraNodeModifierDataAsset`'s `OverrideEnterTransition` / `OverrideExitTransition` when `ApplyMode = ReactivateCamera`. In-place modifier value transitions use `UComposableCameraModifierTransitionBase` instead.
- As a `DrivingTransition` inside another composed transition.
- As a caller-supplied `TransitionOverride` on any activation Blueprint call.

There is no registration step — the class is discovered via reflection once it's compiled.

## Worked example: bounce-and-settle transition

This blend moves past the target, then settles back. Test it with synthetic poses and assign it to a camera pair in the transition table.

### Pick the blend shape

A bounce-and-settle curve passes through the target, overshoots by some amount, and settles. A tidy formulation:

```
t ∈ [0, 1]
base(t) = smoothstep(t)                         // monotonically increases to 1
bounce(t) = k · sin(π · t) · sin(π · t · freq / 2)
shape(t) = base(t) + bounce(t)
```

The bounce vanishes at both endpoints. At `t = 0.9`, with `k = 0.3` and `freq = 1`, the weight is about 1.064. The standard pose blend clamps its weight to [0, 1]. Apply the extra travel to `Position` explicitly so the lens and rotation can settle normally.

### The class

```cpp
// ComposableCameraBounceTransition.h
#pragma once

#include "CoreMinimal.h"
#include "Transitions/ComposableCameraTransitionBase.h"
#include "ComposableCameraBounceTransition.generated.h"

/** Smoothstep base plus a decaying-sine overshoot. */
UCLASS(meta = (DisplayName = "Bounce & Settle"))
class COMPOSABLECAMERASYSTEM_API UComposableCameraBounceTransition
    : public UComposableCameraTransitionBase
{
    GENERATED_BODY()

public:
    /** Overshoot amplitude. 0 behaves like Smoothstep. Typical values 0.1 – 0.4. */
    UPROPERTY(EditAnywhere, meta = (ClampMin = "0.0", ClampMax = "1.0"))
    float OvershootAmount = 0.2f;

    /** Frequency multiplier for the bounce. */
    UPROPERTY(EditAnywhere, meta = (ClampMin = "0.5", ClampMax = "4.0"))
    float BounceFrequency = 1.0f;

protected:
    virtual FComposableCameraPose OnEvaluate_Implementation(
        float DeltaTime,
        const FComposableCameraPose& CurrentSourcePose,
        const FComposableCameraPose& CurrentTargetPose) override;
};
```

```cpp
// ComposableCameraBounceTransition.cpp
#include "Transitions/ComposableCameraBounceTransition.h"

FComposableCameraPose UComposableCameraBounceTransition::OnEvaluate_Implementation(
    float DeltaTime,
    const FComposableCameraPose& CurrentSourcePose,
    const FComposableCameraPose& CurrentTargetPose)
{
    const float t = FMath::Clamp(1.f - GetRemainingTime() / GetTransitionTime(), 0.f, 1.f);
    Percentage = t;
    const float Base = t * t * (3.0f - 2.0f * t); // smoothstep
    const float Bounce = OvershootAmount
        * FMath::Sin(PI * t)
        * FMath::Sin(0.5f * PI * t * BounceFrequency);

    const float Shape = Base + Bounce;
    FComposableCameraPose Result = BlendPosesByLockedRotationPath(
        CurrentSourcePose, CurrentTargetPose, Base);
    Result.Position = FMath::Lerp(CurrentSourcePose.Position, CurrentTargetPose.Position, Shape);
    return Result;
}
```

This curve needs no cached data. The evaluator updates `RemainingTime` before calling the hook, so the example can derive `t` directly.

### Unit test (no PCM required)

One of the design benefits of the pose-only contract is that transitions are trivially testable in isolation:

```cpp
IMPLEMENT_SIMPLE_AUTOMATION_TEST(
    FBounceTransitionTest,
    "ComposableCameraSystem.Transitions.Bounce",
    EAutomationTestFlags::EditorContext | EAutomationTestFlags::EngineFilter)

bool FBounceTransitionTest::RunTest(const FString& Parameters)
{
    auto* Transition = NewObject<UComposableCameraBounceTransition>();
    Transition->OvershootAmount = 0.3f;
    Transition->BounceFrequency = 1.0f;

    FComposableCameraTransitionInitParams Init;
    Init.CurrentSourcePose.Position = FVector(0, 0, 0);
    Init.PreviousSourcePose.Position = FVector(0, 0, 0);
    Init.DeltaTime = 1.0f / 60.0f;

    Transition->TransitionEnabled(Init);
    Transition->SetTransitionTime(1.0f);

    FComposableCameraPose Source; Source.Position = FVector(0, 0, 0);
    FComposableCameraPose Target; Target.Position = FVector(100, 0, 0);

    // Drive the blend manually at 60 fps for 1 second.
    FComposableCameraPose Last;
    double MaxX = 0.0;
    for (int32 Frame = 0; Frame < 60; ++Frame)
    {
        Last = Transition->Evaluate(1.0f / 60.0f, Source, Target);
        MaxX = FMath::Max(MaxX, Last.Position.X);
    }

    // The overshoot should push X past the target at some point.
    TestTrue(TEXT("overshoots target"), MaxX > 100.0f);
    // And by the end we should be exactly on the target.
    TestEqual(TEXT("settles on target"), Last.Position.X, 100.0, 0.5);
    return true;
}
```

Run it from **Session Frontend → Automation → ComposableCameraSystem.Transitions.Bounce**. Green means the transition behaves as designed.

### Wire it into the transition table

1. Create **Composable Camera System → Camera Transition Table** and open the [Routing Matrix](../user-guide/transitions-and-blending.md#authoring-the-transition-table).
2. Enable **Include All Project Camera Types**. Create a directed rule from `CT_ThirdPersonFollow` to `CT_StatueOrbit`.
3. In **Rules & Details**, replace the default Smooth transition with **Bounce & Settle**. Set `OvershootAmount = 0.35` and `TransitionTime = 1.2`.
4. Assign the table in **Project Settings → Plugins → Composable Camera System → Transition Table**. Confirm that the pair shows the bounce rule and check the reverse direction separately.

The exact pair scores 6. A tag query combined with an exact asset can raise the score. For wider routing use an explicit wildcard on one end. A matching table entry takes precedence over per-camera defaults.

### Polish tips

**Clamp shape near the endpoints.** If `OvershootAmount` is large and `BounceFrequency > 1`, the curve can briefly go below 0 near the start or above 1 near the end. Add `FMath::Clamp(Shape, -0.2f, 1.2f)` if you want bounded overshoot regardless of parameter values.

**Gameplay events.** Bind `OnTransitionCompleted` and `OnTransitionInterrupted` on the camera instance or player camera manager. Match the [event](../reference/api/structs/FComposableCameraTransitionEvent.md) to `OnTransitionStarted` by `TransitionId`. The evaluator's `OnTransitionFinishesDelegate` belongs to one evaluator and can be cleared on a copy. The [manager's notifications](../user-guide/transitions-and-blending.md#tracking-overlapping-blends) follow the blend across copies and run after evaluation. Keep transition-specific cleanup in the evaluator lifecycle.

### Common compile issues

- **`unresolved external symbol`** — check the `_API` macro on your class is spelled correctly (`COMPOSABLECAMERASYSTEM_API`).
- **`no matching function for call to 'BlendBy'`** — the helper lives on `FComposableCameraPose`. It's included transitively via `ComposableCameraTransitionBase.h`.
- **`UCLASS` spec rejected** — don't add `Abstract` on your concrete subclass; you inherit `DefaultToInstanced, EditInlineNew` from the base.

A new transition class is a reflection change, so Live Coding won't pick it up — you need a full editor restart after compiling.

---

*See also:* [Transitions Catalog](../reference/transitions.md) for the shipped set; [Concepts → Transitions](../user-guide/concepts/transitions.md) for the five-tier resolution chain and why the pose-only contract matters; [Custom Nodes](custom-nodes.md) if you need per-frame pose authoring rather than blending.
