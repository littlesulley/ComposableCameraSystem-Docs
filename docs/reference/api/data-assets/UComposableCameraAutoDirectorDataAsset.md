
# UComposableCameraAutoDirectorDataAsset { #ucomposablecameraautodirectordataasset }

```cpp
#include <ComposableCameraAutoDirectorDataAsset.h>
```

```cpp
class UComposableCameraAutoDirectorDataAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:276

> **Inherits:** `UPrimaryDataAsset`

Data-driven rule table consumed by [UComposableCameraAutoDirectorComponent](../uobjects-other/UComposableCameraAutoDirectorComponent.md#ucomposablecameraautodirectorcomponent) to automate gameplay camera selection from GameplayTags and lightweight conditions without Tick/Branch spaghetti.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraAutoDirectorContextPolicy`](../enumerations/Enumerations.md#ecomposablecameraautodirectorcontextpolicy) | [`ContextPolicy`](#contextpolicy)  | How winning rules activate onto the PCM's Tier-1 ContextStack. |
| `FName` | [`TargetContextName`](#targetcontextname)  | Named context targeted when ContextPolicy == BaseContext. Leave NAME_None to target the foundational base context from Project Settings automatically. |
| `FName` | [`TemporaryContextDebugName`](#temporarycontextdebugname)  | Debug name hint used when ContextPolicy == ManagedTemporaryContext pushes a temporary context. |
| TObjectPtr< [`UComposableCameraTransitionDataAsset`](UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) > | [`PopTransitionOverride`](#poptransitionoverride)  | Optional transition override used when ManagedTemporaryContext pops back to the underlying context. |
| TArray< [`FComposableCameraAutoDirectorRule`](../structs/FComposableCameraAutoDirectorRule.md#fcomposablecameraautodirectorrule) > | [`Rules`](#rules)  | Priority-evaluated camera selection rules. Higher Priority wins; array order breaks ties. |

---

#### ContextPolicy { #contextpolicy }

```cpp
EComposableCameraAutoDirectorContextPolicy ContextPolicy = EComposableCameraAutoDirectorContextPolicy::BaseContext
```

Type: [`EComposableCameraAutoDirectorContextPolicy`](../enumerations/Enumerations.md#ecomposablecameraautodirectorcontextpolicy)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:283

How winning rules activate onto the PCM's Tier-1 ContextStack.

---

#### TargetContextName { #targetcontextname }

```cpp
FName TargetContextName = NAME_None
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:293

Named context targeted when ContextPolicy == BaseContext. Leave NAME_None to target the foundational base context from Project Settings automatically.

---

#### TemporaryContextDebugName { #temporarycontextdebugname }

```cpp
FName TemporaryContextDebugName = TEXT("AutoDirector")
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:299

Debug name hint used when ContextPolicy == ManagedTemporaryContext pushes a temporary context.

---

#### PopTransitionOverride { #poptransitionoverride }

```cpp
TObjectPtr< UComposableCameraTransitionDataAsset > PopTransitionOverride
```

Type: TObjectPtr< [`UComposableCameraTransitionDataAsset`](UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:305

Optional transition override used when ManagedTemporaryContext pops back to the underlying context.

---

#### Rules { #rules }

```cpp
TArray< FComposableCameraAutoDirectorRule > Rules
```

Type: TArray< [`FComposableCameraAutoDirectorRule`](../structs/FComposableCameraAutoDirectorRule.md#fcomposablecameraautodirectorrule) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:309

Priority-evaluated camera selection rules. Higher Priority wins; array order breaks ties.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`PreloadAssets`](#preloadassets)  | Preload all soft-referenced CameraTypeAssets and refresh rule titles. |
| `void` | [`RefreshRuleTitles`](#refreshruletitles)  | Refresh DisplayTitle strings on all rules. |
| `void` | [`PostLoad`](#postload-4) `virtual` `override` |  |
| `FPrimaryAssetId` | [`GetPrimaryAssetId`](#getprimaryassetid-1) `virtual` `const` `override` |  |

---

#### PreloadAssets { #preloadassets }

```cpp
void PreloadAssets()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:312

Preload all soft-referenced CameraTypeAssets and refresh rule titles.

---

#### RefreshRuleTitles { #refreshruletitles }

```cpp
void RefreshRuleTitles()
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:315

Refresh DisplayTitle strings on all rules.

---

#### PostLoad { #postload-4 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:317

---

#### GetPrimaryAssetId { #getprimaryassetid-1 }

`virtual` `const` `override`

```cpp
virtual FPrimaryAssetId GetPrimaryAssetId() const override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraAutoDirectorDataAsset.h:318
