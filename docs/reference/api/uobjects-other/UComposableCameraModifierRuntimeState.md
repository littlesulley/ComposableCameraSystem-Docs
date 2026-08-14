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
| `void` | [`ApplyInitialEffectiveModifiers`](#applyinitialeffectivemodifiers) | Apply per-property effective in-place modifier bindings when the camera is first constructed. |
| `void` | [`ApplyInitialModifiers`](#applyinitialmodifiers) | Legacy one-entry-per-node compatibility overload. |
| `void` | [`ReconcileEffectiveModifiersFromAssets`](#reconcileeffectivemodifiersfromassets) | Reconcile the live camera against a new per-property effective modifier set, resolving Enter / Replace / Exit value transitions from the assets. |
| `void` | [`ReconcileModifiersFromAssets`](#reconcilemodifiersfromassets) | Legacy one-entry-per-node compatibility overload that resolves transitions from assets. |
| `void` | [`ReconcileModifiers`](#reconcilemodifiers) | Compatibility/test path that forces one transition override for every changed property. |
| `void` | [`BeginCameraTick`](#begincameratick) | Advance in-place modifier transition state before node evaluation. |
| `void` | [`ApplyForNode`](#applyfornode) | Apply active in-place property values for one runtime node. |
| `void` | [`EndCameraTick`](#endcameratick) | Finish the camera tick and prune released bindings. |
| `bool` | [`HasBindings`](#hasbindings) `const` | Returns true while this state owns any node properties. |

---

#### ApplyInitialEffectiveModifiers { #applyinitialeffectivemodifiers }

```cpp
void ApplyInitialEffectiveModifiers(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Apply per-property effective in-place modifier bindings when the camera is
first constructed.

---

#### ApplyInitialModifiers { #applyinitialmodifiers }

```cpp
void ApplyInitialModifiers(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers)
```

Legacy one-entry-per-node compatibility overload.

---

#### ReconcileEffectiveModifiersFromAssets { #reconcileeffectivemodifiersfromassets }

```cpp
void ReconcileEffectiveModifiersFromAssets(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Reconcile the live camera against a new per-property effective modifier set,
resolving Enter / Replace / Exit value transitions from the assets.

---

#### ReconcileModifiersFromAssets { #reconcilemodifiersfromassets }

```cpp
void ReconcileModifiersFromAssets(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers)
```

Legacy one-entry-per-node compatibility overload that resolves transitions
from assets.

---

#### ReconcileModifiers { #reconcilemodifiers }

```cpp
void ReconcileModifiers(
    AComposableCameraCameraBase * Camera,
    const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers,
    UComposableCameraModifierTransitionBase * TransitionOverride)
```

Compatibility/test path that forces one transition override for every changed
property.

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
