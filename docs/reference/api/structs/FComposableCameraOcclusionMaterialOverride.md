
# FComposableCameraOcclusionMaterialOverride { #fcomposablecameraocclusionmaterialoverride }

```cpp
#include <ComposableCameraOcclusionFadeNode.h>
```

```cpp
struct FComposableCameraOcclusionMaterialOverride
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraOcclusionFadeNode.h:25

Per-primitive record of materials replaced while the primitive is in the faded set. The shared slot-ownership registry retains original materials and all owners' overrides through FGCObject. This node record identifies its acquired slots and also pins its override materials through UPROPERTY.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TWeakObjectPtr< UPrimitiveComponent >` | [`Component`](#component)  | The primitive whose material slots we swapped. Weak ref so actor destruction (e.g. NPC pooled away) cleans itself up. We prune stale entries each tick. |
| `TArray< TObjectPtr< UMaterialInterface > >` | [`OverrideMaterials`](#overridematerials)  | MIDs we created from the occlusion material per element index. Recorded so the node holds a hard GC reference to them for the lifetime of the override. |

---

#### Component { #component }

```cpp
TWeakObjectPtr< UPrimitiveComponent > Component
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraOcclusionFadeNode.h:33

The primitive whose material slots we swapped. Weak ref so actor destruction (e.g. NPC pooled away) cleans itself up. We prune stale entries each tick.

---

#### OverrideMaterials { #overridematerials }

```cpp
TArray< TObjectPtr< UMaterialInterface > > OverrideMaterials
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraOcclusionFadeNode.h:39

MIDs we created from the occlusion material per element index. Recorded so the node holds a hard GC reference to them for the lifetime of the override.
