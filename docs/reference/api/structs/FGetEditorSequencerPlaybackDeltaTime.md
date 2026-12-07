
# FGetEditorSequencerPlaybackDeltaTime { #fgeteditorsequencerplaybackdeltatime }

```cpp
#include <EditorHooks.h>
```

```cpp
struct FGetEditorSequencerPlaybackDeltaTime
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:101

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FGetEditorSequencerPlaybackDelta` | [`GetDeltaTimeDelegate`](#getdeltatimedelegate) `static` |  |

---

#### GetDeltaTimeDelegate { #getdeltatimedelegate }

`static`

```cpp
FGetEditorSequencerPlaybackDelta GetDeltaTimeDelegate
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:104

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`TryGetDeltaTime`](#trygetdeltatime) `static` `inline` |  |

---

#### TryGetDeltaTime { #trygetdeltatime }

`static` `inline`

```cpp
static inline bool TryGetDeltaTime(const AActor * SpawnedActor, float WorldDeltaTime, float & OutDeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/EditorHooks/EditorHooks.h:106
