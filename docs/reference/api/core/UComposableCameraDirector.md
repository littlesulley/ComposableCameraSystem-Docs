
# UComposableCameraDirector { #ucomposablecameradirector }

```cpp
#include <ComposableCameraDirector.h>
```

```cpp
class UComposableCameraDirector
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:20

> **Inherits:** `UObject`

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraDirector`](#ucomposablecameradirector-1)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCamera`](#activatenewcamera)  | Create and activate a camera. Returns this request's new camera only while it remains this tree's target; failure or a superseding callback returns nullptr. |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCameraWithReferenceSource`](#activatenewcamerawithreferencesource)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCameraFromTypeAsset`](#activatenewcamerafromtypeasset)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ActivateNewCameraFromTypeAssetWithReferenceSource`](#activatenewcamerafromtypeassetwithreferencesource)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ResumeCurrentCameraWithReferenceSource`](#resumecurrentcamerawithreferencesource)  |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`ReactivateCurrentCamera`](#reactivatecurrentcamera)  | Recreate the current camera; returns the new instance only if it remains the tree's target. |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate) `nodiscard` |  |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetRunningCamera`](#getrunningcamera) `const` `inline` | Get the currently running (target) camera in this Director's evaluation tree. |
| [`UComposableCameraEvaluationTree`](UComposableCameraEvaluationTree.md#ucomposablecameraevaluationtree) * | [`GetEvaluationTree`](#getevaluationtree) `const` `inline` | Read-only access to the director's evaluation tree. Intended for debug tooling (viewport debug transition walker, snapshot builders, tests). Returns the raw pointer. Do not cache it across activations, since the tree is torn down with the director. |
| [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) * | [`GetPatchManager`](#getpatchmanager) `const` `inline` | Access to this director's PatchManager. Owns active camera patches and applies them after the evaluation tree. |
| const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | [`GetLastEvaluatedPose`](#getlastevaluatedpose) `const` `inline` | Get the last evaluated (blended) pose from this Director. |
| const [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) & | [`GetPreviousEvaluatedPose`](#getpreviousevaluatedpose) `const` `inline` | Get the previous frame's evaluated (blended) pose from this Director. |
| `void` | [`DestroyAllCameras`](#destroyallcameras)  | Destroy all cameras in this Director's evaluation tree. Called when a context is popped. |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot) `const` | Populate the context snapshot's director-owned fields: RunningCameraDisplay, LastPose, and the flattened TreeNodes (via the evaluation tree). The ContextName / active / base / pending-destroy flags are populated by the caller ([UComposableCameraContextStack::BuildDebugSnapshot](UComposableCameraContextStack.md#builddebugsnapshot-1)) since only the stack knows its own structure. |

---

#### UComposableCameraDirector { #ucomposablecameradirector-1 }

```cpp
UComposableCameraDirector(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:25

---

#### ActivateNewCamera { #activatenewcamera }

```cpp
UComposableCameraInstance * ActivateNewCamera(AComposableCameraPlayerCameraManager * PlayerCameraManager, TSubclassOf< AComposableCameraCameraBase > CameraClass, UComposableCameraTransitionBase * TransitionInstance, const FComposableCameraActivateParams & ActivationParams, FOnCameraFinishConstructed OnPreBeginplayEvent)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:31

Create and activate a camera. Returns this request's new camera only while it remains this tree's target; failure or a superseding callback returns nullptr.

---

#### ActivateNewCameraWithReferenceSource { #activatenewcamerawithreferencesource }

```cpp
UComposableCameraInstance * ActivateNewCameraWithReferenceSource(AComposableCameraPlayerCameraManager * PlayerCameraManager, TSubclassOf< AComposableCameraCameraBase > CameraClass, UComposableCameraTransitionBase * TransitionInstance, const FComposableCameraActivateParams & ActivationParams, FOnCameraFinishConstructed OnPreBeginplayEvent, UComposableCameraDirector * SourceDirector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:38

---

#### ActivateNewCameraFromTypeAsset { #activatenewcamerafromtypeasset }

```cpp
UComposableCameraInstance * ActivateNewCameraFromTypeAsset(AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraTypeAsset * TypeAsset, const FComposableCameraParameterBlock & Parameters, UComposableCameraTransitionBase * TransitionInstance, const FComposableCameraActivateParams & ActivationParams)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:46

---

#### ActivateNewCameraFromTypeAssetWithReferenceSource { #activatenewcamerafromtypeassetwithreferencesource }

```cpp
UComposableCameraInstance * ActivateNewCameraFromTypeAssetWithReferenceSource(AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraTypeAsset * TypeAsset, const FComposableCameraParameterBlock & Parameters, UComposableCameraTransitionBase * TransitionInstance, const FComposableCameraActivateParams & ActivationParams, UComposableCameraDirector * SourceDirector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:53

---

#### ResumeCurrentCameraWithReferenceSource { #resumecurrentcamerawithreferencesource }

```cpp
UComposableCameraInstance * ResumeCurrentCameraWithReferenceSource(UComposableCameraTransitionBase * TransitionInstance, UComposableCameraDirector * SourceDirector, bool bFreezeSourceCamera = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:61

---

#### ReactivateCurrentCamera { #reactivatecurrentcamera }

```cpp
UComposableCameraInstance * ReactivateCurrentCamera(AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraTransitionBase * Transition, const FOnCameraFinishConstructed & LegacyOnPreBeginplayEvent = FOnCameraFinishConstructed())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:67

Recreate the current camera; returns the new instance only if it remains the tree's target.

---

#### Evaluate { #evaluate }

`nodiscard`

```cpp
[[nodiscard]] FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:72

---

#### GetRunningCamera { #getrunningcamera }

`const` `inline`

```cpp
inline UComposableCameraInstance * GetRunningCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:75

Get the currently running (target) camera in this Director's evaluation tree.

---

#### GetEvaluationTree { #getevaluationtree }

`const` `inline`

```cpp
inline UComposableCameraEvaluationTree * GetEvaluationTree() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:81

Read-only access to the director's evaluation tree. Intended for debug tooling (viewport debug transition walker, snapshot builders, tests). Returns the raw pointer. Do not cache it across activations, since the tree is torn down with the director.

---

#### GetPatchManager { #getpatchmanager }

`const` `inline`

```cpp
inline UComposableCameraPatchManager * GetPatchManager() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:85

Access to this director's PatchManager. Owns active camera patches and applies them after the evaluation tree.

---

#### GetLastEvaluatedPose { #getlastevaluatedpose }

`const` `inline`

```cpp
inline const FComposableCameraPose & GetLastEvaluatedPose() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:88

Get the last evaluated (blended) pose from this Director.

---

#### GetPreviousEvaluatedPose { #getpreviousevaluatedpose }

`const` `inline`

```cpp
inline const FComposableCameraPose & GetPreviousEvaluatedPose() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:91

Get the previous frame's evaluated (blended) pose from this Director.

---

#### DestroyAllCameras { #destroyallcameras }

```cpp
void DestroyAllCameras()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:94

Destroy all cameras in this Director's evaluation tree. Called when a context is popped.

---

#### BuildDebugSnapshot { #builddebugsnapshot }

`const`

```cpp
void BuildDebugSnapshot(FComposableCameraContextSnapshot & OutSnapshot) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:101

Populate the context snapshot's director-owned fields: RunningCameraDisplay, LastPose, and the flattened TreeNodes (via the evaluation tree). The ContextName / active / base / pending-destroy flags are populated by the caller ([UComposableCameraContextStack::BuildDebugSnapshot](UComposableCameraContextStack.md#builddebugsnapshot-1)) since only the stack knows its own structure.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects) `static` | Walk UObject references inside the non-UPROPERTY cached poses `LastEvaluatedPose` / `PreviousEvaluatedPose`. Both poses' embedded `FPostProcessSettings` carries TObjectPtr references to materials / textures / WeightedBlendables that would otherwise be GC-blind here (the poses are not reflected fields on this UObject). |

---

#### AddReferencedObjects { #addreferencedobjects }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:108

Walk UObject references inside the non-UPROPERTY cached poses `LastEvaluatedPose` / `PreviousEvaluatedPose`. Both poses' embedded `FPostProcessSettings` carries TObjectPtr references to materials / textures / WeightedBlendables that would otherwise be GC-blind here (the poses are not reflected fields on this UObject).

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraEvaluationTree`](UComposableCameraEvaluationTree.md#ucomposablecameraevaluationtree) > | [`EvaluationTree`](#evaluationtree)  |  |
| TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) > | [`RunningCamera`](#runningcamera)  |  |
| TObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) > | [`PatchManager`](#patchmanager)  |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`LastEvaluatedPose`](#lastevaluatedpose)  |  |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`PreviousEvaluatedPose`](#previousevaluatedpose)  |  |

---

#### EvaluationTree { #evaluationtree }

```cpp
TObjectPtr< UComposableCameraEvaluationTree > EvaluationTree { nullptr }
```

Type: TObjectPtr< [`UComposableCameraEvaluationTree`](UComposableCameraEvaluationTree.md#ucomposablecameraevaluationtree) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:112

---

#### RunningCamera { #runningcamera }

```cpp
TObjectPtr< UComposableCameraInstance > RunningCamera { nullptr }
```

Type: TObjectPtr< [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:115

---

#### PatchManager { #patchmanager }

```cpp
TObjectPtr< UComposableCameraPatchManager > PatchManager
```

Type: TObjectPtr< [`UComposableCameraPatchManager`](../uobjects-other/UComposableCameraPatchManager.md#ucomposablecamerapatchmanager) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:118

---

#### LastEvaluatedPose { #lastevaluatedpose }

```cpp
FComposableCameraPose LastEvaluatedPose
```

Type: [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:120

---

#### PreviousEvaluatedPose { #previousevaluatedpose }

```cpp
FComposableCameraPose PreviousEvaluatedPose
```

Type: [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraDirector.h:121
