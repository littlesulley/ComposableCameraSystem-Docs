# Impulse System

A level volume can push the camera while it overlaps. Place an `AComposableCameraImpulseSphere` or `AComposableCameraImpulseBox`, give it a force curve, and add `UComposableCameraImpulseResolutionNode` to the camera graph.

Typical uses:

- **Wind tunnels** — a long box with constant axial force pushes the camera sideways as the player runs through.
- **Explosive shockwaves** — a short-lived sphere spawned at the explosion origin with a strong, quickly-decaying force.
- **Environmental hazards** — magnetic fields, gravity wells, supernatural "pushback" zones in boss arenas.

The resolution node samples nearby shapes every frame. For a discrete event that selects nearby local cameras once and adjusts strength as those cameras move, see [World shakes](camera-patches.md#world-shakes).

## Architecture

```mermaid
flowchart TB
    subgraph Shapes["Shape actors (implement <b>IComposableCameraImpulseShapeInterface</b>)"]
        direction LR
        Sphere[AComposableCameraImpulseSphere]
        Box[AComposableCameraImpulseBox]
    end
    Shapes --> Overlap["10 cm sphere query at camera position"]
    Overlap --> Node["<b>UComposableCameraImpulseResolutionNode</b>"]
    Manual["Explicitly registered shapes"] --> Node
    Node -->|"per frame"| Result["accumulated force → velocity → camera offset"]
    classDef acc fill:#fff4e6,stroke:#d97706;
    classDef node fill:#e8f7ee,stroke:#0e9f6e;
    class Overlap acc;
    class Node node;
```

1. Each shape actor has a queryable primitive and implements `IComposableCameraImpulseShapeInterface`.
2. The node queries a sphere with a 10 cm radius at the incoming position plus its current impulse offset. It combines the results with explicitly registered shapes, counting each valid actor once.
3. The node sums their `GetForce(CameraPosition)` results, integrates velocity, optionally interpolates it and applies a damped positional offset. This works without a camera actor or a collision component on the camera.

## The shapes

### `AComposableCameraImpulseSphere`

A radial impulse source. Force points from the sphere's origin outward toward the camera — so the camera gets pushed *away* from the center. Force magnitude is sampled from `ForceCurve` indexed by distance to the center.

| Field | Type | Purpose |
|---|---|---|
| `Radius` | `float` (default 100) | Radius of the overlapping sphere component. Editing this in the editor auto-syncs the underlying `USphereComponent`. |
| `ForceCurve` | `FRuntimeFloatCurve` | Distance → force magnitude. Practically `F(0)` should be largest and `F(Radius)` should drop to zero. |

Add the sphere from **Place Actors** and tune it in Details. For custom force logic, implement the shape interface described below.

### `AComposableCameraImpulseBox`

The box uses its local axes, so rotating the actor changes the direction of its effect. `DistanceType` chooses the origin used to measure distance and force direction.

| `DistanceType` | What "origin" means for force computation |
|---|---|
| `BoxOrigin` | The box's center. Force radiates from the center like a sphere, just clipped to a box shape. |
| `XAxis` | The camera's position projected onto the box's X axis. Force points perpendicular to that axis — good for wind tunnels aligned along X. |
| `YAxis` | Same, projected onto the Y axis. |
| `ZAxis` | Same, projected onto the Z axis. |
| `XYPlane` | Projected onto the XY plane. Force pushes along Z — good for vertical updrafts. |
| `XZPlane` | Projected onto the XZ plane. Force pushes along Y. |
| `YZPlane` | Projected onto the YZ plane. Force pushes along X. |

| Field | Type | Purpose |
|---|---|---|
| `DistanceType` | `EComposableCameraImpulseBoxDistanceType` | How the reference origin is computed. See the table above. |
| `ForceCurve` | `FRuntimeFloatCurve` | Distance → force magnitude. Unlike the sphere there's no max-distance constraint — the camera is inside the box, and the curve decides how far along the axis/plane counts as "strong". |

Same `Placeable, NotBlueprintable` flags as the sphere. You resize the box via the `UBoxComponent` itself in the editor.

### `IComposableCameraImpulseShapeInterface` — writing your own shape

Implement the interface on an actor and enable query collision on its primitive. The resolution node discovers the shape during its world query.

The three required overrides:

```cpp
virtual FVector GetForce(const FVector& CameraPosition) = 0;
virtual FVector GetOrigin() = 0;
virtual AActor* GetSelf() = 0;
```

- `GetForce(CameraPosition)` — return the world-space force vector for the given camera position. Called every frame while the camera is inside.
- `GetOrigin()` — return the reference origin in world space. Used for debug visualization and some interpolation heuristics.
- `GetSelf()` — return `this`. Boilerplate because `IInterface` has no concept of the owning actor.

In C++, `AddImpulseShape(Actor)` and `RemoveImpulseShape(Actor)` also let you manage explicit registrations. A registered actor can contribute outside its collision volume, so limit its force by distance if needed.

## The node — `UComposableCameraImpulseResolutionNode`

The node is what turns "currently overlapping a shape" into "camera moves". It runs once per frame on the camera that owns it.

| Field | Type | Purpose |
|---|---|---|
| `VelocityDamping` | `float` (default 1.0) | Exponential decay rate for both velocity and offset. Larger values bring the camera back faster. Zero disables decay. |
| `Interpolator` | `UComposableCameraInterpolatorBase*` (instanced) | How the camera's velocity ramps toward the target. Typical choice: a spring-damper or IIR interpolator. |

A camera gets an impulse node through the graph editor like any other node — drop it into the camera type asset and wire it into the evaluation chain. You usually put it **after** the pose-producing nodes (pivot, offset, look-at) and **before** final constraints (collision push, screen-space constraints), so the impulse offset is clamped by collision if the shape would otherwise push the camera through a wall.

## Putting it together — a worked example

A fan in a corridor pushes the camera sideways as the player walks through.

1. **Place the box.** Drop `AComposableCameraImpulseBox` in the corridor. Size the `UBoxComponent` to cover the walkable volume. Set `DistanceType = XAxis` if the corridor runs along X. Set `ForceCurve` to `(0 → 500, 100 → 100)` — strongest near the axis, fading with distance.
2. **Author the camera.** In your camera type asset, add `UComposableCameraImpulseResolutionNode` into the evaluation chain, between your pose nodes and any `CollisionPushNode`. Set `VelocityDamping = 1.0` (start neutral), pick a spring-damper `Interpolator` with a moderate stiffness.
3. **Collision setup.** Enable query collision on the box. Make sure the camera's path runs through the volume.
4. **Test in PIE.** Walk through the corridor slightly off the box's center axis. The camera should drift away from the axis and ease back on exit.

If the camera snaps, try lowering the interpolator stiffness. If it stays still, look for the resolution node in [`showdebug camera`](../reference/debugging/showdebug.md) or the [Debug Panel](../reference/debugging/debug-panel.md) (`CCS.Debug.Panel 1`). If it's present, check query collision and the force curve. Otherwise, check the execution wiring.

## Limits and sharp edges

- **Volume boundaries.** The query sphere can touch a volume before the camera center enters it. Taper the force curve near the outer edge for a gradual onset.
- **Force is world-space.** Return a world-space vector from `GetForce`. Transform camera-relative directions in the shape.

## See also

- [`UComposableCameraImpulseResolutionNode`](../reference/api/nodes/UComposableCameraImpulseResolutionNode.md) — auto-generated field docs
- [`AComposableCameraImpulseSphere`](../reference/api/actors/AComposableCameraImpulseSphere.md), [`AComposableCameraImpulseBox`](../reference/api/actors/AComposableCameraImpulseBox.md)
- [`IComposableCameraImpulseShapeInterface`](../reference/api/interfaces/IComposableCameraImpulseShapeInterface.md)
