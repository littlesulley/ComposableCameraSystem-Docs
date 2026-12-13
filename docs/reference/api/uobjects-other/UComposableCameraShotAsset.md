
# UComposableCameraShotAsset { #ucomposablecamerashotasset }

```cpp
#include <ComposableCameraShotAsset.h>
```

```cpp
class UComposableCameraShotAsset
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotAsset.h:34

> **Inherits:** `UDataAsset`

Reusable Shot data asset. A `UDataAsset` wrapping one [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot).

Open a preset from the Content Browser to edit its composition in the Shot Editor. Creating a [Camera Instance](../../sequencer-camera-instances.md) from a Shot copies its framing into the track and records the source preset. The instance binds its subjects in Sequencer. Local changes leave the original preset intact.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) | [`Shot`](#shot)  | Authored shot. Edited via the Shot Editor or the Details panel when opened directly from the Content Browser. |

---

#### Shot { #shot }

```cpp
FComposableCameraShot Shot
```

Type: [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot)

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraShotAsset.h:47

Authored shot. Edited via the Shot Editor or the Details panel when opened directly from the Content Browser.
