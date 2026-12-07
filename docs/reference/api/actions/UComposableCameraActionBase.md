
# UComposableCameraActionBase { #ucomposablecameraactionbase }

```cpp
#include <ComposableCameraActionBase.h>
```

```cpp
class UComposableCameraActionBase
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:60

> **Inherits:** `UObject`
> **Subclassed by:** [`UComposableCameraMoveToAction`](UComposableCameraMoveToAction.md#ucomposablecameramovetoaction), [`UComposableCameraResetPitchAction`](UComposableCameraResetPitchAction.md#ucomposablecameraresetpitchaction), [`UComposableCameraRotateToAction`](UComposableCameraRotateToAction.md#ucomposablecamerarotatetoaction)

A camera action is a hook where you can do anything before/after a camera is evaluated, or before/after some node is evaluated.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraActionExecutionType`](../enumerations/Enumerations.md#ecomposablecameraactionexecutiontype) | [`ExecutionType`](#executiontype)  |  |
| TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`TargetNodeClass`](#targetnodeclass)  |  |
| `uint8` | [`ExpirationType`](#expirationtype)  |  |
| `float` | [`Duration`](#duration-2)  |  |
| `bool` | [`bOnlyForCurrentCamera`](#bonlyforcurrentcamera)  |  |
| TObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) > | [`PlayerCameraManager`](#playercameramanager)  |  |

---

#### ExecutionType { #executiontype }

```cpp
EComposableCameraActionExecutionType ExecutionType { EComposableCameraActionExecutionType::PreCameraTick }
```

Type: [`EComposableCameraActionExecutionType`](../enumerations/Enumerations.md#ecomposablecameraactionexecutiontype)

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:67

---

#### TargetNodeClass { #targetnodeclass }

```cpp
TSubclassOf< UComposableCameraCameraNodeBase > TargetNodeClass
```

Type: TSubclassOf< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:74

---

#### ExpirationType { #expirationtype }

```cpp
uint8 ExpirationType { static_cast<uint8>(EComposableCameraActionExpirationType::Duration | EComposableCameraActionExpirationType::Condition) }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:78

---

#### Duration { #duration-2 }

```cpp
float Duration { 1.f }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:82

---

#### bOnlyForCurrentCamera { #bonlyforcurrentcamera }

```cpp
bool bOnlyForCurrentCamera { true }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:113

---

#### PlayerCameraManager { #playercameramanager }

```cpp
TObjectPtr< AComposableCameraPlayerCameraManager > PlayerCameraManager { nullptr }
```

Type: TObjectPtr< [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) >

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:116

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`OnCanExecute`](#oncanexecute)  |  |
| `void` | [`ExecuteForCamera`](#executeforcamera)  |  |
| `bool` | [`CanExecute`](#canexecute)  |  |
| `bool` | [`CanExecute_Implementation`](#canexecute_implementation) `virtual` `inline` |  |
| `void` | [`OnExecute`](#onexecute)  |  |
| `void` | [`OnExecute_Implementation`](#onexecute_implementation) `virtual` `inline` |  |
| `void` | [`ExpireAction`](#expireaction) `inline` |  |
| `float` | [`GetElapsedTime`](#getelapsedtime) `const` `inline` | Time since this action began ticking, in seconds. Only meaningful when ExpirationType has the Duration bit set (Duration expiration fires when ElapsedTime >= Duration). Exposed for debug tooling (the Actions panel region); gameplay code should not poll it. Use the lifecycle hooks instead. |

---

#### OnCanExecute { #oncanexecute }

```cpp
bool OnCanExecute(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:87

---

#### ExecuteForCamera { #executeforcamera }

```cpp
void ExecuteForCamera(UComposableCameraInstance * Camera, float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:88

---

#### CanExecute { #canexecute }

```cpp
bool CanExecute(float DeltaTime, const FComposableCameraPose & CurrentCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:96

---

#### CanExecute_Implementation { #canexecute_implementation }

`virtual` `inline`

```cpp
virtual inline bool CanExecute_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:97

##### Reimplemented by

- [`UComposableCameraMoveToAction::CanExecute_Implementation`](UComposableCameraMoveToAction.md#canexecute_implementation-1)
- [`UComposableCameraResetPitchAction::CanExecute_Implementation`](UComposableCameraResetPitchAction.md#canexecute_implementation-3)
- [`UComposableCameraRotateToAction::CanExecute_Implementation`](UComposableCameraRotateToAction.md#canexecute_implementation-2)

---

#### OnExecute { #onexecute }

```cpp
void OnExecute(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:101

---

#### OnExecute_Implementation { #onexecute_implementation }

`virtual` `inline`

```cpp
virtual inline void OnExecute_Implementation(float DeltaTime, const FComposableCameraPose & CurrentCameraPose, FComposableCameraPose & OutCameraPose)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:102

##### Reimplemented by

- [`UComposableCameraMoveToAction::OnExecute_Implementation`](UComposableCameraMoveToAction.md#onexecute_implementation-1)
- [`UComposableCameraResetPitchAction::OnExecute_Implementation`](UComposableCameraResetPitchAction.md#onexecute_implementation-3)
- [`UComposableCameraRotateToAction::OnExecute_Implementation`](UComposableCameraRotateToAction.md#onexecute_implementation-2)

---

#### ExpireAction { #expireaction }

`inline`

```cpp
inline void ExpireAction()
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:106

---

#### GetElapsedTime { #getelapsedtime }

`const` `inline`

```cpp
inline float GetElapsedTime() const
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:124

Time since this action began ticking, in seconds. Only meaningful when ExpirationType has the Duration bit set (Duration expiration fires when ElapsedTime >= Duration). Exposed for debug tooling (the Actions panel region); gameplay code should not poll it. Use the lifecycle hooks instead.

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `UEnhancedInputLocalPlayerSubsystem *` | [`ResolveInputSubsystem`](#resolveinputsubsystem)  | Walk PCM -> OwningPC -> LocalPlayer with per-link IsValid and controller-swap cache invalidation. |
| `bool` | [`HasNonZero2DActionInput`](#hasnonzero2dactioninput)  | True when InputAction resolves to a non-zero 2D look axis vector on the owning local player. |

---

#### ResolveInputSubsystem { #resolveinputsubsystem }

```cpp
UEnhancedInputLocalPlayerSubsystem * ResolveInputSubsystem()
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:128

Walk PCM -> OwningPC -> LocalPlayer with per-link IsValid and controller-swap cache invalidation.

---

#### HasNonZero2DActionInput { #hasnonzero2dactioninput }

```cpp
bool HasNonZero2DActionInput(const UInputAction * InputAction)
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:131

True when InputAction resolves to a non-zero 2D look axis vector on the owning local player.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TWeakObjectPtr< UEnhancedInputLocalPlayerSubsystem >` | [`CachedSubsystem`](#cachedsubsystem)  |  |
| `TWeakObjectPtr< ULocalPlayer >` | [`CachedLocalPlayer`](#cachedlocalplayer)  |  |
| `bool` | [`bCanExecuteInstant`](#bcanexecuteinstant)  |  |
| `bool` | [`bCanExecuteDuration`](#bcanexecuteduration)  |  |
| `bool` | [`bCanExecuteManual`](#bcanexecutemanual)  |  |
| `bool` | [`bCanExecuteCondition`](#bcanexecutecondition)  |  |
| `bool` | [`bConditionCheckedThisUpdate`](#bconditioncheckedthisupdate)  |  |
| `float` | [`ElapsedTime`](#elapsedtime-2)  |  |

---

#### CachedSubsystem { #cachedsubsystem }

```cpp
TWeakObjectPtr< UEnhancedInputLocalPlayerSubsystem > CachedSubsystem
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:134

---

#### CachedLocalPlayer { #cachedlocalplayer }

```cpp
TWeakObjectPtr< ULocalPlayer > CachedLocalPlayer
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:135

---

#### bCanExecuteInstant { #bcanexecuteinstant }

```cpp
bool bCanExecuteInstant { true }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:137

---

#### bCanExecuteDuration { #bcanexecuteduration }

```cpp
bool bCanExecuteDuration { true }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:138

---

#### bCanExecuteManual { #bcanexecutemanual }

```cpp
bool bCanExecuteManual { true }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:139

---

#### bCanExecuteCondition { #bcanexecutecondition }

```cpp
bool bCanExecuteCondition { true }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:140

---

#### bConditionCheckedThisUpdate { #bconditioncheckedthisupdate }

```cpp
bool bConditionCheckedThisUpdate { false }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:141

---

#### ElapsedTime { #elapsedtime-2 }

```cpp
float ElapsedTime { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Actions/ComposableCameraActionBase.h:143
