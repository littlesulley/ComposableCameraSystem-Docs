
# FResolvedVolume { #fresolvedvolume }

```cpp
struct FResolvedVolume
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:159

Resolved volume packed for the debug draw + clamp logic. All fields populated in-tick; not persisted across ticks (node is otherwise stateless and scrubbable).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraVolumeShape`](../enumerations/Enumerations.md#ecomposablecameravolumeshape) | [`Shape`](#shape-1)  |  |
| `FVector` | [`Center`](#center-1)  |  |
| `FRotator` | [`Rotation`](#rotation-6)  |  |
| `FVector` | [`BoxExtents`](#boxextents-1)  |  |
| `float` | [`SphereRadius`](#sphereradius-1)  |  |

---

#### Shape { #shape-1 }

```cpp
EComposableCameraVolumeShape Shape = EComposableCameraVolumeShape::Box
```

Type: [`EComposableCameraVolumeShape`](../enumerations/Enumerations.md#ecomposablecameravolumeshape)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:161

---

#### Center { #center-1 }

```cpp
FVector Center = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:162

---

#### Rotation { #rotation-6 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:163

---

#### BoxExtents { #boxextents-1 }

```cpp
FVector BoxExtents = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:164

---

#### SphereRadius { #sphereradius-1 }

```cpp
float SphereRadius = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:165

## FResolvedVolume { #fresolvedvolume }

```cpp
struct FResolvedVolume
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:159

Resolved volume packed for the debug draw + clamp logic. All fields populated in-tick; not persisted across ticks (node is otherwise stateless and scrubbable).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraVolumeShape`](../enumerations/Enumerations.md#ecomposablecameravolumeshape) | [`Shape`](#shape-1)  |  |
| `FVector` | [`Center`](#center-1)  |  |
| `FRotator` | [`Rotation`](#rotation-6)  |  |
| `FVector` | [`BoxExtents`](#boxextents-1)  |  |
| `float` | [`SphereRadius`](#sphereradius-1)  |  |

---

#### Shape { #shape-1 }

```cpp
EComposableCameraVolumeShape Shape = EComposableCameraVolumeShape::Box
```

Type: [`EComposableCameraVolumeShape`](../enumerations/Enumerations.md#ecomposablecameravolumeshape)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:161

---

#### Center { #center-1 }

```cpp
FVector Center = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:162

---

#### Rotation { #rotation-6 }

```cpp
FRotator Rotation = FRotator::ZeroRotator
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:163

---

#### BoxExtents { #boxextents-1 }

```cpp
FVector BoxExtents = FVector::ZeroVector
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:164

---

#### SphereRadius { #sphereradius-1 }

```cpp
float SphereRadius = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraVolumeConstraintNode.h:165
