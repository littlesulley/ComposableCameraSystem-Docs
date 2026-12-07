
# UComposableCameraModifierRuntimeState { #ucomposablecameramodifierruntimestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
class UComposableCameraModifierRuntimeState
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:160

> **Inherits:** `UObject`

Camera-owned state for ModifyExistingInstance assets.

Selection stays in the PCM Modifier Manager. This object owns only per-camera baselines, transition progress, and cached property bindings.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`ApplyInitialEffectiveModifiers`](#applyinitialeffectivemodifiers)  |  |
| `void` | [`ReconcileEffectiveModifiersFromAssets`](#reconcileeffectivemodifiersfromassets)  |  |
| `void` | [`ReconcileModifiersFromAssets`](#reconcilemodifiersfromassets)  | Legacy one-entry-per-node compatibility overload. |
| `void` | [`ReconcileModifiers`](#reconcilemodifiers)  |  |
| `void` | [`BeginCameraTick`](#begincameratick)  |  |
| `void` | [`ApplyForNode`](#applyfornode)  |  |
| `void` | [`EndCameraTick`](#endcameratick)  |  |
| `bool` | [`HasBindings`](#hasbindings) `const` |  |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot-4) `const` | Read-only, on-demand view of live per-property bindings. |

---

#### ApplyInitialEffectiveModifiers { #applyinitialeffectivemodifiers }

```cpp
void ApplyInitialEffectiveModifiers(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:165

---

#### ReconcileEffectiveModifiersFromAssets { #reconcileeffectivemodifiersfromassets }

```cpp
void ReconcileEffectiveModifiersFromAssets(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:169

---

#### ReconcileModifiersFromAssets { #reconcilemodifiersfromassets }

```cpp
void ReconcileModifiersFromAssets(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:174

Legacy one-entry-per-node compatibility overload.

---

#### ReconcileModifiers { #reconcilemodifiers }

```cpp
void ReconcileModifiers(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers, UComposableCameraModifierTransitionBase * TransitionOverride)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:178

---

#### BeginCameraTick { #begincameratick }

```cpp
void BeginCameraTick(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:183

---

#### ApplyForNode { #applyfornode }

```cpp
void ApplyForNode(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:184

---

#### EndCameraTick { #endcameratick }

```cpp
void EndCameraTick()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:185

---

#### HasBindings { #hasbindings }

`const`

```cpp
bool HasBindings() const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:187

---

#### BuildDebugSnapshot { #builddebugsnapshot-4 }

`const`

```cpp
void BuildDebugSnapshot(TArray< FComposableCameraModifierPropertyDebugSnapshot > & Out) const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:190

Read-only, on-demand view of live per-property bindings.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraModifierNodeState`](../structs/FComposableCameraModifierNodeState.md#fcomposablecameramodifiernodestate) > | [`NodeStates`](#nodestates)  |  |
| `bool` | [`bSuppressNotifications`](#bsuppressnotifications)  |  |

---

#### NodeStates { #nodestates }

```cpp
TArray< FComposableCameraModifierNodeState > NodeStates
```

Type: TArray< [`FComposableCameraModifierNodeState`](../structs/FComposableCameraModifierNodeState.md#fcomposablecameramodifiernodestate) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:195

---

#### bSuppressNotifications { #bsuppressnotifications }

```cpp
bool bSuppressNotifications = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:197

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`ReconcileModifiersInternal`](#reconcilemodifiersinternal)  |  |
| [`FComposableCameraModifierNodeState`](../structs/FComposableCameraModifierNodeState.md#fcomposablecameramodifiernodestate) * | [`FindNodeState`](#findnodestate)  |  |
| `void` | [`ReconcileNode`](#reconcilenode)  |  |
| [`FComposableCameraModifierPropertyState`](../structs/FComposableCameraModifierPropertyState.md#fcomposablecameramodifierpropertystate) * | [`AddPropertyBinding`](#addpropertybinding)  |  |
| `void` | [`StartTransitionToModifier`](#starttransitiontomodifier)  |  |
| `void` | [`StartExitTransition`](#startexittransition)  |  |
| `void` | [`ApplyProperty`](#applyproperty)  |  |
| `void` | [`ReleaseProperty`](#releaseproperty)  |  |
| `void` | [`PruneEmptyNodeStates`](#pruneemptynodestates)  |  |

---

#### ReconcileModifiersInternal { #reconcilemodifiersinternal }

```cpp
void ReconcileModifiersInternal(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers, UComposableCameraModifierTransitionBase * TransitionOverride, bool bResolveTransitionsFromAssets, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:199

---

#### FindNodeState { #findnodestate }

```cpp
FComposableCameraModifierNodeState * FindNodeState(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:206

---

#### ReconcileNode { #reconcilenode }

```cpp
void ReconcileNode(FComposableCameraModifierNodeState & NodeState, const ComposableCameraModifier::T_PropertyModifier * DesiredModifiers, UComposableCameraModifierTransitionBase * TransitionOverride, bool bResolveTransitionsFromAssets, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:209

---

#### AddPropertyBinding { #addpropertybinding }

```cpp
FComposableCameraModifierPropertyState * AddPropertyBinding(FComposableCameraModifierNodeState & NodeState, FName PropertyName, UComposableCameraCameraNodeBase * TargetTemplate, UComposableCameraModifierTransitionBase * Transition, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:216

---

#### StartTransitionToModifier { #starttransitiontomodifier }

```cpp
void StartTransitionToModifier(FComposableCameraModifierPropertyState & PropertyState, bool bHasCapturedSource, UComposableCameraCameraNodeBase * TargetTemplate, UComposableCameraModifierTransitionBase * Transition, bool bUseLiveLowerSource, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:223

---

#### StartExitTransition { #startexittransition }

```cpp
void StartExitTransition(FComposableCameraModifierPropertyState & PropertyState, UComposableCameraModifierTransitionBase * Transition, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:231

---

#### ApplyProperty { #applyproperty }

```cpp
void ApplyProperty(FComposableCameraModifierNodeState & NodeState, FComposableCameraModifierPropertyState & PropertyState)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:236

---

#### ReleaseProperty { #releaseproperty }

```cpp
void ReleaseProperty(FComposableCameraModifierNodeState & NodeState, FComposableCameraModifierPropertyState & PropertyState)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:240

---

#### PruneEmptyNodeStates { #pruneemptynodestates }

```cpp
void PruneEmptyNodeStates()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:244
