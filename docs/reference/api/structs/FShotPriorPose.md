
# FShotPriorPose { #fshotpriorpose }

```cpp
#include <ComposableCameraShotSolver.h>
```

```cpp
struct FShotPriorPose
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:36

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Position`](#position-5)  |  |
| `FRotator` | [`Rotation`](#rotation-7)  |  |
| `float` | [`LastDistance`](#lastdistance)  |  |
| `float` | [`LastFOV`](#lastfov)  |  |
| `float` | [`LastRoll`](#lastroll)  |  |

---

#### Position { #position-5 }

```cpp
FVector Position = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:38

---

#### Rotation { #rotation-7 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:39

---

#### LastDistance { #lastdistance }

```cpp
float LastDistance = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:40

---

#### LastFOV { #lastfov }

```cpp
float LastFOV = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:41

---

#### LastRoll { #lastroll }

```cpp
float LastRoll = TNumericLimits<float>::Max()
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:42
