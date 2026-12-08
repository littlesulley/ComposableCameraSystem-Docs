
# UComposableCameraPatchConditionBase { #ucomposablecamerapatchconditionbase }

```cpp
#include <ComposableCameraPatchTypeAsset.h>
```

```cpp
class UComposableCameraPatchConditionBase
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:18

> **Inherits:** `UObject`

Instanced per-Patch runtime condition subobject evaluated by the Condition expiration channel. Duplicated per [UComposableCameraPatchInstance](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) at AddPatch time so Blueprint or C++ subclasses have isolated per-instance state and a valid UWorld via their outer chain (Condition -> PatchInstance -> PatchManager).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `UWorld *` | [`GetWorld`](#getworld-3) `virtual` `const` `override` |  |
| `bool` | [`CanRemain`](#canremain-1)  | Return true while the owning Patch may remain in the Active phase; returning false flips it to Exiting. |
| `bool` | [`CanRemain_Implementation`](#canremain_implementation-1) `virtual` `inline` |  |

---

#### GetWorld { #getworld-3 }

`virtual` `const` `override`

```cpp
virtual UWorld * GetWorld() const override
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:23

---

#### CanRemain { #canremain-1 }

```cpp
bool CanRemain(float DeltaTime, const FComposableCameraPose & UpstreamPose)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:27

Return true while the owning Patch may remain in the Active phase; returning false flips it to Exiting.

---

#### CanRemain_Implementation { #canremain_implementation-1 }

`virtual` `inline`

```cpp
virtual inline bool CanRemain_Implementation(float DeltaTime, const FComposableCameraPose & UpstreamPose)
```

Defined in Source/ComposableCameraSystem/Public/DataAssets/ComposableCameraPatchTypeAsset.h:28
