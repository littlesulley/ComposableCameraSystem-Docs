
# UComposableCameraModifierTransitionBase { #ucomposablecameramodifiertransitionbase }

```cpp
#include <ComposableCameraModifierTransition.h>
```

```cpp
class UComposableCameraModifierTransitionBase
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:32

> **Inherits:** `UObject`

Stateless timing template for an in-place Modifier value transition.

This class returns only a normalized weight. Property-type interpolation lives in the camera-owned modifier runtime state. It never evaluates poses and never participates in the Evaluation Tree.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`Duration`](#duration-11)  | Transition duration. Zero means immediate. |
| [`EComposableCameraModifierBlendFunction`](../enumerations/Enumerations.md#ecomposablecameramodifierblendfunction) | [`BlendFunction`](#blendfunction)  |  |
| `float` | [`BlendExponent`](#blendexponent)  | Exponent used by EaseIn, EaseOut, and EaseInOut. |
| `TObjectPtr< UCurveFloat >` | [`CustomCurve`](#customcurve)  | Optional normalized 0..1 curve used by CustomCurve. |
| `float` | [`DiscreteSwitchWeight`](#discreteswitchweight)  | Discrete properties switch when the evaluated weight reaches this value. 1 = AtEnd, 0.5 = AtHalf, 0 = AtStart. |

---

#### Duration { #duration-11 }

```cpp
float Duration = 0.25f
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:39

Transition duration. Zero means immediate.

---

#### BlendFunction { #blendfunction }

```cpp
EComposableCameraModifierBlendFunction BlendFunction =
EComposableCameraModifierBlendFunction::SmoothStep
```

Type: [`EComposableCameraModifierBlendFunction`](../enumerations/Enumerations.md#ecomposablecameramodifierblendfunction)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:42

---

#### BlendExponent { #blendexponent }

```cpp
float BlendExponent = 2.f
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:48

Exponent used by EaseIn, EaseOut, and EaseInOut.

---

#### CustomCurve { #customcurve }

```cpp
TObjectPtr< UCurveFloat > CustomCurve
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:53

Optional normalized 0..1 curve used by CustomCurve.

---

#### DiscreteSwitchWeight { #discreteswitchweight }

```cpp
float DiscreteSwitchWeight = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:61

Discrete properties switch when the evaluated weight reaches this value. 1 = AtEnd, 0.5 = AtHalf, 0 = AtStart.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `float` | [`EvaluateWeight`](#evaluateweight) `const` |  |

---

#### EvaluateWeight { #evaluateweight }

`const`

```cpp
float EvaluateWeight(float ElapsedTime) const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierTransition.h:63
