
# UMovieSceneComposableCameraInstanceParameterTrack { #umoviescenecomposablecamerainstanceparametertrack }

```cpp
#include <MovieSceneComposableCameraInstanceParameterTrack.h>
```

```cpp
class UMovieSceneComposableCameraInstanceParameterTrack
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:9

> **Inherits:** `UMovieSceneNameableTrack`

A native parameter lane under the instance's object binding. Owns animation, not another instance.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`Input`](#input-3)  |  |

---

#### Input { #input-3 }

```cpp
FName Input
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:14

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`GetTrackName`](#gettrackname) `virtual` `const` `inline` `override` |  |
| `void` | [`AddSection`](#addsection-2) `virtual` `override` |  |
| `bool` | [`SupportsType`](#supportstype-2) `virtual` `const` `override` |  |
| `UMovieSceneSection *` | [`CreateNewSection`](#createnewsection-2) `virtual` `override` |  |
| `const TArray< UMovieSceneSection * > &` | [`GetAllSections`](#getallsections-2) `virtual` `const` `inline` `override` |  |
| `bool` | [`HasSection`](#hassection-2) `virtual` `const` `inline` `override` |  |
| `bool` | [`IsEmpty`](#isempty-4) `virtual` `const` `inline` `override` |  |
| `void` | [`RemoveSection`](#removesection-2) `virtual` `inline` `override` |  |
| `void` | [`RemoveSectionAt`](#removesectionat-2) `virtual` `inline` `override` |  |
| `void` | [`RemoveAllAnimationData`](#removeallanimationdata-2) `virtual` `inline` `override` |  |
| `bool` | [`SupportsMultipleRows`](#supportsmultiplerows-2) `virtual` `const` `inline` `override` |  |

---

#### GetTrackName { #gettrackname }

`virtual` `const` `inline` `override`

```cpp
virtual inline FName GetTrackName() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:15

---

#### AddSection { #addsection-2 }

`virtual` `override`

```cpp
virtual void AddSection(UMovieSceneSection & Section) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:16

---

#### SupportsType { #supportstype-2 }

`virtual` `const` `override`

```cpp
virtual bool SupportsType(TSubclassOf< UMovieSceneSection > Type) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:17

---

#### CreateNewSection { #createnewsection-2 }

`virtual` `override`

```cpp
virtual UMovieSceneSection * CreateNewSection() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:18

---

#### GetAllSections { #getallsections-2 }

`virtual` `const` `inline` `override`

```cpp
virtual inline const TArray< UMovieSceneSection * > & GetAllSections() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:19

---

#### HasSection { #hassection-2 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool HasSection(const UMovieSceneSection & Section) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:20

---

#### IsEmpty { #isempty-4 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool IsEmpty() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:21

---

#### RemoveSection { #removesection-2 }

`virtual` `inline` `override`

```cpp
virtual inline void RemoveSection(UMovieSceneSection & Section) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:22

---

#### RemoveSectionAt { #removesectionat-2 }

`virtual` `inline` `override`

```cpp
virtual inline void RemoveSectionAt(int32 Index) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:23

---

#### RemoveAllAnimationData { #removeallanimationdata-2 }

`virtual` `inline` `override`

```cpp
virtual inline void RemoveAllAnimationData() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:24

---

#### SupportsMultipleRows { #supportsmultiplerows-2 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool SupportsMultipleRows() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:25

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< TObjectPtr< UMovieSceneSection > >` | [`Sections`](#sections-2)  |  |

---

#### Sections { #sections-2 }

```cpp
TArray< TObjectPtr< UMovieSceneSection > > Sections
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceParameterTrack.h:28
