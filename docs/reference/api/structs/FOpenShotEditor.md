
# FOpenShotEditor { #fopenshoteditor }

```cpp
#include <EditorHooks.h>
```

```cpp
struct FOpenShotEditor
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:31

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOpenShotEditorRequest` | [`OpenShotEditorDelegate`](#openshoteditordelegate) `static` | Bound by the editor module; a no-op in cooked / non-editor builds. |

---

#### OpenShotEditorDelegate { #openshoteditordelegate }

`static`

```cpp
FOpenShotEditorRequest OpenShotEditorDelegate
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:35

Bound by the editor module; a no-op in cooked / non-editor builds.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Open`](#open) `static` `inline` | Runtime-side helper. Routes through the delegate iff bound and we're in an editor build; silently no-ops otherwise. Safe to call from any WITH_EDITOR-conditional UFUNCTION body. |

---

#### Open { #open }

`static` `inline`

```cpp
static inline void Open(FComposableCameraShot * Shot, UObject * HostObject)
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:40

Runtime-side helper. Routes through the delegate iff bound and we're in an editor build; silently no-ops otherwise. Safe to call from any WITH_EDITOR-conditional UFUNCTION body.
