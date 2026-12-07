
# UMovieSceneComposableCameraPatchTrack { #umoviescenecomposablecamerapatchtrack }

```cpp
#include <MovieSceneComposableCameraPatchTrack.h>
```

```cpp
class UMovieSceneComposableCameraPatchTrack
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:36

> **Inherits:** `UMovieSceneNameableTrack`

Root-level Sequencer track that drives Composable Camera Patches.

Each section on the track represents one Patch activation window (asset + params + parameter bag); when a section enters its TrueRange the runtime fires AddCameraPatch, when it exits ExpireCameraPatch fires.

Root track (no object binding) by design. Patches live on the Director resolved through PlayerIndex + ContextName on the section, mirroring the BP `AddCameraPatch` library entry. This avoids forcing designers to bind the track to the PCM (which is itself transient and hard to bind cleanly in Sequencer); the section's own properties carry the addressing info.

Multi-row support is on so designers can stack overlapping patches in the same track (different LayerIndex per section, sorted by PatchManager). Each section is independent. Sections do not blend with each other; the patch compositor's LayerIndex order does. Easing on each section is enabled and fed into the patch's envelope (EnterDuration / ExitDuration overrides) by the TrackInstance.

Modeled on UMovieSceneCVarTrack: same ImportEntityImpl-via-section pattern, same per-section TrackInstance dispatch through the engine's UMovieSceneTrackInstanceSystem. Track itself stores no animation data - sections own everything.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UMovieSceneComposableCameraPatchTrack`](#umoviescenecomposablecamerapatchtrack-1)  |  |
| `void` | [`AddSection`](#addsection) `virtual` `override` |  |
| `bool` | [`SupportsType`](#supportstype) `virtual` `const` `override` |  |
| `UMovieSceneSection *` | [`CreateNewSection`](#createnewsection) `virtual` `override` |  |
| `bool` | [`SupportsMultipleRows`](#supportsmultiplerows) `virtual` `const` `inline` `override` |  |
| `EMovieSceneTrackEasingSupportFlags` | [`SupportsEasing`](#supportseasing) `virtual` `const` `override` |  |
| `const TArray< UMovieSceneSection * > &` | [`GetAllSections`](#getallsections) `virtual` `const` `override` |  |
| `bool` | [`HasSection`](#hassection) `virtual` `const` `override` |  |
| `bool` | [`IsEmpty`](#isempty-1) `virtual` `const` `override` |  |
| `void` | [`RemoveSection`](#removesection) `virtual` `override` |  |
| `void` | [`RemoveSectionAt`](#removesectionat) `virtual` `override` |  |
| `void` | [`RemoveAllAnimationData`](#removeallanimationdata) `virtual` `override` |  |

---

#### UMovieSceneComposableCameraPatchTrack { #umoviescenecomposablecamerapatchtrack-1 }

```cpp
UMovieSceneComposableCameraPatchTrack(const FObjectInitializer & ObjectInitializer)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:41

---

#### AddSection { #addsection }

`virtual` `override`

```cpp
virtual void AddSection(UMovieSceneSection & Section) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:44

---

#### SupportsType { #supportstype }

`virtual` `const` `override`

```cpp
virtual bool SupportsType(TSubclassOf< UMovieSceneSection > SectionClass) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:45

---

#### CreateNewSection { #createnewsection }

`virtual` `override`

```cpp
virtual UMovieSceneSection * CreateNewSection() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:46

---

#### SupportsMultipleRows { #supportsmultiplerows }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool SupportsMultipleRows() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:47

---

#### SupportsEasing { #supportseasing }

`virtual` `const` `override`

```cpp
virtual EMovieSceneTrackEasingSupportFlags SupportsEasing(FMovieSceneSupportsEasingParams & Params) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:48

---

#### GetAllSections { #getallsections }

`virtual` `const` `override`

```cpp
virtual const TArray< UMovieSceneSection * > & GetAllSections() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:49

---

#### HasSection { #hassection }

`virtual` `const` `override`

```cpp
virtual bool HasSection(const UMovieSceneSection & Section) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:50

---

#### IsEmpty { #isempty-1 }

`virtual` `const` `override`

```cpp
virtual bool IsEmpty() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:51

---

#### RemoveSection { #removesection }

`virtual` `override`

```cpp
virtual void RemoveSection(UMovieSceneSection & Section) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:52

---

#### RemoveSectionAt { #removesectionat }

`virtual` `override`

```cpp
virtual void RemoveSectionAt(int32 SectionIndex) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:53

---

#### RemoveAllAnimationData { #removeallanimationdata }

`virtual` `override`

```cpp
virtual void RemoveAllAnimationData() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:54

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< TObjectPtr< UMovieSceneSection > >` | [`Sections`](#sections)  |  |

---

#### Sections { #sections }

```cpp
TArray< TObjectPtr< UMovieSceneSection > > Sections
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraPatchTrack.h:62
