
# FComposableCameraLensViewConfig { #fcomposablecameralensviewconfig }

```cpp
#include <ComposableCameraEvaluator.h>
```

```cpp
struct FComposableCameraLensViewConfig
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:36

Lightweight lens / aspect-ratio configuration previously stored only on UCameraComponent. Allows pure Actor-less [FComposableCameraEvaluator](FComposableCameraEvaluator.md#fcomposablecameraevaluator) instances to run FOV, ScreenSpacePivot, ScreenSpaceConstraints, and ViewTargetProxy nodes identically to ACameraActor-backed cameras.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`AspectRatio`](#aspectratio)  |  |
| `float` | [`PostProcessBlendWeight`](#postprocessblendweight)  |  |
| `bool` | [`bConstrainAspectRatio`](#bconstrainaspectratio-2)  |  |
| `bool` | [`bOverrideAspectRatioAxisConstraint`](#boverrideaspectratioaxisconstraint-1)  |  |
| `TEnumAsByte< EAspectRatioAxisConstraint >` | [`AspectRatioAxisConstraint`](#aspectratioaxisconstraint-2)  |  |

---

#### AspectRatio { #aspectratio }

```cpp
float AspectRatio = 1.777778f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:38

---

#### PostProcessBlendWeight { #postprocessblendweight }

```cpp
float PostProcessBlendWeight = 1.0f
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:39

---

#### bConstrainAspectRatio { #bconstrainaspectratio-2 }

```cpp
bool bConstrainAspectRatio = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:40

---

#### bOverrideAspectRatioAxisConstraint { #boverrideaspectratioaxisconstraint-1 }

```cpp
bool bOverrideAspectRatioAxisConstraint = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:41

---

#### AspectRatioAxisConstraint { #aspectratioaxisconstraint-2 }

```cpp
TEnumAsByte< EAspectRatioAxisConstraint > AspectRatioAxisConstraint = AspectRatio_MaintainYFOV
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluator.h:42
