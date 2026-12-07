
# IComposableCameraImpulseShapeInterface { #icomposablecameraimpulseshapeinterface }

```cpp
#include <ComposableCameraImpulseShapeInterface.h>
```

```cpp
class IComposableCameraImpulseShapeInterface
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseShapeInterface.h:16

> **Subclassed by:** [`AComposableCameraImpulseBox`](../actors/AComposableCameraImpulseBox.md#acomposablecameraimpulsebox), [`AComposableCameraImpulseSphere`](../actors/AComposableCameraImpulseSphere.md#acomposablecameraimpulsesphere)

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`GetForce`](#getforce-2) `virtual` |  |
| `FVector` | [`GetOrigin`](#getorigin-3) `virtual` |  |
| `AActor *` | [`GetSelf`](#getself-2) `virtual` |  |
| `void` | [`BindToOnComponentBeginOverlap`](#bindtooncomponentbeginoverlap) `virtual` `inline` |  |
| `void` | [`BindToOnComponentEndOverlap`](#bindtooncomponentendoverlap) `virtual` `inline` |  |

---

#### GetForce { #getforce-2 }

`virtual`

```cpp
virtual FVector GetForce(const FVector & CameraPosition)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseShapeInterface.h:21

##### Reimplemented by

- [`AComposableCameraImpulseBox::GetForce`](../actors/AComposableCameraImpulseBox.md#getforce)
- [`AComposableCameraImpulseSphere::GetForce`](../actors/AComposableCameraImpulseSphere.md#getforce-1)

---

#### GetOrigin { #getorigin-3 }

`virtual`

```cpp
virtual FVector GetOrigin()
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseShapeInterface.h:22

##### Reimplemented by

- [`AComposableCameraImpulseBox::GetOrigin`](../actors/AComposableCameraImpulseBox.md#getorigin)
- [`AComposableCameraImpulseSphere::GetOrigin`](../actors/AComposableCameraImpulseSphere.md#getorigin-2)

---

#### GetSelf { #getself-2 }

`virtual`

```cpp
virtual AActor * GetSelf()
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseShapeInterface.h:23

##### Reimplemented by

- [`AComposableCameraImpulseBox::GetSelf`](../actors/AComposableCameraImpulseBox.md#getself)
- [`AComposableCameraImpulseSphere::GetSelf`](../actors/AComposableCameraImpulseSphere.md#getself-1)

---

#### BindToOnComponentBeginOverlap { #bindtooncomponentbeginoverlap }

`virtual` `inline`

```cpp
virtual inline void BindToOnComponentBeginOverlap(UPrimitiveComponent * OverlappedComponent, AActor * OtherActor, UPrimitiveComponent * OtherComp, int32 OtherBodyIndex, bool bFromSweep, const FHitResult & SweepResult)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseShapeInterface.h:26

---

#### BindToOnComponentEndOverlap { #bindtooncomponentendoverlap }

`virtual` `inline`

```cpp
virtual inline void BindToOnComponentEndOverlap(UPrimitiveComponent * OverlappedComponent, AActor * OtherActor, UPrimitiveComponent * OtherComp, int32 OtherBodyIndex)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseShapeInterface.h:44
