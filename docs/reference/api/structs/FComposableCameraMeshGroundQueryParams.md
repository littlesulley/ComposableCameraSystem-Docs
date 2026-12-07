
# FComposableCameraMeshGroundQueryParams { #fcomposablecamerameshgroundqueryparams }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

```cpp
struct FComposableCameraMeshGroundQueryParams
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:226

Matches saved Layer geometry to a ground hit supplied by business code. Does not trace the scene.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`SurfaceTolerance`](#surfacetolerance)  | Maximum absolute world-Z separation between GroundHit.ImpactPoint and each Layer's exact triangle hit, in cm. Zero requires an exact height match. |

---

#### SurfaceTolerance { #surfacetolerance }

```cpp
double SurfaceTolerance = 5.0
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshSurfaceTypes.h:232

Maximum absolute world-Z separation between GroundHit.ImpactPoint and each Layer's exact triangle hit, in cm. Zero requires an exact height match.
