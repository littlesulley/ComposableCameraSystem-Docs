
# FGetActiveEditorViewport { #fgetactiveeditorviewport }

```cpp
#include <EditorHooks.h>
```

```cpp
struct FGetActiveEditorViewport
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:66

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGetActiveEditorViewportSize` | [`GetSizeDelegate`](#getsizedelegate) `static` |  |

---

#### GetSizeDelegate { #getsizedelegate }

`static`

```cpp
FGetActiveEditorViewportSize GetSizeDelegate
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:69

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`TryGetSize`](#trygetsize) `static` `inline` | Runtime-side helper. Routes through the delegate iff bound and we're in an editor build; silently returns false otherwise. |

---

#### TryGetSize { #trygetsize }

`static` `inline`

```cpp
static inline bool TryGetSize(FIntPoint & OutSize)
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:73

Runtime-side helper. Routes through the delegate iff bound and we're in an editor build; silently returns false otherwise.
