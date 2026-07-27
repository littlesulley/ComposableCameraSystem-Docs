# FComposableCameraMeshLayerDefinition { #fcomposablecamerameshlayerdefinition }

```cpp
#include <ComposableCameraMeshSurfaceTypes.h>
```

Layer metadata for a mesh surface document.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid) | Stable authoring identity generated and maintained by the mesh-layer tool. |
| `FName` | [`Name`](#name) | User-facing layer name. |
| `int32` | [`Priority`](#priority) | Higher value wins when layers occupy the same surface. |
| `TObjectPtr< UComposableCameraMeshProfile >` | [`Profile`](#profile) | Modifier profile applied while standing on this layer. |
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
FName Name = TEXT("Mesh Layer")
```

---

#### Priority { #priority }

```cpp
int32 Priority = 0
```

---

#### Profile { #profile }

```cpp
TObjectPtr< UComposableCameraMeshProfile > Profile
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
