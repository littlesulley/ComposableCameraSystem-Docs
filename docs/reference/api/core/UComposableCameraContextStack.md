
# UComposableCameraContextStack { #ucomposablecameracontextstack }

```cpp
#include <ComposableCameraContextStack.h>
```

```cpp
class UComposableCameraContextStack
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:66

> **Inherits:** `UObject`

Camera context stack. The macro-level orchestrator.

Manages a LIFO stack of camera evaluation contexts, each owning its own Director and EvaluationTree. This is the first tier in the two-tier camera architecture:

* Tier 1 (this): Context stack for switching between camera "modes" (gameplay, UI, cinematic).
* Tier 2: Evaluation tree within each context for transitions between cameras of the same mode.

Normal Contexts are identified by configured FNames. Scoped systems may push collision-free internal temporary Contexts and must pop what they own. The stack is strict LIFO: new contexts push on top, popping removes from top (or by name).

Auto-pop: when the active context's running camera is transient and finishes, the context is automatically popped. The camera itself drives lifecycle, not the context.

Inter-context transitions use a reference leaf node in the evaluation tree: the new context's tree gets a reference leaf that evaluates the previous context's Director live, enabling smooth blending between contexts.

Popped directors release their tree ownership. Captured subtrees retain camera lifetimes; pending entries only observe those roots until the final snapshot is released.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UComposableCameraContextStack`](#ucomposablecameracontextstack-1)  |  |
| [`UComposableCameraDirector`](UComposableCameraDirector.md#ucomposablecameradirector) * | [`EnsureContext`](#ensurecontext)  | Ensure a context with the given name exists on the stack. If already present, returns its Director. If not, pushes a new context on top (LIFO) and returns its Director. |
| `FName` | [`PushTemporaryContext`](#pushtemporarycontext)  | Push a caller-owned temporary context above the current stack. |
| `void` | [`PopContext`](#popcontext)  | Pop a specific context by name. If the context is the active (top) context and a transition is available, the pop is animated: the previous context resumes with a transition from the popped context's Director. If the context is not the active one, it is removed immediately. Cannot pop the base (bottom) context if it is the last one remaining. |
| `void` | [`PopContextWithTransitionInstance`](#popcontextwithtransitioninstance)  |  |
| `void` | [`PopContextWithTransitionEvaluator`](#popcontextwithtransitionevaluator)  |  |
| `void` | [`PopActiveContext`](#popactivecontext)  | Pop the active (top) context. Used by TerminateCurrentCamera. Cannot pop the base context if it is the last one remaining. |
| `int32` | [`GetStackDepth`](#getstackdepth) `const` `inline` | Get the number of contexts on the stack. |
| [`UComposableCameraDirector`](UComposableCameraDirector.md#ucomposablecameradirector) * | [`GetActiveDirector`](#getactivedirector) `const` | Get the active (top) context's Director. Returns nullptr if the stack is empty. |
| [`UComposableCameraDirector`](UComposableCameraDirector.md#ucomposablecameradirector) * | [`GetDirectorForContext`](#getdirectorforcontext) `const` | Get the Director for a specific context by name. Returns nullptr if not on the stack. |
| `FName` | [`GetContextNameForDirector`](#getcontextnamefordirector) `const` | Resolve a specific director even when its context is below a modal. |
| [`UComposableCameraInstance`](../uobjects-other/UComposableCameraInstance.md#ucomposablecamerainstance) * | [`GetRunningCamera`](#getrunningcamera-1) `const` | Get the active context's running camera. Returns nullptr if the stack is empty. |
| `FName` | [`GetActiveContextName`](#getactivecontextname) `const` | Get the active context's name. Returns NAME_None if the stack is empty. |
| `bool` | [`IsBaseContextActive`](#isbasecontextactive) `const` `inline` | True when the base context is currently at the top of the stack. |
| `FName` | [`GetBaseContextName`](#getbasecontextname) `const` `inline` | Return the base context's name, or NAME_None if the stack is empty. |
| `FName` | [`FindLowestExternalContextAbove`](#findlowestexternalcontextabove) `const` | Find the lowest non-base context currently above all contexts in OwnedContexts whose ContextName is NOT in OwnedContexts (e.g. an active Cutscene or external gameplay override). Returns NAME_None when no external non-base context sits above OwnedContexts. |
| [`FComposableCameraPose`](../structs/FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-4) `nodiscard` | Evaluate the active context for this frame. Only the top context is ticked (unless a lower context is referenced by a reference leaf in the active context's tree, in which case it ticks through the reference). If the active context's running camera is transient and finished, auto-pops the context. |
| `void` | [`EvaluateInto`](#evaluateinto-1)  |  |
| `void` | [`DemoteNonTopTransientContextsToPending`](#demotenontoptransientcontextstopending)  | Remove non-top transient contexts after inter-context activation. Their directors release owned trees immediately; any captured subtree keeps its cameras alive until the final reference path is released. |
| `void` | [`BuildDebugSnapshot`](#builddebugsnapshot-1) `const` | Build a structured snapshot of the stack + each director's tree. The snapshot is the single source of truth for every debug consumer: the in-viewport 2D panel, the `showdebug camera` HUD, and any future dump command all format their text by walking this snapshot through [`ComposableCameraDebug::AppendTreeNodeLine`](../helpers/ComposableCameraDebug.md#appendtreenodeline). Contexts are emitted top->base (index 0 of OutSnapshot.Contexts = active/top) followed by all PendingDestroyEntries flagged bIsPendingDestroy = true. |

---

#### UComposableCameraContextStack { #ucomposablecameracontextstack-1 }

```cpp
UComposableCameraContextStack(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:71

---

#### EnsureContext { #ensurecontext }

```cpp
UComposableCameraDirector * EnsureContext(AComposableCameraPlayerCameraManager * PlayerCameraManager, FName ContextName)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:82

Ensure a context with the given name exists on the stack. If already present, returns its Director. If not, pushes a new context on top (LIFO) and returns its Director.

**Returns**

The Director for the context. Returns nullptr if the name is not registered.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The owning player camera manager. |
| `ContextName` | `FName` | The name identifying which context to ensure (must be in project settings). |

---

#### PushTemporaryContext { #pushtemporarycontext }

```cpp
FName PushTemporaryContext(AComposableCameraPlayerCameraManager * PlayerCameraManager, FName DebugNameHint = NAME_None, FName InsertBelowContextName = NAME_None)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:96

Push a caller-owned temporary context above the current stack.

Unlike EnsureContext, the generated name is internal and does not need to appear in project settings. The caller must later pop the returned name. This is intended for reversible, scoped overrides that must not replace a camera inside a gameplay-owned context.

A base context must already exist so popping can restore it. NAME_None is returned when no restorable context exists. DebugNameHint is sanitized and preserved in the generated name before a collision-free serial suffix.

---

#### PopContext { #popcontext }

```cpp
void PopContext(FName ContextName, AComposableCameraPlayerCameraManager * PlayerCameraManager = nullptr, UComposableCameraTransitionDataAsset * TransitionOverride = nullptr, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:113

Pop a specific context by name. If the context is the active (top) context and a transition is available, the pop is animated: the previous context resumes with a transition from the popped context's Director. If the context is not the active one, it is removed immediately. Cannot pop the base (bottom) context if it is the last one remaining.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `ContextName` | `FName` | The name of the context to pop. |
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The owning player camera manager (needed for camera creation during transition). |
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition data asset. If nullptr, falls back to the resume camera's EnterTransition. |
| `ActivationParams` | const [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) & | Optional activation params for the resume camera. |

---

#### PopContextWithTransitionInstance { #popcontextwithtransitioninstance }

```cpp
void PopContextWithTransitionInstance(FName ContextName, AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraTransitionBase * TransitionInstance, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:119

---

#### PopContextWithTransitionEvaluator { #popcontextwithtransitionevaluator }

```cpp
void PopContextWithTransitionEvaluator(FName ContextName, AComposableCameraPlayerCameraManager * PlayerCameraManager, TSharedPtr< FComposableCameraTransitionEvaluator > TransitionEvaluator, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:125

---

#### PopActiveContext { #popactivecontext }

```cpp
void PopActiveContext(AComposableCameraPlayerCameraManager * PlayerCameraManager = nullptr, UComposableCameraTransitionDataAsset * TransitionOverride = nullptr, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams())
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:139

Pop the active (top) context. Used by TerminateCurrentCamera. Cannot pop the base context if it is the last one remaining.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `PlayerCameraManager` | [`AComposableCameraPlayerCameraManager`](../actors/AComposableCameraPlayerCameraManager.md#acomposablecameraplayercameramanager) * | The owning player camera manager. |
| `TransitionOverride` | [`UComposableCameraTransitionDataAsset`](../data-assets/UComposableCameraTransitionDataAsset.md#ucomposablecameratransitiondataasset) * | Optional transition data asset override. |
| `ActivationParams` | const [`FComposableCameraActivateParams`](../structs/FComposableCameraActivateParams.md#fcomposablecameraactivateparams) & | Optional activation params for the resume camera. |

---

#### GetStackDepth { #getstackdepth }

`const` `inline`

```cpp
inline int32 GetStackDepth() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:145

Get the number of contexts on the stack.

---

#### GetActiveDirector { #getactivedirector }

`const`

```cpp
UComposableCameraDirector * GetActiveDirector() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:148

Get the active (top) context's Director. Returns nullptr if the stack is empty.

---

#### GetDirectorForContext { #getdirectorforcontext }

`const`

```cpp
UComposableCameraDirector * GetDirectorForContext(FName ContextName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:151

Get the Director for a specific context by name. Returns nullptr if not on the stack.

---

#### GetContextNameForDirector { #getcontextnamefordirector }

`const`

```cpp
FName GetContextNameForDirector(const UComposableCameraDirector * Director) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:154

Resolve a specific director even when its context is below a modal.

---

#### GetRunningCamera { #getrunningcamera-1 }

`const`

```cpp
UComposableCameraInstance * GetRunningCamera() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:157

Get the active context's running camera. Returns nullptr if the stack is empty.

---

#### GetActiveContextName { #getactivecontextname }

`const`

```cpp
FName GetActiveContextName() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:160

Get the active context's name. Returns NAME_None if the stack is empty.

---

#### IsBaseContextActive { #isbasecontextactive }

`const` `inline`

```cpp
inline bool IsBaseContextActive() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:163

True when the base context is currently at the top of the stack.

---

#### GetBaseContextName { #getbasecontextname }

`const` `inline`

```cpp
inline FName GetBaseContextName() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:166

Return the base context's name, or NAME_None if the stack is empty.

---

#### FindLowestExternalContextAbove { #findlowestexternalcontextabove }

`const`

```cpp
FName FindLowestExternalContextAbove(TConstArrayView< FName > OwnedContexts) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:183

Find the lowest non-base context currently above all contexts in OwnedContexts whose ContextName is NOT in OwnedContexts (e.g. an active Cutscene or external gameplay override). Returns NAME_None when no external non-base context sits above OwnedContexts.

---

#### Evaluate { #evaluate-4 }

`nodiscard`

```cpp
[[nodiscard]] FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:193

Evaluate the active context for this frame. Only the top context is ticked (unless a lower context is referenced by a reference leaf in the active context's tree, in which case it ticks through the reference). If the active context's running camera is transient and finished, auto-pops the context.

**Returns**

The final camera pose for this frame.

---

#### EvaluateInto { #evaluateinto-1 }

```cpp
void EvaluateInto(float DeltaTime, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:194

---

#### DemoteNonTopTransientContextsToPending { #demotenontoptransientcontextstopending }

```cpp
void DemoteNonTopTransientContextsToPending()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:201

Remove non-top transient contexts after inter-context activation. Their directors release owned trees immediately; any captured subtree keeps its cameras alive until the final reference path is released.

---

#### BuildDebugSnapshot { #builddebugsnapshot-1 }

`const`

```cpp
void BuildDebugSnapshot(FComposableCameraContextStackSnapshot & OutSnapshot) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:210

Build a structured snapshot of the stack + each director's tree. The snapshot is the single source of truth for every debug consumer: the in-viewport 2D panel, the `showdebug camera` HUD, and any future dump command all format their text by walking this snapshot through [`ComposableCameraDebug::AppendTreeNodeLine`](../helpers/ComposableCameraDebug.md#appendtreenodeline). Contexts are emitted top->base (index 0 of OutSnapshot.Contexts = active/top) followed by all PendingDestroyEntries flagged bIsPendingDestroy = true.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AddReferencedObjects`](#addreferencedobjects-4) `static` |  |

---

#### AddReferencedObjects { #addreferencedobjects-4 }

`static`

```cpp
static void AddReferencedObjects(UObject * InThis, FReferenceCollector & Collector)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:213

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraContextEntry`](../structs/FComposableCameraContextEntry.md#fcomposablecameracontextentry) > | [`Entries`](#entries)  | Stack entries in LIFO order (index 0 = base, Last() = active/top). |
| TArray< [`FComposableCameraContextEntry`](../structs/FComposableCameraContextEntry.md#fcomposablecameracontextentry) > | [`PendingDestroyEntries`](#pendingdestroyentries)  | Popped contexts retain patch ownership until their last snapshot is released, including snapshots whose original root has been replaced by pruning. |
| `uint64` | [`NextTemporaryContextSerial`](#nexttemporarycontextserial)  | Monotonic suffix for collision-free internal temporary context names. |

---

#### Entries { #entries }

```cpp
TArray< FComposableCameraContextEntry > Entries
```

Type: TArray< [`FComposableCameraContextEntry`](../structs/FComposableCameraContextEntry.md#fcomposablecameracontextentry) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:218

Stack entries in LIFO order (index 0 = base, Last() = active/top).

---

#### PendingDestroyEntries { #pendingdestroyentries }

```cpp
TArray< FComposableCameraContextEntry > PendingDestroyEntries
```

Type: TArray< [`FComposableCameraContextEntry`](../structs/FComposableCameraContextEntry.md#fcomposablecameracontextentry) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:223

Popped contexts retain patch ownership until their last snapshot is released, including snapshots whose original root has been replaced by pruning.

---

#### NextTemporaryContextSerial { #nexttemporarycontextserial }

```cpp
uint64 NextTemporaryContextSerial = 0
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:236

Monotonic suffix for collision-free internal temporary context names.

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RetireContext`](#retirecontext)  | Release one exact Director instance; names never identify deferred cleanup. |
| `void` | [`PruneRetiredContexts`](#pruneretiredcontexts)  |  |
| `int32` | [`FindContextIndex`](#findcontextindex) `const` | Find the index of a context by name. Returns INDEX_NONE if not found. |
| `bool` | [`IsContextNameInUse`](#iscontextnameinuse) `const` | Includes active and pending-destroy entries. |
| `void` | [`PopActiveContextInternal`](#popactivecontextinternal)  | Internal: execute a pop of the active context with optional transition. Handles the transition setup, pending destruction, and cleanup. |

---

#### RetireContext { #retirecontext }

```cpp
void RetireContext(FComposableCameraContextEntry Entry)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:226

Release one exact Director instance; names never identify deferred cleanup.

---

#### PruneRetiredContexts { #pruneretiredcontexts }

```cpp
void PruneRetiredContexts()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:227

---

#### FindContextIndex { #findcontextindex }

`const`

```cpp
int32 FindContextIndex(FName ContextName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:230

Find the index of a context by name. Returns INDEX_NONE if not found.

---

#### IsContextNameInUse { #iscontextnameinuse }

`const`

```cpp
bool IsContextNameInUse(FName ContextName) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:233

Includes active and pending-destroy entries.

---

#### PopActiveContextInternal { #popactivecontextinternal }

```cpp
void PopActiveContextInternal(AComposableCameraPlayerCameraManager * PlayerCameraManager, UComposableCameraTransitionDataAsset * TransitionOverride, const FComposableCameraActivateParams & ActivationParams = FComposableCameraActivateParams(), UComposableCameraTransitionBase * DirectTransitionInstance = nullptr, TSharedPtr< FComposableCameraTransitionEvaluator > DirectTransitionEvaluator = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraContextStack.h:242

Internal: execute a pop of the active context with optional transition. Handles the transition setup, pending destruction, and cleanup.
