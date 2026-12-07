
# FComposableCameraScreenSpaceTranslationParams { #fcomposablecamerascreenspacetranslationparams }

```cpp
#include <ComposableCameraScreenSpacePivotNode.h>
```

```cpp
struct FComposableCameraScreenSpaceTranslationParams
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:35

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`CameraDistance`](#cameradistance)  |  |
| TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) > | [`XInterpolator`](#xinterpolator)  |  |
| TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) > | [`YInterpolator`](#yinterpolator)  |  |
| TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) > | [`ZInterpolator`](#zinterpolator)  |  |

---

#### CameraDistance { #cameradistance }

```cpp
double CameraDistance { 300. }
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:41

---

#### XInterpolator { #xinterpolator }

```cpp
TObjectPtr< UComposableCameraInterpolatorBase > XInterpolator { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:45

---

#### YInterpolator { #yinterpolator }

```cpp
TObjectPtr< UComposableCameraInterpolatorBase > YInterpolator { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:49

---

#### ZInterpolator { #zinterpolator }

```cpp
TObjectPtr< UComposableCameraInterpolatorBase > ZInterpolator { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInterpolatorBase`](../interpolators/UComposableCameraInterpolatorBase.md#ucomposablecamerainterpolatorbase) >

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraScreenSpacePivotNode.h:53
