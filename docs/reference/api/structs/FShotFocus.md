
# FShotFocus { #fshotfocus }

```cpp
#include <ComposableCameraShot.h>
```

```cpp
struct FShotFocus
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:618

Focus layer. Decides focus distance. Independent of Position / Rotation / FOV.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EShotFocusMode`](../enumerations/Enumerations.md#eshotfocusmode) | [`Mode`](#mode-1)  |  |
| `float` | [`ManualDistance`](#manualdistance)  | Used iff Mode == Manual. |
| [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec) | [`FocusAnchor`](#focusanchor)  | Used iff Mode == FollowCustomAnchor. Lets the focus point follow a third world point distinct from Placement / Aim. Resolved from the Shot's Targets list (or a fixed world point) via [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec). |

---

#### Mode { #mode-1 }

```cpp
EShotFocusMode Mode = EShotFocusMode::FollowAimAnchor
```

Type: [`EShotFocusMode`](../enumerations/Enumerations.md#eshotfocusmode)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:623

---

#### ManualDistance { #manualdistance }

```cpp
float ManualDistance = 200.f
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:628

Used iff Mode == Manual.

---

#### FocusAnchor { #focusanchor }

```cpp
FComposableCameraAnchorSpec FocusAnchor
```

Type: [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShot.h:636

Used iff Mode == FollowCustomAnchor. Lets the focus point follow a third world point distinct from Placement / Aim. Resolved from the Shot's Targets list (or a fixed world point) via [`FComposableCameraAnchorSpec`](FComposableCameraAnchorSpec.md#fcomposablecameraanchorspec).
