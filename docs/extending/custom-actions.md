# Custom Actions

Derive from `UComposableCameraActionBase` to run a temporary camera behavior before or after a camera or node tick. An action reads the pose and can write a new one. Use it for a one-shot move, timed turn, or pitch reset.

## When to write an action

Use an action when gameplay needs to trigger an effect for a frame, a fixed duration, or until a condition changes. Use a [modifier](custom-modifiers.md) to change an existing node's settings or a [node](custom-nodes.md) to add a permanent graph step.

## The action contract

Every action subclass has two overridable hooks:

- **`CanExecute(DeltaTime, CurrentPose) → bool`** checks a `Condition` action against the executing camera's pose. Return `false` to end the action. During a blend, a persistent action checks the running camera's pose.
- **`OnExecute(DeltaTime, CurrentPose, OutPose)`** receives the pose at the selected tick phase and writes its result to `OutPose`.

Both are `BlueprintNativeEvent`s, so they work in C++ and Blueprint.

## Execution timing

Each action declares when it runs relative to the camera tick via `ExecutionType`:

| Value | When it runs |
|---|---|
| `PreCameraTick` | Before the camera's node chain evaluates |
| `PreNodeTick` / `PostNodeTick` | Before or after a node matching `TargetNodeClass` exactly |
| `PostCameraTick` | After the camera's node chain evaluates |

