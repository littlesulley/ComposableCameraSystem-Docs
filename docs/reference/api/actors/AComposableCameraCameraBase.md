
# AComposableCameraCameraBase { #acomposablecameracamerabase }

```cpp
#include <ComposableCameraCameraBase.h>
```

```cpp
class AComposableCameraCameraBase
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:304

> **Inherits:** `ACameraActor`
> **Subclassed by:** [`AComposableCameraGeneralThirdPersonCamera`](AComposableCameraGeneralThirdPersonCamera.md#acomposablecamerageneralthirdpersoncamera)

Legacy CDO-only camera class schema retained strictly so pre-TypeAsset camera Blueprints on disk deserialize cleanly and can be lowered into [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) via BuildFromCameraClass.

Runtime NEVER spawns [AComposableCameraCameraBase](#acomposablecameracamerabase) actors; all Gameplay, Patch, Sequencer, Mixing, and Transition cameras evaluate exclusively through [FComposableCameraEvaluator](../structs/FComposableCameraEvaluator.md#fcomposablecameraevaluator) / [UComposableCameraInstance](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGameplayTagContainer` | [`CameraTags`](#cameratags-1)  |  |
| `FGameplayTag` | [`CameraTag`](#cameratag-1)  |  |
| TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) > | [`EnterTransition`](#entertransition-2)  |  |
| `bool` | [`bDefaultPreserveCameraPose`](#bdefaultpreservecamerapose-1)  |  |
| TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > > | [`CameraNodes`](#cameranodes)  |  |
| TArray< TObjectPtr< [`UComposableCameraComputeNodeBase`](../uobjects-other/UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) > > | [`ComputeNodes`](#computenodes)  |  |

---

#### CameraTags { #cameratags-1 }

```cpp
FGameplayTagContainer CameraTags
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:313

---

#### CameraTag { #cameratag-1 }

```cpp
FGameplayTag CameraTag {}
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:317

---

#### EnterTransition { #entertransition-2 }

```cpp
TObjectPtr< UComposableCameraTransitionBase > EnterTransition
```

Type: TObjectPtr< [`UComposableCameraTransitionBase`](../transitions/UComposableCameraTransitionBase.md#ucomposablecameratransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:320

---

#### bDefaultPreserveCameraPose { #bdefaultpreservecamerapose-1 }

```cpp
bool bDefaultPreserveCameraPose { true }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:323

---

#### CameraNodes { #cameranodes }

```cpp
TArray< TObjectPtr< UComposableCameraCameraNodeBase > > CameraNodes
```

Type: TArray< TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > >

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:326

---

#### ComputeNodes { #computenodes }

```cpp
TArray< TObjectPtr< UComposableCameraComputeNodeBase > > ComputeNodes
```

Type: TArray< TObjectPtr< [`UComposableCameraComputeNodeBase`](../uobjects-other/UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) > >

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:329

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`AComposableCameraCameraBase`](#acomposablecameracamerabase-1)  |  |

---

#### AComposableCameraCameraBase { #acomposablecameracamerabase-1 }

```cpp
AComposableCameraCameraBase(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:310
