
# FComposableCameraEvaluationCameraLifetime { #fcomposablecameraevaluationcameralifetime }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationCameraLifetime
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:20

One shared retirement token per camera instance, held by all of its evaluation leaves.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraEvaluationCameraLifetime`](#fcomposablecameraevaluationcameralifetime-1) `inline` `explicit` |  |
|  | [`~FComposableCameraEvaluationCameraLifetime`](#fcomposablecameraevaluationcameralifetime-2)  |  |

---

#### FComposableCameraEvaluationCameraLifetime { #fcomposablecameraevaluationcameralifetime-1 }

`inline` `explicit`

```cpp
inline explicit FComposableCameraEvaluationCameraLifetime(UComposableCameraInstance * InCamera)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:22

---

#### ~FComposableCameraEvaluationCameraLifetime { #fcomposablecameraevaluationcameralifetime-2 }

```cpp
~FComposableCameraEvaluationCameraLifetime()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:24

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`Camera`](#camera-2)  |  |

---

#### Camera { #camera-2 }

```cpp
TWeakObjectPtr< UComposableCameraInstance > Camera
```

Type: TWeakObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:27
