
# AComposableCameraImpulseBox { #acomposablecameraimpulsebox }

```cpp
#include <ComposableCameraImpulseBox.h>
```

```cpp
class AComposableCameraImpulseBox
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:39

> **Inherits:** `AActor`, [`IComposableCameraImpulseShapeInterface`](../interfaces/IComposableCameraImpulseShapeInterface.md#icomposablecameraimpulseshapeinterface)

### List of all members

| Name | Kind | Owner |
|------|------|-------|
| [`DistanceType`](#distancetype) | `variable` | Declared here |
| [`ForceCurve`](#forcecurve) | `variable` | Declared here |
| [`AComposableCameraImpulseBox`](#acomposablecameraimpulsebox-1) | `function` | Declared here |
| [`GetForce`](#getforce) | `function` | Declared here |
| [`GetOrigin`](#getorigin) | `function` | Declared here |
| [`GetSelf`](#getself) | `function` | Declared here |
| [`GetOrigin`](#getorigin-1) | `function` | Declared here |
| [`BoxComponent`](#boxcomponent) | `variable` | Declared here |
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
| [`EComposableCameraImpulseBoxDistanceType`](../enumerations/Enumerations.md#ecomposablecameraimpulseboxdistancetype) | [`DistanceType`](#distancetype)  |  |
| `FRuntimeFloatCurve` | [`ForceCurve`](#forcecurve)  |  |

---

#### DistanceType { #distancetype }

```cpp
EComposableCameraImpulseBoxDistanceType DistanceType { EComposableCameraImpulseBoxDistanceType::BoxOrigin }
```

Type: [`EComposableCameraImpulseBoxDistanceType`](../enumerations/Enumerations.md#ecomposablecameraimpulseboxdistancetype)

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:59

---

#### ForceCurve { #forcecurve }

```cpp
FRuntimeFloatCurve ForceCurve
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:63

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`AComposableCameraImpulseBox`](#acomposablecameraimpulsebox-1)  |  |
| `FVector` | [`GetForce`](#getforce) `virtual` `override` |  |
| `FVector` | [`GetOrigin`](#getorigin) `virtual` `override` |  |
| `AActor *` | [`GetSelf`](#getself) `virtual` `inline` `override` |  |
| `FVector` | [`GetOrigin`](#getorigin-1)  |  |

---

#### AComposableCameraImpulseBox { #acomposablecameraimpulsebox-1 }

```cpp
AComposableCameraImpulseBox()
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:46

---

#### GetForce { #getforce }

`virtual` `override`

```cpp
virtual FVector GetForce(const FVector & CameraPosition) override
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:49

##### Reimplements

- [`IComposableCameraImpulseShapeInterface::GetForce`](../interfaces/IComposableCameraImpulseShapeInterface.md#getforce-2)

---

#### GetOrigin { #getorigin }

`virtual` `override`

```cpp
virtual FVector GetOrigin() override
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:50

##### Reimplements

- [`IComposableCameraImpulseShapeInterface::GetOrigin`](../interfaces/IComposableCameraImpulseShapeInterface.md#getorigin-3)

---

#### GetSelf { #getself }

`virtual` `inline` `override`

```cpp
virtual inline AActor * GetSelf() override
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:51

##### Reimplements

- [`IComposableCameraImpulseShapeInterface::GetSelf`](../interfaces/IComposableCameraImpulseShapeInterface.md#getself-2)

---

#### GetOrigin { #getorigin-1 }

```cpp
FVector GetOrigin(const FVector & CameraPosition)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:54

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< UBoxComponent >` | [`BoxComponent`](#boxcomponent)  |  |

---

#### BoxComponent { #boxcomponent }

```cpp
TObjectPtr< UBoxComponent > BoxComponent
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraImpulseBox.h:67
