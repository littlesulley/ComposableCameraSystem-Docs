# UComposableCameraModifierRuntimeState { #ucomposablecameramodifierruntimestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

> **Inherits:** `UObject`

Camera-owned state for `ModifyExistingInstance` assets.

Selection stays in the PCM Modifier Manager. This object owns only per-camera
baselines, transition progress, and cached property bindings.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`ApplyInitialModifiers`](#applyinitialmodifiers) | Apply effective in-place modifier bindings when the camera is first constructed. |
| `void` | [`ReconcileModifiers`](#reconcilemodifiers) | Reconcile the live camera against a new effective modifier set. |
| `void` | [`BeginCameraTick`](#begincameratick) | Advance in-place modifier transition state before node evaluation. |
| `void` | [`ApplyForNode`](#applyfornode) | Apply active in-place property values for one runtime node. |
| `void` | [`EndCameraTick`](#endcameratick) | Finish the camera tick and prune released bindings. |
| `bool` | [`HasBindings`](#hasbindings) `const` | Returns true while this state owns any node properties. |

---

#### ApplyInitialModifiers { #applyinitialmodifiers }

```cpp
void ApplyInitialModifiers(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers)
```

---

#### ReconcileModifiers { #reconcilemodifiers }

```cpp
void ReconcileModifiers(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers,
    UComposableCameraModifierTransitionBase * Transition)
```

---

#### BeginCameraTick { #begincameratick }

```cpp
void BeginCameraTick(float DeltaTime)
```

---

#### ApplyForNode { #applyfornode }

```cpp
void ApplyForNode(UComposableCameraCameraNodeBase * Node)
```

---

#### EndCameraTick { #endcameratick }

```cpp
void EndCameraTick()
```

---

#### HasBindings { #hasbindings }

`const`

```cpp
bool HasBindings() const
```
