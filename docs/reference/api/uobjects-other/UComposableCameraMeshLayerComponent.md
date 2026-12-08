
# UComposableCameraMeshLayerComponent { #ucomposablecamerameshlayercomponent }

```cpp
#include <ComposableCameraMeshLayerComponent.h>
```

```cpp
class UComposableCameraMeshLayerComponent
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:22

> **Inherits:** `UActorComponent`

Ready-to-use component that drives [UComposableCameraMeshWorldSubsystem](UComposableCameraMeshWorldSubsystem.md#ucomposablecamerameshworldsubsystem) automatically from an owning ACharacter, APawn, or APlayerController.

On ACharacter (when bUseCharacterMovementFloor is true), reads CurrentFloor.HitResult directly with zero extra scene traces. On non-Character Pawns or fallback, performs a short downward floor line trace from the Pawn's location.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraMeshGroundQueryParams`](../structs/FComposableCameraMeshGroundQueryParams.md#fcomposablecamerameshgroundqueryparams) | [`QueryParams`](#queryparams)  | Height tolerance & exit hysteresis forwarded to [UComposableCameraMeshWorldSubsystem::UpdateMeshLayers](UComposableCameraMeshWorldSubsystem.md#updatemeshlayers). |
| `float` | [`UpdateInterval`](#updateinterval)  | Minimum seconds between automatic queries. 0 evaluates every tick. |
| `bool` | [`bUseCharacterMovementFloor`](#busecharactermovementfloor)  | Prefer ACharacter::GetCharacterMovement()->CurrentFloor.HitResult before falling back to a downward trace. |
| `float` | [`FallbackTraceDistance`](#fallbacktracedistance)  | Fallback downward trace distance below the Pawn's location (in cm) when CurrentFloor is unavailable. |
| `TEnumAsByte< ECollisionChannel >` | [`FallbackTraceChannel`](#fallbacktracechannel)  | Collision channel used for the fallback downward floor trace. |
| `bool` | [`bFallbackTraceComplex`](#bfallbacktracecomplex)  | Whether the fallback downward floor trace tests complex triangle collision. |

---

#### QueryParams { #queryparams }

```cpp
FComposableCameraMeshGroundQueryParams QueryParams
```

Type: [`FComposableCameraMeshGroundQueryParams`](../structs/FComposableCameraMeshGroundQueryParams.md#fcomposablecamerameshgroundqueryparams)

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:44

Height tolerance & exit hysteresis forwarded to [UComposableCameraMeshWorldSubsystem::UpdateMeshLayers](UComposableCameraMeshWorldSubsystem.md#updatemeshlayers).

---

#### UpdateInterval { #updateinterval }

```cpp
float UpdateInterval = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:48

Minimum seconds between automatic queries. 0 evaluates every tick.

---

#### bUseCharacterMovementFloor { #busecharactermovementfloor }

```cpp
bool bUseCharacterMovementFloor = true
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:52

Prefer ACharacter::GetCharacterMovement()->CurrentFloor.HitResult before falling back to a downward trace.

---

#### FallbackTraceDistance { #fallbacktracedistance }

```cpp
float FallbackTraceDistance = 250.0f
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:56

Fallback downward trace distance below the Pawn's location (in cm) when CurrentFloor is unavailable.

---

#### FallbackTraceChannel { #fallbacktracechannel }

```cpp
TEnumAsByte< ECollisionChannel > FallbackTraceChannel = ECC_Visibility
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:60

Collision channel used for the fallback downward floor trace.

---

#### bFallbackTraceComplex { #bfallbacktracecomplex }

```cpp
bool bFallbackTraceComplex = false
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:64

Whether the fallback downward floor trace tests complex triangle collision.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraMeshLayerComponent`](#ucomposablecamerameshlayercomponent-1)  |  |
| `void` | [`BeginPlay`](#beginplay-1) `virtual` `override` |  |
| `void` | [`EndPlay`](#endplay-1) `virtual` `override` |  |
| `void` | [`TickComponent`](#tickcomponent) `virtual` `override` |  |
| `bool` | [`EvaluateMeshLayersNow`](#evaluatemeshlayersnow)  | Immediately sample floor and reconcile Mesh Camera Layers for the resolved local player. |
| `void` | [`ClearActiveMeshLayers`](#clearactivemeshlayers)  | Explicitly clear active Mesh Camera Layer effects for the resolved local player. |

---

#### UComposableCameraMeshLayerComponent { #ucomposablecamerameshlayercomponent-1 }

```cpp
UComposableCameraMeshLayerComponent()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:27

---

#### BeginPlay { #beginplay-1 }

`virtual` `override`

```cpp
virtual void BeginPlay() override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:29

---

#### EndPlay { #endplay-1 }

`virtual` `override`

```cpp
virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:30

---

#### TickComponent { #tickcomponent }

`virtual` `override`

```cpp
virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction * ThisTickFunction) override
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:31

---

#### EvaluateMeshLayersNow { #evaluatemeshlayersnow }

```cpp
bool EvaluateMeshLayersNow()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:35

Immediately sample floor and reconcile Mesh Camera Layers for the resolved local player.

---

#### ClearActiveMeshLayers { #clearactivemeshlayers }

```cpp
void ClearActiveMeshLayers()
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:39

Explicitly clear active Mesh Camera Layer effects for the resolved local player.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TWeakObjectPtr< APlayerController >` | [`LastBoundController`](#lastboundcontroller)  |  |
| `float` | [`TimeSinceLastUpdate`](#timesincelastupdate)  |  |

---

#### LastBoundController { #lastboundcontroller }

```cpp
TWeakObjectPtr< APlayerController > LastBoundController
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:70

---

#### TimeSinceLastUpdate { #timesincelastupdate }

```cpp
float TimeSinceLastUpdate = 0.0f
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:71

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `APlayerController *` | [`ResolveLocalPlayerController`](#resolvelocalplayercontroller) `const` |  |
| `bool` | [`ResolveGroundHit`](#resolvegroundhit) `const` |  |

---

#### ResolveLocalPlayerController { #resolvelocalplayercontroller }

`const`

```cpp
APlayerController * ResolveLocalPlayerController() const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:67

---

#### ResolveGroundHit { #resolvegroundhit }

`const`

```cpp
bool ResolveGroundHit(APlayerController * PlayerController, FHitResult & OutGroundHit) const
```

Defined in Source/ComposableCameraSystem/Public/MeshCamera/ComposableCameraMeshLayerComponent.h:68
