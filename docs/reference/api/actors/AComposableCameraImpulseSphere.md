
# AComposableCameraImpulseSphere { #acomposablecameraimpulsesphere }

```cpp
#include <ComposableCameraImpulseSphere.h>
```

```cpp
class AComposableCameraImpulseSphere
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:19

> **Inherits:** `AActor`, [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface)

This actor can be placed into levels or spawned dynamically to provide an impulse mechanism for cameras. <br/>
When camera enters the sphere, it will receive consistent impulse force initiated by this sphere. <br/>
The force direction is from the sphere origin to the camera position.

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`Radius`](#radius-1) | `variable` | Declared here |
| [`ForceCurve`](#forcecurve-1) | `variable` | Declared here |
| [`AComposableCameraImpulseSphere`](#acomposablecameraimpulsesphere-1) | `function` | Declared here |
| [`GetForce`](#getforce-1) | `function` | Declared here |
| [`GetOrigin`](#getorigin-2) | `function` | Declared here |
| [`GetSelf`](#getself-1) | `function` | Declared here |
| [`SphereComponent`](#spherecomponent) | `variable` | Declared here |
| [`GetForce`](../interfaces/IComposableCameraImpulseShapeInterface.md#getforce-2) | `function` | Inherited from [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface) |
| [`GetOrigin`](../interfaces/IComposableCameraImpulseShapeInterface.md#getorigin-3) | `function` | Inherited from [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface) |
| [`GetSelf`](../interfaces/IComposableCameraImpulseShapeInterface.md#getself-2) | `function` | Inherited from [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface) |
| [`BindToOnComponentBeginOverlap`](../interfaces/IComposableCameraImpulseShapeInterface.md#bindtooncomponentbeginoverlap) | `function` | Inherited from [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface) |
| [`BindToOnComponentEndOverlap`](../interfaces/IComposableCameraImpulseShapeInterface.md#bindtooncomponentendoverlap) | `function` | Inherited from [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface) |

### Inherited from [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface)

| Kind | Name | Description |
|------|------|-------------|
| `function` | [`GetForce`](../interfaces/IComposableCameraImpulseShapeInterface.md#getforce-2) `virtual` |  |
| `function` | [`GetOrigin`](../interfaces/IComposableCameraImpulseShapeInterface.md#getorigin-3) `virtual` |  |
| `function` | [`GetSelf`](../interfaces/IComposableCameraImpulseShapeInterface.md#getself-2) `virtual` |  |
| `function` | [`BindToOnComponentBeginOverlap`](../interfaces/IComposableCameraImpulseShapeInterface.md#bindtooncomponentbeginoverlap) `virtual` `inline` |  |
| `function` | [`BindToOnComponentEndOverlap`](../interfaces/IComposableCameraImpulseShapeInterface.md#bindtooncomponentendoverlap) `virtual` `inline` |  |

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`Radius`](#radius-1)  |  |
| `FRuntimeFloatCurve` | [`ForceCurve`](#forcecurve-1)  |  |

---

#### Radius { #radius-1 }

```cpp
float Radius { 100.f }
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:37

---

#### ForceCurve { #forcecurve-1 }

```cpp
FRuntimeFloatCurve ForceCurve
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:41

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`AComposableCameraImpulseSphere`](#acomposablecameraimpulsesphere-1)  |  |
| `FVector` | [`GetForce`](#getforce-1) `virtual` `override` |  |
| `FVector` | [`GetOrigin`](#getorigin-2) `virtual` `override` |  |
| `AActor *` | [`GetSelf`](#getself-1) `virtual` `inline` `override` |  |

---

#### AComposableCameraImpulseSphere { #acomposablecameraimpulsesphere-1 }

```cpp
AComposableCameraImpulseSphere()
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:26

---

#### GetForce { #getforce-1 }

`virtual` `override`

```cpp
virtual FVector GetForce(const FVector & CameraPosition) override
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:29

##### Reimplements

- [`IComposableCameraImpulseShapeInterface::GetForce`](../interfaces/IComposableCameraImpulseShapeInterface.md#getforce-2)

---

#### GetOrigin { #getorigin-2 }

`virtual` `override`

```cpp
virtual FVector GetOrigin() override
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:30

##### Reimplements

- [`IComposableCameraImpulseShapeInterface::GetOrigin`](../interfaces/IComposableCameraImpulseShapeInterface.md#getorigin-3)

---

#### GetSelf { #getself-1 }

`virtual` `inline` `override`

```cpp
virtual inline AActor * GetSelf() override
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:31

##### Reimplements

- [`IComposableCameraImpulseShapeInterface::GetSelf`](../interfaces/IComposableCameraImpulseShapeInterface.md#getself-2)

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< USphereComponent >` | [`SphereComponent`](#spherecomponent)  |  |

---

#### SphereComponent { #spherecomponent }

```cpp
TObjectPtr< USphereComponent > SphereComponent
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseSphere.h:49
