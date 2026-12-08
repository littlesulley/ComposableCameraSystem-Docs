
# FComposableCameraEvaluationTreeLeafNodeWrapper { #fcomposablecameraevaluationtreeleafnodewrapper }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTreeLeafNodeWrapper
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:53

Leaf node wrapper: wraps a single running camera.

No per-wrapper memoization is kept here. Multiple TSharedPtrs may point at the SAME Leaf-wrapped node (that's exactly what makes the evaluation graph a DAG under the snapshot-RefLeaf scheme) but they all call into the same [`UComposableCameraInstance::TickCamera`](../uobjects-other/UComposableCameraInstance.md#tickcamera), which itself short-circuits on `LastTickedFrameCounter == GFrameCounter` and returns the cached pose without re-walking the node chain. Caching at that layer is authoritative for any caller.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`RunningCamera`](#runningcamera-3)  |  |
| TSharedPtr< [`FComposableCameraEvaluationCameraLifetime`](FComposableCameraEvaluationCameraLifetime.md#fcomposablecameraevaluationcameralifetime) > | [`CameraLifetime`](#cameralifetime)  |  |
| `bool` | [`bFrozen`](#bfrozen)  | When true, Evaluate returns the camera's cached pose without ticking it. |

---

#### RunningCamera { #runningcamera-3 }

```cpp
TObjectPtr< UComposableCameraInstance > RunningCamera { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:58

---

#### CameraLifetime { #cameralifetime }

```cpp
TSharedPtr< FComposableCameraEvaluationCameraLifetime > CameraLifetime
```

Type: TSharedPtr< [`FComposableCameraEvaluationCameraLifetime`](FComposableCameraEvaluationCameraLifetime.md#fcomposablecameraevaluationcameralifetime) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:59

---

#### bFrozen { #bfrozen }

```cpp
bool bFrozen { false }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:62

When true, Evaluate returns the camera's cached pose without ticking it.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraEvaluationTreeLeafNodeWrapper`](#fcomposablecameraevaluationtreeleafnodewrapper-1)  | Defaulted constructor. |
|  | [`FComposableCameraEvaluationTreeLeafNodeWrapper`](#fcomposablecameraevaluationtreeleafnodewrapper-2) `explicit` |  |
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-11)  |  |
| `void` | [`EvaluateInto`](#evaluateinto-4)  |  |

---

#### FComposableCameraEvaluationTreeLeafNodeWrapper { #fcomposablecameraevaluationtreeleafnodewrapper-1 }

```cpp
FComposableCameraEvaluationTreeLeafNodeWrapper() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:55

Defaulted constructor.

---

#### FComposableCameraEvaluationTreeLeafNodeWrapper { #fcomposablecameraevaluationtreeleafnodewrapper-2 }

`explicit`

```cpp
explicit FComposableCameraEvaluationTreeLeafNodeWrapper(UComposableCameraInstance * InCamera, bool bInFrozen = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:56

---

#### Evaluate { #evaluate-11 }

```cpp
FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:64

---

#### EvaluateInto { #evaluateinto-4 }

```cpp
void EvaluateInto(float DeltaTime, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:65
