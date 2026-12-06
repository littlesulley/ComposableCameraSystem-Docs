# Actor Input Sources

`EComposableCameraActorInputSource` tells a node where to find its actor.

| Value | Meaning |
|---|---|
| `ExplicitActor` | Read the node's actor field, such as `PivotActor`, `RotationInputActor`, `LookAtActor`, or `PrimaryActor`. |
| `ControllerControlledPawn` | Read the pawn possessed by the player controller that owns the camera manager. |

With `ControllerControlledPawn`, Details hides the explicit actor picker. If there is no owning camera manager, nodes with a world context can fall back to the world's first player controller. If the controller or pawn is missing, the node uses its usual missing-actor fallback.

## Where It Applies

| Node | Source field | Explicit actor field |
|---|---|---|
| `ReceivePivotActorNode` | `PivotActorSource` | `PivotActor` |
| `CollisionPushNode` | `PivotActorSource` | `PivotActor` |
| `ControlRotateNode` | `RotationInputActorSource` | `RotationInputActor` |
| `FocusPullNode` | `PivotActorSource` | `PivotActor` |
| `HitchcockZoomNode` | `PivotActorSource` | `PivotActor` |
| `LookAtNode` | `LookAtActorSource` | `LookAtActor` |
| `OcclusionFadeNode` | `PivotActorSource` | `PivotActor` |
| `PivotOffsetNode` | `ActorForLocalSpaceSource` | `ActorForLocalSpace` |
| `PivotLookAheadNode` | `VelocityActorSource` | `VelocityActor` |
| `LockOnAimPointNode` | `FollowActorSource`, `AimActorSource` | `FollowActor`, `AimActor` |
| `PivotRotateNode` | `PivotActorSource` | `PivotActor` |
| `RelativeFixedPoseNode` | `RelativeActorSource` | `RelativeActor` |
| `RotationConstraints` | `ActorForYawConstrainSource`, `ActorForPitchConstrainSource` | `ActorForYawConstrain`, `ActorForPitchConstrain` |
| `SetRotationNode` / `BeginPlaySetRotationNode` | `RotationActorSource`, `FirstActorSource`, `SecondActorSource` | `RotationActor`, `FirstActor`, `SecondActor` |
| `ComputePositionBetweenActorsNode` | `FirstActorSource`, `SecondActorSource` | `FirstActor`, `SecondActor` |
| `ScreenSpaceConstraintsNode` | `PivotActorSource` | `PivotActor` |
| `ScreenSpacePivotNode` | `PivotActorSource` | `PivotActor` |
| `SpiralNode` | `PivotActorSource` | `PivotActor` |
| `SplineNode` | `ClosestMoveMethodPivotActorSource` | `ClosestMoveMethodPivotActor` |
| `AutoRotateNode` | `PrimaryActorSource` | `PrimaryActor` |

## Choosing a Source

Use `ControllerControlledPawn` for local-player follow cameras. The camera asset can find the pawn without an exposed actor parameter.

Use `ExplicitActor` to follow a specific actor, such as an AI subject or a Sequencer binding. Sequencer can preview or scrub a shot without a gameplay controller.

Existing assets keep `ExplicitActor` by default, so previously authored pins and exposed parameters keep working. To simplify a gameplay camera, set the source field to `Controller Controlled Pawn`, remove the now-unused explicit actor pin or exposed variable, and rebuild the asset.
