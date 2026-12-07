
# ComposableCameras { #composablecameras }

Helpers that bridge CCS's own pin-type taxonomy ([EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype)) to the generic FInstancedPropertyBag taxonomy (EPropertyBagPropertyType).

Used by [FComposableCameraTypeAssetReference](../structs/FComposableCameraTypeAssetReference.md#fcomposablecameratypeassetreference) to generate Parameters / Variables bags from a TypeAsset's ExposedParameters / ExposedVariables, and to read values back from those bags into an [FComposableCameraParameterBlock](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) at camera activation time.

Delegate pin type is intentionally not supported here. Delegates cannot round-trip through a property bag (they carry heap-owned bindings). Delegate exposed parameters flow through the existing [FComposableCameraParameterBlock](../structs/FComposableCameraParameterBlock.md#fcomposablecameraparameterblock) delegate path at activation time; the Level Sequence component bag covers only POD-style parameters.

Viewport-size helpers for camera nodes that need to know the window / view dimensions without hard-wiring a PlayerCameraManager dereference.

Background: the original ScreenSpacePivot / ScreenSpaceConstraints nodes computed aspect ratio as `PCM->GetOwningPlayerController()->GetViewportSize()`. That path works for the PCM-driven runtime but falls over in the Level Sequence component path, where there is no PCM. The PCM, however, isn't a hard requirement for the underlying question -"what are the viewport
dimensions right now?". Because the engine already tracks that through GEngine->GameViewport in game worlds and through GEditor->GetActiveViewport() in editor worlds. This utility consolidates the resolution chain so node code can just ask and doesn't need to carry the decision tree itself.

Resolution order (first source that returns a valid size wins):

1. PCM->PlayerController ->viewport (legacy / multiplayer-aware; honors split-screen per-player viewports).
1. GEngine->GameViewport (game worlds: PIE, standalone, packaged).
1. GEditor->GetActiveViewport() in WITH_EDITOR builds (editor preview of LS Spawnables, piloted actors in the level editor).
1. A 1920x1080 sentinel last-resort fallback so math never divides by zero. NaNs are worse than a slightly-wrong aspect ratio.

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`ConstructCameraFromTypeAsset`](#constructcamerafromtypeasset)  |  |
| `void` | [`ConstructCameraFromTypeAsset`](#constructcamerafromtypeasset-1)  |  |
| `bool` | [`PinTypeToPropertyBagType`](#pintypetopropertybagtype)  | Map an [EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype) (+ struct / enum metadata) to the matching EPropertyBagPropertyType and ValueTypeObject expected by FInstancedPropertyBag::AddProperty. |
| `bool` | [`TryGetEffectiveViewportSize`](#trygeteffectiveviewportsize)  | Get the effective viewport size in pixels. Returns true when the value came from a real source (PCM / GameViewport / editor viewport); false when OutSize is the fallback 1920x1080. Callers that need a different fallback behavior can branch on the return value. |
| `float` | [`GetEffectiveViewportAspectRatio`](#geteffectiveviewportaspectratio)  | Convenience wrapper. Returns aspect ratio (width / height) from the resolved viewport size. Always returns a finite positive number; falls back to 16:9 if no real source is available. |
| `float` | [`GetEffectiveAspectRatioForCineCamera`](#geteffectiveaspectratioforcinecamera)  | Resolve the effective render aspect for a specific `UCineCameraComponent` What the renderer ACTUALLY uses, not just the viewport raw aspect. |

---

#### ConstructCameraFromTypeAsset { #constructcamerafromtypeasset }

```cpp
void ConstructCameraFromTypeAsset(UComposableCameraInstance * Camera, UComposableCameraTypeAsset * TypeAsset, const FComposableCameraParameterBlock & ParameterBlock)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraTypeAssetInstantiator.h:14

---

#### ConstructCameraFromTypeAsset { #constructcamerafromtypeasset-1 }

```cpp
void ConstructCameraFromTypeAsset(UComposableCameraInstance * Camera, UComposableCameraTypeAsset * TypeAsset, const FComposableCameraParameterBlock & ParameterBlock, TFunctionRef< void(UComposableCameraInstance *)> PreInitializeNodeCallback)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraTypeAssetInstantiator.h:19

---

#### PinTypeToPropertyBagType { #pintypetopropertybagtype }

```cpp
bool PinTypeToPropertyBagType(EComposableCameraPinType InPinType, const UScriptStruct * InStructType, const UEnum * InEnumType, EPropertyBagPropertyType & OutBagPropertyType, const UObject *& OutValueTypeObject)
```

Defined in Source/ComposableCameraSystem/Public/LevelSequence/ComposableCameraPinTypeUtils.h:41

Map an [EComposableCameraPinType](../enumerations/Enumerations.md#ecomposablecamerapintype) (+ struct / enum metadata) to the matching EPropertyBagPropertyType and ValueTypeObject expected by FInstancedPropertyBag::AddProperty.

Returns false for unsupported pin types (currently just Delegate); callers should skip those entries rather than adding them to the bag.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `InPinType` | [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | Source pin type. |
| `InStructType` | `const UScriptStruct *` | Only read when InPinType == Struct; ignored otherwise. |
| `InEnumType` | `const UEnum *` | Only read when InPinType == Enum; ignored otherwise. |
| `OutBagPropertyType` | `EPropertyBagPropertyType &` | Resulting bag property type. |
| `OutValueTypeObject` | `const UObject *&` | Struct / class / enum object carried alongside OutBagPropertyType. nullptr for POD types. |

---

#### TryGetEffectiveViewportSize { #trygeteffectiveviewportsize }

```cpp
bool TryGetEffectiveViewportSize(const AComposableCameraPlayerCameraManager * OptionalPCM, FIntPoint & OutSize)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraViewportUtils.h:41

Get the effective viewport size in pixels. Returns true when the value came from a real source (PCM / GameViewport / editor viewport); false when OutSize is the fallback 1920x1080. Callers that need a different fallback behavior can branch on the return value.

---

#### GetEffectiveViewportAspectRatio { #geteffectiveviewportaspectratio }

```cpp
float GetEffectiveViewportAspectRatio(const AComposableCameraPlayerCameraManager * OptionalPCM)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraViewportUtils.h:50

Convenience wrapper. Returns aspect ratio (width / height) from the resolved viewport size. Always returns a finite positive number; falls back to 16:9 if no real source is available.

---

#### GetEffectiveAspectRatioForCineCamera { #geteffectiveaspectratioforcinecamera }

```cpp
float GetEffectiveAspectRatioForCineCamera(const UCineCameraComponent * CineCam, const AComposableCameraPlayerCameraManager * OptionalPCM = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraViewportUtils.h:71

Resolve the effective render aspect for a specific `UCineCameraComponent` What the renderer ACTUALLY uses, not just the viewport raw aspect.

* `CineCam->bConstrainAspectRatio == true` -> return `CineCam->AspectRatio` (filmback-derived). Renderer letterboxes to this aspect regardless of the viewport's actual shape, so the solver should match.
* `CineCam->bConstrainAspectRatio == false` -> return the actual viewport aspect (PCM / GameViewport / editor viewport via [`TryGetEffectiveViewportSize`](#trygeteffectiveviewportsize)). Renderer adapts to viewport, so the solver tracks real-time when designers resize the level viewport.

Used by the Composition Solver via `FShotSolveContext::ViewportAspectRatio` so anchor screen positions match between the Shot Editor preview and LS playback regardless of CineCam constraint state. Falls back to [`GetEffectiveViewportAspectRatio`](#geteffectiveviewportaspectratio) when `CineCam` is null.
