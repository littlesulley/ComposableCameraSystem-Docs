# FComposableCameraIndoorLayerDefinition { #fcomposablecameraindoorlayerdefinition }

```cpp
#include <ComposableCameraIndoorSurfaceTypes.h>
```

Layer metadata for an indoor surface document.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid) | Stable authoring identity generated and maintained by the indoor-layer tool. |
| `FName` | [`Name`](#name) | User-facing layer name. |
| `int32` | [`Priority`](#priority) | Higher value wins when layers occupy the same surface. |
| `TObjectPtr< UComposableCameraIndoorProfile >` | [`Profile`](#profile) | Modifier profile applied while standing on this layer. |
| `FLinearColor` | [`DebugColor`](#debugcolor) | Overlay color. |
| `bool` | [`bEnabled`](#benabled) | Disabled layers are ignored by query and preview resolution. |

---

#### LayerId { #layerid }

```cpp
FGuid LayerId
```

---

#### Name { #name }

```cpp
FName Name = TEXT("Indoor Layer")
```

---

#### Priority { #priority }

```cpp
int32 Priority = 0
```

---

#### Profile { #profile }

```cpp
TObjectPtr< UComposableCameraIndoorProfile > Profile
```

---

#### DebugColor { #debugcolor }

```cpp
FLinearColor DebugColor = FLinearColor(0.1f, 0.65f, 1.0f, 0.5f)
```

---

#### bEnabled { #benabled }

```cpp
bool bEnabled = true
```
