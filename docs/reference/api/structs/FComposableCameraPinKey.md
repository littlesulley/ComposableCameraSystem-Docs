
# FComposableCameraPinKey { #fcomposablecamerapinkey }

```cpp
#include <ComposableCameraNodePinTypes.h>
```

```cpp
struct FComposableCameraPinKey
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:457

Key identifying a specific pin on a specific node instance. Used as a map key in the RuntimeDataBlock for offset lookups.

### Friends

| Name | Description |
|------|-------------|
| [`GetTypeHash`](#gettypehash) `inline` |  |

---

#### GetTypeHash { #gettypehash }

`inline`

```cpp
friend inline uint32 GetTypeHash(const FComposableCameraPinKey & Key)
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:472

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`NodeIndex`](#nodeindex)  |  |
| `FName` | [`PinName`](#pinname)  |  |

---

#### NodeIndex { #nodeindex }

```cpp
int32 NodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:462

---

#### PinName { #pinname }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:465

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`operator==`](#operator-8) `const` `inline` |  |

---

#### operator== { #operator-8 }

`const` `inline`

```cpp
inline bool operator==(const FComposableCameraPinKey & Other) const
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraNodePinTypes.h:467
