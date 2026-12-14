
# FComposableCameraInterpolatorParams { #fcomposablecamerainterpolatorparams }

```cpp
#include <ComposableCameraInterpolatorState.h>
```

```cpp
struct FComposableCameraInterpolatorParams
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:35

Authored / pin-resolved tuning parameters for [TCameraInterpolatorState](../templates/TCameraInterpolatorState.md#tcamerainterpolatorstate).

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraInterpolatorKind`](../enumerations/Enumerations.md#ecomposablecamerainterpolatorkind) | [`Kind`](#kind-5)  |  |
| `float` | [`PrimaryRate`](#primaryrate)  | Speed (IIR) or Frequency (SpringDamper). |
| `float` | [`SecondaryParam`](#secondaryparam)  | DampTime (SimpleSpring) or DampRatio (SpringDamper). |
| `bool` | [`bUseFixedStep`](#busefixedstep-2)  | Fixed-substep equilibrium integration flag (IIR). |

---

#### Kind { #kind-5 }

```cpp
EComposableCameraInterpolatorKind Kind = EComposableCameraInterpolatorKind::None
```

Type: [`EComposableCameraInterpolatorKind`](../enumerations/Enumerations.md#ecomposablecamerainterpolatorkind)

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:37

---

#### PrimaryRate { #primaryrate }

```cpp
float PrimaryRate = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:39

Speed (IIR) or Frequency (SpringDamper).

---

#### SecondaryParam { #secondaryparam }

```cpp
float SecondaryParam = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:41

DampTime (SimpleSpring) or DampRatio (SpringDamper).

---

#### bUseFixedStep { #busefixedstep-2 }

```cpp
bool bUseFixedStep = true
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:43

Fixed-substep equilibrium integration flag (IIR).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`IsActive`](#isactive-2) `const` `inline` |  |

---

#### IsActive { #isactive-2 }

`const` `inline`

```cpp
inline bool IsActive() const
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:72

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraInterpolatorParams`](#fcomposablecamerainterpolatorparams) | [`FromAsset`](#fromasset) `static` `inline` |  |

---

#### FromAsset { #fromasset }

`static` `inline`

```cpp
static inline FComposableCameraInterpolatorParams FromAsset(const UComposableCameraInterpolatorBase * Asset)
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorState.h:45
