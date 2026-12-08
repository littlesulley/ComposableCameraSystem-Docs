
# FShotSolveContext { #fshotsolvecontext }

```cpp
#include <ComposableCameraShotSolver.h>
```

```cpp
struct FShotSolveContext
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:17

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`ViewportAspectRatio`](#viewportaspectratio)  |  |
| `float` | [`PreviousFrameFOV`](#previousframefov)  |  |
| `bool` | [`bLogWarnings`](#blogwarnings)  | Suppresses per-frame solver UE_LOG warnings when caller throttles or renders UI diagnostics. |

---

#### ViewportAspectRatio { #viewportaspectratio }

```cpp
float ViewportAspectRatio = 16.f / 9.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:19

---

#### PreviousFrameFOV { #previousframefov }

```cpp
float PreviousFrameFOV = 79.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:20

---

#### bLogWarnings { #blogwarnings }

```cpp
bool bLogWarnings = true
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:22

Suppresses per-frame solver UE_LOG warnings when caller throttles or renders UI diagnostics.
