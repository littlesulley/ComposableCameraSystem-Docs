
# UComposableCameraModifierRuntimeState { #ucomposablecameramodifierruntimestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
class UComposableCameraModifierRuntimeState
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:161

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
| `void` | [`ReapplyAfterNodeReset`](#reapplyafternodereset)  |  |
| `bool` | [`HasBindings`](#hasbindings) `const` |  |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot-4) `const` | Read-only, on-demand view of live per-property bindings. |

---

#### ApplyInitialEffectiveModifiers { #applyinitialeffectivemodifiers }

```cpp
void ApplyInitialEffectiveModifiers(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:166

---

#### ReconcileEffectiveModifiersFromAssets { #reconcileeffectivemodifiersfromassets }

```cpp
void ReconcileEffectiveModifiersFromAssets(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:170

---

#### ReconcileModifiersFromAssets { #reconcilemodifiersfromassets }

```cpp
void ReconcileModifiersFromAssets(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:175

Legacy one-entry-per-node compatibility overload.

---

#### ReconcileModifiers { #reconcilemodifiers }

```cpp
void ReconcileModifiers(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers, UComposableCameraModifierTransitionBase * TransitionOverride)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:179

---

#### BeginCameraTick { #begincameratick }

```cpp
void BeginCameraTick(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:184

---

#### ApplyForNode { #applyfornode }

```cpp
void ApplyForNode(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:185

---

#### EndCameraTick { #endcameratick }

```cpp
void EndCameraTick()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:186

---

#### ReapplyAfterNodeReset { #reapplyafternodereset }

```cpp
void ReapplyAfterNodeReset()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:187

---

#### HasBindings { #hasbindings }

`const`

```cpp
bool HasBindings() const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:189

---

#### BuildDebugSnapshot { #builddebugsnapshot-4 }

`const`

```cpp
void BuildDebugSnapshot(TArray< FComposableCameraModifierPropertyDebugSnapshot > & Out) const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:192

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

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:197

---

#### bSuppressNotifications { #bsuppressnotifications }

```cpp
bool bSuppressNotifications = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:199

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

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:201

---

#### FindNodeState { #findnodestate }

```cpp
FComposableCameraModifierNodeState * FindNodeState(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:208

---

#### ReconcileNode { #reconcilenode }

```cpp
void ReconcileNode(FComposableCameraModifierNodeState & NodeState, const ComposableCameraModifier::T_PropertyModifier * DesiredModifiers, UComposableCameraModifierTransitionBase * TransitionOverride, bool bResolveTransitionsFromAssets, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:211

---

#### AddPropertyBinding { #addpropertybinding }

```cpp
FComposableCameraModifierPropertyState * AddPropertyBinding(FComposableCameraModifierNodeState & NodeState, FName PropertyName, UComposableCameraCameraNodeBase * TargetTemplate, UComposableCameraModifierTransitionBase * Transition, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:218

---

#### StartTransitionToModifier { #starttransitiontomodifier }

```cpp
void StartTransitionToModifier(FComposableCameraModifierPropertyState & PropertyState, bool bHasCapturedSource, UComposableCameraCameraNodeBase * TargetTemplate, UComposableCameraModifierTransitionBase * Transition, bool bUseLiveLowerSource, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:225

---

#### StartExitTransition { #startexittransition }

```cpp
void StartExitTransition(FComposableCameraModifierPropertyState & PropertyState, UComposableCameraModifierTransitionBase * Transition, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:233

---

#### ApplyProperty { #applyproperty }

```cpp
void ApplyProperty(FComposableCameraModifierNodeState & NodeState, FComposableCameraModifierPropertyState & PropertyState)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:238

---

#### ReleaseProperty { #releaseproperty }

```cpp
void ReleaseProperty(FComposableCameraModifierNodeState & NodeState, FComposableCameraModifierPropertyState & PropertyState)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:242

---

#### PruneEmptyNodeStates { #pruneemptynodestates }

```cpp
void PruneEmptyNodeStates()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:246
