
# FComposableCameraAnchorTargetWeight { #fcomposablecameraanchortargetweight }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FComposableCameraAnchorTargetWeight
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:167

One entry in [`FComposableCameraAnchorSpec::WeightedTargets`](FComposableCameraAnchorSpec.md#weightedtargets): a target index + non-negative weight. Used when AnchorMode == WeightedWorldCentroid.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`TargetIndex`](#targetindex-1)  | Index into the owning Shot's Targets array. |
| `float` | [`Weight`](#weight)  | Weight in [0, 1]. Entries with Weight == 0 are silently dropped. Only ratios matter in the centroid math, [0, 1] keeps Details intent readable (consistent with the other Weight fields on FShotTarget). |

---

#### TargetIndex { #targetindex-1 }

```cpp
int32 TargetIndex = 0
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:173

Index into the owning Shot's Targets array.

---

#### Weight { #weight }

```cpp
float Weight = 1.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:180

Weight in [0, 1]. Entries with Weight == 0 are silently dropped. Only ratios matter in the centroid math, [0, 1] keeps Details intent readable (consistent with the other Weight fields on FShotTarget).