Most actions use `PostCameraTick` — they layer on top of whatever the node chain produces. Use `PreCameraTick` when you want the node chain to correct after your action (e.g. the action sets a rough rotation, and the node chain's `LookAtNode` refines it).

## Expiration types

Actions expire through one or more of these modes (combinable as a bitmask):

| Flag | Behavior |
|---|---|
| `Instant` | Runs for exactly one frame, then expires |
| `Duration` | Runs for `Duration` seconds, then expires |
| `Manual` | Runs indefinitely until you call `ExpireAction()` from code |
| `Condition` | Runs until `CanExecute()` returns `false` |

Combine flags for "whichever comes first" behavior — `Duration | Condition` means the action expires when either the timer runs out or the condition fails.

## Camera-scoped vs. persistent

`bOnlyForCurrentCamera` controls which cameras the action can affect. Both **Add Camera Action** and the Blueprint library's `AddAction` default to `false`.

- **Camera-scoped** (`true`) binds the action to the current camera. It can still run on that camera as it blends out.
- **Persistent** (`false`) also binds the action to incoming cameras, so the effect follows a camera switch.

Multiple instances of one class can run at once unless the incoming action requests `bExclusiveByClass`. Keep the returned instance if you need to remove that specific action.

## C++ authoring

The action below turns toward a target at a constant speed, then stops when it reaches the angle tolerance or runs out of time.

```cpp
// LookAtTargetAction.h
#pragma once

#include "CoreMinimal.h"
#include "Actions/ComposableCameraActionBase.h"
#include "LookAtTargetAction.generated.h"

/**
 * Smoothly rotates the camera to face a world target over
 * the action's duration. Expires early if the rotation is
 * within AngleTolerance degrees of the target direction.
 */
UCLASS(meta = (DisplayName = "Look At Target"))
class YOURPROJECT_API ULookAtTargetAction
    : public UComposableCameraActionBase
{
    GENERATED_BODY()

public:
    ULookAtTargetAction();

    /** World-space position to look at. */
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Look At")
    FVector TargetLocation = FVector::ZeroVector;

    /** Interpolation speed (degrees per second). */
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Look At",
              meta = (ClampMin = "10.0", ClampMax = "720.0"))
    float RotationSpeed = 180.0f;

    /** If the remaining angle is below this, expire early. */
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Look At",
              meta = (ClampMin = "0.1", ClampMax = "10.0"))
    float AngleTolerance = 1.5f;

protected:
    virtual bool CanExecute_Implementation(
        float DeltaTime,
        const FComposableCameraPose& CurrentPose) override;

    virtual void OnExecute_Implementation(
        float DeltaTime,
        const FComposableCameraPose& CurrentPose,
        FComposableCameraPose& OutPose) override;
};
```

```cpp
// LookAtTargetAction.cpp
#include "Actions/LookAtTargetAction.h"
#include "Cameras/ComposableCameraCameraBase.h"

ULookAtTargetAction::ULookAtTargetAction()
{
    // Run after the camera's node chain has produced its pose.
    ExecutionType = EComposableCameraActionExecutionType::PostCameraTick;

    // Expire when either the timer runs out OR CanExecute returns false.
    ExpirationType = static_cast<uint8>(EComposableCameraActionExpirationType::Duration
                   | EComposableCameraActionExpirationType::Condition);

    // Default duration — callers can override before or after AddAction.
    Duration = 1.5f;
}

bool ULookAtTargetAction::CanExecute_Implementation(
    float DeltaTime,
    const FComposableCameraPose& CurrentPose)
{
    const FVector ToTarget =
        (TargetLocation - CurrentPose.Position).GetSafeNormal();
    const FVector Forward =
        CurrentPose.Rotation.Vector();

    const float AngleDeg =
        FMath::RadiansToDegrees(FMath::Acos(
            FMath::Clamp(FVector::DotProduct(Forward, ToTarget),
                         -1.0, 1.0)));

    // Keep running if we haven't reached the tolerance yet.
    return AngleDeg > AngleTolerance;
}

void ULookAtTargetAction::OnExecute_Implementation(
    float DeltaTime,
    const FComposableCameraPose& CurrentPose,
    FComposableCameraPose& OutPose)
{
    OutPose = CurrentPose;

    const FRotator DesiredRotation =
        (TargetLocation - CurrentPose.Position).Rotation();

    OutPose.Rotation = FMath::RInterpConstantTo(
        CurrentPose.Rotation, DesiredRotation, DeltaTime, RotationSpeed);
}
```

Two things to note:

- `CanExecute` fires every frame because the expiration type includes `Condition`. When it returns `false`, the action is expired immediately — even if the `Duration` timer hasn't run out yet.
- `OnExecute` uses `FMath::RInterpConstantTo` for a constant angular-velocity turn. For an ease-in/ease-out feel, swap to `FMath::RInterpTo` (exponential decay) or use `FQuat::Slerp` with a custom alpha curve.

## Blueprint authoring

The base class is `Blueprintable`, so the same action is achievable without C++:

1. Content Browser → right-click → Blueprint Class → `ComposableCameraActionBase`. Name it `BP_LookAtTargetAction`.
2. In Class Defaults, set `ExecutionType = PostCameraTick`, `ExpirationType = Duration | Condition`, `Duration = 1.5`.
3. Add variables: `TargetLocation` (Vector), `RotationSpeed` (Float, default 180), `AngleTolerance` (Float, default 1.5).
4. Override **Can Execute** — compute the angle, return `AngleDeg > AngleTolerance`.
5. Override **On Execute** — compute the desired rotation, interpolate, write `OutPose`.

## Triggering from gameplay

Wire `AddAction` and configure the returned instance:

```
On Item Picked Up (or On Enemy Spotted, etc.)
  └─> Get Composable Camera Player Camera Manager (Index 0) ─┐
  └─> Add Action
        PCM:                    ↑
        Action Class:           LookAtTargetAction
        bOnlyForCurrentCamera:  true
      └─> (return value) Cast to LookAtTargetAction
          └─> Set Target Location = (item/enemy world position)
          └─> Set Duration = 1.0
```

Set the returned action instance's properties after creation. To tune defaults in an asset, use **Add Camera Action** with an [Action asset](../user-guide/blueprint-api.md#asset-backed-actions-and-modifiers).

## Folder placement

| File | Location |
|---|---|
| Action class header | `Source/ComposableCameraSystem/Public/Actions/MyAction.h` |
| Action class source | `Source/ComposableCameraSystem/Private/Actions/MyAction.cpp` |

For project-side actions, mirror the `Public/Actions` / `Private/Actions` layout in your project module.

## Hot-path rule

`OnExecute` runs once per frame per active action. Keep it allocation-free: no `FString::Printf`, no dynamic array growth, no `NewObject`. Cache any expensive state in the constructor or when properties are set.

`CanExecute` also runs every frame when condition-based expiration is active. The same constraint applies.

## Verifying with debug tools

Open `showdebug camera` during PIE while the action is active. Under **Camera Actions**, you should see:

```
Camera Actions
    LookAtTargetAction (camera-scoped)
```

Enable `CCS.Debug.Panel 1` and watch **Actions · Patches · Logs**. The action disappears when it expires.

## Tuning tips

- **Turn feels too mechanical.** `RInterpConstantTo` produces constant-speed rotation. Switch to `FMath::RInterpTo` with a speed of `~6.0` for an exponential-decay feel (fast start, slow settle). Or use `FQuat::Slerp` with a custom alpha curve for full control.
- **Camera fights the node chain.** The action runs `PostCameraTick`, so it writes *after* the node chain. If the node chain includes a `LookAtNode` with a hard constraint, the next frame's node chain will snap the rotation back. Either soften the `LookAtNode` constraint during the action, or set `ExecutionType = PreCameraTick` so the action runs first and the node chain corrects after.
- **Want the turn to survive a camera switch.** Set `bOnlyForCurrentCamera = false`. Be aware that a persistent action keeps rotating even on cameras that don't expect it.
- **Need to cancel a specific action early.** Pass the returned instance to `RemoveActionInstance`. The class-based `ExpireAction` targets one matching action and requires the `Manual` flag.

## Common pitfalls

- **Action doesn't run.** If `AddAction` returns `nullptr`, check the camera manager and action class. An action using `Duration` needs a positive duration when registered.
- **Camera snaps back after the action finishes.** The node chain's `LookAtNode` or `ControlRotateNode` immediately reasserts its rotation on the next frame. This is expected — the action is a temporary overlay, not a permanent change.
- **Action doesn't expire when `CanExecute` returns false.** `ExpirationType` doesn't include `Condition`. The condition check only fires if the `Condition` flag is set in the bitmask.
- **Persistent action keeps rotating on a cutscene camera.** `bOnlyForCurrentCamera = false` means the action survives camera switches. Set it to `true` unless you explicitly need cross-camera persistence.

---

*See also:* [Camera Actions](../user-guide/camera-actions.md) for the full user-guide walkthrough; [Actions API R
