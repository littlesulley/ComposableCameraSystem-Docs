# FComposableCameraIndoorLayerQueryResult { #fcomposablecameraindoorlayerqueryresult }

```cpp
#include <ComposableCameraIndoorSurfaceTypes.h>
```

Blueprint-visible result for an indoor layer query.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGuid` | [`LayerId`](#layerid) | Winning layer id. |
| `FName` | [`LayerName`](#layername) | Winning layer name. |
| `int32` | [`Priority`](#priority) | Winning layer priority. |
| `TObjectPtr< UComposableCameraIndoorProfile >` | [`Profile`](#profile) | Profile assigned to the winning layer. |
| `FVector` | [`SurfacePosition`](#surfaceposition) | World-space surface hit position. |
| `double` | [`VerticalDistance`](#verticaldistance) | Query distance from origin to surface. |

---

#### LayerId { #layerid }

```cpp
FGuid LayerId
```

---

#### LayerName { #layername }

```cpp
FName LayerName = NAME_None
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

#### SurfacePosition { #surfaceposition }

```cpp
FVector SurfacePosition = FVector::ZeroVector
```

---

#### VerticalDistance { #verticaldistance }

```cpp
double VerticalDistance = 0.0
```
