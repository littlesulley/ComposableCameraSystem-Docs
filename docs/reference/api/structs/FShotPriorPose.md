
# FShotPriorPose { #fshotpriorpose }

```cpp
#include <ComposableCameraShotSolver.h>
```

```cpp
struct FShotPriorPose
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:34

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

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:36

---

#### Rotation { #rotation-7 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:37

---

#### LastDistance { #lastdistance }

```cpp
float LastDistance = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:38

---

#### LastFOV { #lastfov }

```cpp
float LastFOV = -1.f
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:39

---

#### LastRoll { #lastroll }

```cpp
float LastRoll = TNumericLimits<float>::Max()
```

Defined in Source/ComposableCameraSystem/Public/Math/ComposableCameraShotSolver.h:40
