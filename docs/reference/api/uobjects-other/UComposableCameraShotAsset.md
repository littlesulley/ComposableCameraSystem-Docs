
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

`UMovieSceneComposableCameraShotSection` supports two storage modes:

* **Inline**: Shot value-typed inside the Section. One-off framing for a specific moment in a sequence.
* **AssetReference**: Section soft-refs a [`UComposableCameraShotAsset`](#ucomposablecamerashotasset). Editing the asset propagates to every Section referencing it. Suitable for "close-up A", "two-shot wide", reusable framing presets.

This class is the AssetReference target. It carries no behavior of its own. It is a data envelope. The Shot Editor opens it from Sequencer selection or directly from the Content Browser via `UAssetDefinition_ComposableCameraShotAsset::OpenAssets`.

The shot asset is **not** related to [`UComposableCameraTypeAsset`](../data-assets/UComposableCameraTypeAsset.md#ucomposablecameratypeasset) / [`UComposableCameraPatchTypeAsset`](../data-assets/UComposableCameraPatchTypeAsset.md#ucomposablecamerapatchtypeasset); those carry node graphs and are run by the camera evaluation pipeline. ShotAsset just stores a [`FComposableCameraShot`](../structs/FComposableCameraShot.md#fcomposablecamerashot) struct that the Shot Track's evaluator pushes into the runtime [`UComposableCameraCompositionFramingNode::Shot`](../nodes/UComposableCameraCompositionFramingNode.md#shot-3) UPROPERTY at the playhead.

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
