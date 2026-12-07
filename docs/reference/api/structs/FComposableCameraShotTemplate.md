
# FComposableCameraShotTemplate { #fcomposablecamerashottemplate }

```cpp
#include <ComposableCameraShotTemplateLibrary.h>
```

```cpp
struct FComposableCameraShotTemplate
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTemplateLibrary.h:12

A named choice pointing to an existing Shot asset.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`Name`](#name)  |  |
| TObjectPtr< [`UComposableCameraShotAsset`](../uobjects-other/UComposableCameraShotAsset.md#ucomposablecamerashotasset) > | [`Shot`](#shot-2)  |  |

---

#### Name { #name }

```cpp
FName Name = TEXT("New Shot")
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTemplateLibrary.h:17

---

#### Shot { #shot-2 }

```cpp
TObjectPtr< UComposableCameraShotAsset > Shot = nullptr
```

Type: TObjectPtr< [`UComposableCameraShotAsset`](../uobjects-other/UComposableCameraShotAsset.md#ucomposablecamerashotasset) >

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotTemplateLibrary.h:20
