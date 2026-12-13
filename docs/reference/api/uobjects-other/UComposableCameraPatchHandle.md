
# UComposableCameraPatchHandle { #ucomposablecamerapatchhandle }

```cpp
#include <ComposableCameraPatchHandle.h>
```

```cpp
class UComposableCameraPatchHandle
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:31

> **Inherits:** `UObject`

Caller-facing opaque handle to an active Patch.

Held weakly: when the underlying instance is removed (expired, context popped, Director destroyed), the handle's getters return defaulted values and IsActive returns false. Callers do not need to null-check the handle on every getter.

Construction is internal to [UComposableCameraPatchManager](UComposableCameraPatchManager.md#ucomposablecamerapatchmanager). Callers receive the handle from AddPatch and pass it to ExpirePatch / the BP getters.

GC lifetime caveat: the handle UObject itself has only a weak back-reference from the instance, so callers MUST keep the handle alive through their own strong reference. Blueprint usage is automatic: BP variables hold strong refs. C++ usage requires storing the handle in a UPROPERTY (or other GC-tracked location) on the owning class; a raw local pointer that goes out of scope will be collected, after which Manual-channel ExpirePatch becomes impossible (Duration / Condition channels still expire normally).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`BindInstance`](#bindinstance)  | Internal binding. Set by PatchManager::AddPatch immediately after handle construction. |
| `bool` | [`WasRequestIgnored`](#wasrequestignored) `const` `inline` | IgnoreIfActive returns an observer handle. Automatic cleanup belongs to the original caller. |
| [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) * | [`GetInstance`](#getinstance) `const` |  |
| `bool` | [`IsActive`](#isactive-1) `const` |  |
| [`EComposableCameraPatchPhase`](../enumerations/Enumerations.md#ecomposablecamerapatchphase) | [`GetPhase`](#getphase) `const` |  |
| `float` | [`GetAlpha`](#getalpha) `const` |  |
| `float` | [`GetElapsedTime`](#getelapsedtime-1) `const` |  |

---

#### BindInstance { #bindinstance }

```cpp
void BindInstance(UComposableCameraPatchInstance * InInstance, bool bInRequestIgnored = false)
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:37

Internal binding. Set by PatchManager::AddPatch immediately after handle construction.

---

#### WasRequestIgnored { #wasrequestignored }

`const` `inline`

```cpp
inline bool WasRequestIgnored() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:40

IgnoreIfActive returns an observer handle. Automatic cleanup belongs to the original caller.

---

#### GetInstance { #getinstance }

`const`

```cpp
UComposableCameraPatchInstance * GetInstance() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:42

---

#### IsActive { #isactive-1 }

`const`

```cpp
bool IsActive() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:44

---

#### GetPhase { #getphase }

`const`

```cpp
EComposableCameraPatchPhase GetPhase() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:46

---

#### GetAlpha { #getalpha }

`const`

```cpp
float GetAlpha() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:47

---

#### GetElapsedTime { #getelapsedtime-1 }

`const`

```cpp
float GetElapsedTime() const
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:48

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`bRequestIgnored`](#brequestignored)  |  |
| TWeakObjectPtr< [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) > | [`Instance`](#instance)  |  |

---

#### bRequestIgnored { #brequestignored }

```cpp
bool bRequestIgnored = false
```

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:51

---

#### Instance { #instance }

```cpp
TWeakObjectPtr< UComposableCameraPatchInstance > Instance
```

Type: TWeakObjectPtr< [`UComposableCameraPatchInstance`](UComposableCameraPatchInstance.md#ucomposablecamerapatchinstance) >

Defined in Source/ComposableCameraSystem/Public/Patches/ComposableCameraPatchHandle.h:54
