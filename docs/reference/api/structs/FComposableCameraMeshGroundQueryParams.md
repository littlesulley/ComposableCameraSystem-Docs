
# FComposableCameraMeshGroundQueryParams { #fcomposablecamerameshgroundqueryparams }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshGroundQueryParams
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:251

Matches saved Layer geometry to a ground hit supplied by business code. Does not trace the scene.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`SurfaceTolerance`](#surfacetolerance)  | Maximum absolute world-Z separation between GroundHit.ImpactPoint and each Layer's exact triangle hit, in cm. Zero requires an exact height match. |
| `double` | [`ExitSurfaceTolerance`](#exitsurfacetolerance)  | Optional wider world-Z retention tolerance for already-active Layers during UpdateMeshLayers, preventing stair/grate step flicker. Values <= SurfaceTolerance use SurfaceTolerance. |
| `double` | [`XYHysteresisMargin`](#xyhysteresismargin)  | Optional horizontal XY retention margin (in cm) for already-active Layers during UpdateMeshLayers, preventing polygon-edge boundary flicker. Zero disables XY hysteresis. |

---

#### SurfaceTolerance { #surfacetolerance }

```cpp
double SurfaceTolerance = 5.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:257

Maximum absolute world-Z separation between GroundHit.ImpactPoint and each Layer's exact triangle hit, in cm. Zero requires an exact height match.

---

#### ExitSurfaceTolerance { #exitsurfacetolerance }

```cpp
double ExitSurfaceTolerance = 0.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:261

Optional wider world-Z retention tolerance for already-active Layers during UpdateMeshLayers, preventing stair/grate step flicker. Values <= SurfaceTolerance use SurfaceTolerance.

---

#### XYHysteresisMargin { #xyhysteresismargin }

```cpp
double XYHysteresisMargin = 0.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:265

Optional horizontal XY retention margin (in cm) for already-active Layers during UpdateMeshLayers, preventing polygon-edge boundary flicker. Zero disables XY hysteresis.
