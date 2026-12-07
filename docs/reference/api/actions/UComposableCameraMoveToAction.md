
# UComposableCameraMoveToAction { #ucomposablecameramovetoaction }

```cpp
#include <ComposableCameraMoveToAction.h>
```

```cpp
class UComposableCameraMoveToAction
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraMoveToAction.h:13

> **Inherits:** [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase)

This action moves the camera to a given position, regardless of camera rotation.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`TargetPosition`](#targetposition) | `variable` | Declared here |
| [`MoveSpeed`](#movespeed) | `variable` | Declared here |
| [`UComposableCameraMoveToAction`](#ucomposablecameramovetoaction-1) | `function` | Declared here |
| [`CanExecute_Implementation`](#canexecute_implementation-1) | `function` | Declared here |
| [`OnExecute_Implementation`](#onexecute_implementation-1) | `function` | Declared here |
| [`ExecutionType`](UComposableCameraActionBase.md#executiontype) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`TargetNodeClass`](UComposableCameraActionBase.md#targetnodeclass) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`ExpirationType`](UComposableCameraActionBase.md#expirationtype) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`Duration`](UComposableCameraActionBase.md#duration-2) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`bOnlyForCurrentCamera`](UComposableCameraActionBase.md#bonlyforcurrentcamera) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`PlayerCameraManager`](UComposableCameraActionBase.md#playercameramanager) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`OnCanExecute`](UComposableCameraActionBase.md#oncanexecute) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`ExecuteForCamera`](UComposableCameraActionBase.md#executeforcamera) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`CanExecute`](UComposableCameraActionBase.md#canexecute) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`CanExecute_Implementation`](UComposableCameraActionBase.md#canexecute_implementation) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`OnExecute`](UComposableCameraActionBase.md#onexecute) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`OnExecute_Implementation`](UComposableCameraActionBase.md#onexecute_implementation) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`ExpireAction`](UComposableCameraActionBase.md#expireaction) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`GetElapsedTime`](UComposableCameraActionBase.md#getelapsedtime) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`ResolveInputSubsystem`](UComposableCameraActionBase.md#resolveinputsubsystem) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`HasNonZero2DActionInput`](UComposableCameraActionBase.md#hasnonzero2dactioninput) | `function` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`CachedSubsystem`](UComposableCameraActionBase.md#cachedsubsystem) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`CachedLocalPlayer`](UComposableCameraActionBase.md#cachedlocalplayer) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`bCanExecuteInstant`](UComposableCameraActionBase.md#bcanexecuteinstant) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`bCanExecuteDuration`](UComposableCameraActionBase.md#bcanexecuteduration) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`bCanExecuteManual`](UComposableCameraActionBase.md#bcanexecutemanual) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`bCanExecuteCondition`](UComposableCameraActionBase.md#bcanexecutecondition) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`bConditionCheckedThisUpdate`](UComposableCameraActionBase.md#bconditioncheckedthisupdate) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |
| [`ElapsedTime`](UComposableCameraActionBase.md#elapsedtime-2) | `variable` | Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase) |

### Inherited from [`UComposableCameraActionBase`](UComposableCameraActionBase.md#ucomposablecameraactionbase)

| Kind | Name | Description |
|------|------|-------------|
| `variable` | [`ExecutionType`](UComposableCameraActionBase.md#executiontype)  |  |
| `variable` | [`TargetNodeClass`](UComposableCameraActionBase.md#targetnodeclass)  |  |
| `variable` | [`ExpirationType`](UComposableCameraActionBase.md#expirationtype)  |  |
| `variable` | [`Duration`](UComposableCameraActionBase.md#duration-2)  |  |
| `variable` | [`bOnlyForCurrentCamera`](UComposableCameraActionBase.md#bonlyforcurrentcamera)  |  |
| `variable` | [`PlayerCameraManager`](UComposableCameraActionBase.md#playercameramanager)  |  |
| `function` | [`OnCanExecute`](UComposableCameraActionBase.md#oncanexecute)  |  |
| `function` | [`ExecuteForCamera`](UComposableCameraActionBase.md#executeforcamera)  |  |
| `function` | [`CanExecute`](UComposableCameraActionBase.md#canexecute)  |  |
| `function` | [`CanExecute_Implementation`](UComposableCameraActionBase.md#canexecute_implementation) `virtual` `inline` |  |
| `function` | [`OnExecute`](UComposableCameraActionBase.md#onexecute)  |  |
| `function` | [`OnExecute_Implementation`](UComposableCameraActionBase.md#onexecute_implementation) `virtual` `inline` |  |
| `function` | [`ExpireAction`](UComposableCameraActionBase.md#expireaction) `inline` |  |
| `function` | [`GetElapsedTime`](UComposableCameraActionBase.md#getelapsedtime) `const` `inline` | Time since this action began ticking, in seconds. Only meaningful when ExpirationType has the Duration bit set (Duration expiration fires when ElapsedTime >= Duration). Exposed for debug tooling (the Actions panel region); gameplay code should not poll it. Use the lifecycle hooks instead. |
| `function` | [`ResolveInputSubsystem`](UComposableCameraActionBase.md#resolveinputsubsystem)  | Walk PCM -> OwningPC -> LocalPlayer with per-link IsValid and controller-swap cache invalidation. |
| `function` | [`HasNonZero2DActionInput`](UComposableCameraActionBase.md#hasnonzero2dactioninput)  | True when InputAction resolves to a non-zero 2D look axis vector on the owning local player. |
| `variable` | [`CachedSubsystem`](UComposableCameraActionBase.md#cachedsubsystem)  |  |
| `variable` | [`CachedLocalPlayer`](UComposableCameraActionBase.md#cachedlocalplayer)  |  |
| `variable` | [`bCanExecuteInstant`](UComposableCameraActionBase.md#bcanexecuteinstant)  |  |
| `variable` | [`bCanExecuteDuration`](UComposableCameraActionBase.md#bcanexecuteduration)  |  |
| `variable` | [`bCanExecuteManual`](UComposableCameraActionBase.md#bcanexecutemanual)  |  |
| `variable` | [`bCanExecuteCondition`](UComposableCameraActionBase.md#bcanexecutecondition)  |  |
| `variable` | [`bConditionCheckedThisUpdate`](UComposableCameraActionBase.md#bconditioncheckedthisupdate)  |  |
| `variable` | [`ElapsedTime`](UComposableCameraActionBase.md#elapsedtime-2)  |  |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`TargetPosition`](#targetposition)  |  |
| `float` | [`MoveSpeed`](#movespeed)  |  |

---

#### TargetPosition { #targetposition }

```cpp
FVector TargetPosition
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraMoveToAction.h:25

---

#### MoveSpeed { #movespeed }

```cpp
float MoveSpeed { 1.f }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraMoveToAction.h:29

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraMoveToAction`](#ucomposablecameramovetoaction-1)  |  |
| `bool` | [`CanExecute_Implementation`](#canexecute_implementation-1) `virtual` `override` |  |
| `void` | [`OnExecute_Implementation`](#onexecute_implementation-1) `virtual` `override` |  |

---

#### UComposableCameraMoveToAction { #ucomposablecameramovetoaction-1 }

```cpp
UComposableCameraMoveToAction(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraMoveToAction.h:18

---

#### CanExecute_Implementation { #canexecute_implementation-1 }

`virtual` `override`

```cpp
virtual bool CanExecute_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraMoveToAction.h:20

##### Reimplements

- [`UComposableCameraActionBase::CanExecute_Implementation`](UComposableCameraActionBase.md#canexecute_implementation)

---

#### OnExecute_Implementation { #onexecute_implementation-1 }

`virtual` `override`

```cpp
virtual void OnExecute_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose) override
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraMoveToAction.h:21

##### Reimplements

- [`UComposableCameraActionBase::OnExecute_Implementation`](UComposableCameraActionBase.md#onexecute_implementation)
