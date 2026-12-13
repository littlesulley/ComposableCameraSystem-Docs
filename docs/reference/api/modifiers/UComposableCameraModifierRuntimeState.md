
# UComposableCameraModifierRuntimeState { #ucomposablecameramodifierruntimestate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
class UComposableCameraModifierRuntimeState
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:178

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
| `void` | [`ApplyForNodeIndex`](#applyfornodeindex)  |  |
| `void` | [`EndCameraTick`](#endcameratick)  |  |
| `void` | [`ReapplyAfterNodeReset`](#reapplyafternodereset)  |  |
| `void` | [`ReapplyAfterNodeReset`](#reapplyafternodereset-1)  |  |
| `bool` | [`HasBindings`](#hasbindings) `const` |  |
| `bool` | [`HasBindingsForNodeIndex`](#hasbindingsfornodeindex) `const` |  |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot-4) `const` | Read-only, on-demand view of live per-property bindings. |

---

#### ApplyInitialEffectiveModifiers { #applyinitialeffectivemodifiers }

```cpp
void ApplyInitialEffectiveModifiers(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:183

---

#### ReconcileEffectiveModifiersFromAssets { #reconcileeffectivemodifiersfromassets }

```cpp
void ReconcileEffectiveModifiersFromAssets(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:187

---

#### ReconcileModifiersFromAssets { #reconcilemodifiersfromassets }

```cpp
void ReconcileModifiersFromAssets(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:192

Legacy one-entry-per-node compatibility overload.

---

#### ReconcileModifiers { #reconcilemodifiers }

```cpp
void ReconcileModifiers(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_NodeModifier & EffectiveModifiers, UComposableCameraModifierTransitionBase * TransitionOverride)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:196

---

#### BeginCameraTick { #begincameratick }

```cpp
void BeginCameraTick(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:201

---

#### ApplyForNode { #applyfornode }

```cpp
void ApplyForNode(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:202

---

#### ApplyForNodeIndex { #applyfornodeindex }

```cpp
void ApplyForNodeIndex(FComposableCameraEvaluator & Evaluator, int32 RuntimeNodeIndex)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:203

---

#### EndCameraTick { #endcameratick }

```cpp
void EndCameraTick()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:204

---

#### ReapplyAfterNodeReset { #reapplyafternodereset }

```cpp
void ReapplyAfterNodeReset(FComposableCameraEvaluator & Evaluator)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:205

---

#### ReapplyAfterNodeReset { #reapplyafternodereset-1 }

```cpp
void ReapplyAfterNodeReset()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:206

---

#### HasBindings { #hasbindings }

`const`

```cpp
bool HasBindings() const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:208

---

#### HasBindingsForNodeIndex { #hasbindingsfornodeindex }

`const`

```cpp
bool HasBindingsForNodeIndex(int32 RuntimeNodeIndex) const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:209

---

#### BuildDebugSnapshot { #builddebugsnapshot-4 }

`const`

```cpp
void BuildDebugSnapshot(TArray< FComposableCameraModifierPropertyDebugSnapshot > & Out) const
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:212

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

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:228

---

#### bSuppressNotifications { #bsuppressnotifications }

```cpp
bool bSuppressNotifications = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:230

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RevalidateNodePropertyBindings`](#revalidatenodepropertybindings)  | Validate cached FProperty* / FieldOffset / snapshots against RefNode->GetClass() layout hash without resizing NodeState.Properties. |
| `void` | [`ReconcileModifiersInternal`](#reconcilemodifiersinternal)  |  |
| [`FComposableCameraModifierNodeState`](../structs/FComposableCameraModifierNodeState.md#fcomposablecameramodifiernodestate) * | [`FindNodeState`](#findnodestate)  |  |
| [`FComposableCameraModifierNodeState`](../structs/FComposableCameraModifierNodeState.md#fcomposablecameramodifiernodestate) * | [`FindNodeStateByIndex`](#findnodestatebyindex)  |  |
| `void` | [`ReconcileNode`](#reconcilenode)  |  |
| [`FComposableCameraModifierPropertyState`](../structs/FComposableCameraModifierPropertyState.md#fcomposablecameramodifierpropertystate) * | [`AddPropertyBinding`](#addpropertybinding)  |  |
| `void` | [`StartTransitionToModifier`](#starttransitiontomodifier)  |  |
| `void` | [`StartExitTransition`](#startexittransition)  |  |
| `void` | [`ApplyProperty`](#applyproperty)  |  |
| `void` | [`ReleaseProperty`](#releaseproperty)  |  |
| `void` | [`PruneEmptyNodeStates`](#pruneemptynodestates)  |  |

---

#### RevalidateNodePropertyBindings { #revalidatenodepropertybindings }

```cpp
void RevalidateNodePropertyBindings(FComposableCameraModifierNodeState & NodeState, const UComposableCameraCameraNodeBase * RefNode)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:233

Validate cached FProperty* / FieldOffset / snapshots against RefNode->GetClass() layout hash without resizing NodeState.Properties.

---

#### ReconcileModifiersInternal { #reconcilemodifiersinternal }

```cpp
void ReconcileModifiersInternal(FComposableCameraEvaluator & Evaluator, const ComposableCameraModifier::T_EffectiveModifier & EffectiveModifiers, UComposableCameraModifierTransitionBase * TransitionOverride, bool bResolveTransitionsFromAssets, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:237

---

#### FindNodeState { #findnodestate }

```cpp
FComposableCameraModifierNodeState * FindNodeState(UComposableCameraCameraNodeBase * Node)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:244

---

#### FindNodeStateByIndex { #findnodestatebyindex }

```cpp
FComposableCameraModifierNodeState * FindNodeStateByIndex(int32 RuntimeNodeIndex)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:246

---

#### ReconcileNode { #reconcilenode }

```cpp
void ReconcileNode(FComposableCameraModifierNodeState & NodeState, const ComposableCameraModifier::T_PropertyModifier * DesiredModifiers, UComposableCameraModifierTransitionBase * TransitionOverride, bool bResolveTransitionsFromAssets, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:249

---

#### AddPropertyBinding { #addpropertybinding }

```cpp
FComposableCameraModifierPropertyState * AddPropertyBinding(FComposableCameraModifierNodeState & NodeState, FName PropertyName, UComposableCameraCameraNodeBase * TargetTemplate, UComposableCameraModifierTransitionBase * Transition, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:256

---

#### StartTransitionToModifier { #starttransitiontomodifier }

```cpp
void StartTransitionToModifier(FComposableCameraModifierPropertyState & PropertyState, bool bHasCapturedSource, UComposableCameraCameraNodeBase * TargetTemplate, UComposableCameraModifierTransitionBase * Transition, bool bUseLiveLowerSource, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:263

---

#### StartExitTransition { #startexittransition }

```cpp
void StartExitTransition(FComposableCameraModifierPropertyState & PropertyState, UComposableCameraModifierTransitionBase * Transition, bool bImmediate)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:271

---

#### ApplyProperty { #applyproperty }

```cpp
void ApplyProperty(FComposableCameraModifierNodeState & NodeState, FComposableCameraModifierPropertyState & PropertyState)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:276

---

#### ReleaseProperty { #releaseproperty }

```cpp
void ReleaseProperty(FComposableCameraModifierNodeState & NodeState, FComposableCameraModifierPropertyState & PropertyState)
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:280

---

#### PruneEmptyNodeStates { #pruneemptynodestates }

```cpp
void PruneEmptyNodeStates()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:284
