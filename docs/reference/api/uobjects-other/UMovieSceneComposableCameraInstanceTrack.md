
# UMovieSceneComposableCameraInstanceTrack { #umoviescenecomposablecamerainstancetrack }

```cpp
#include <MovieSceneComposableCameraInstanceTrack.h>
```

```cpp
class UMovieSceneComposableCameraInstanceTrack
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:17

> **Inherits:** `UMovieSceneNameableTrack`

One instance per object binding. This track owns configuration and activation; sibling tracks own parameters.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TObjectPtr< [`UComposableCameraInstanceData`](UComposableCameraInstanceData.md#ucomposablecamerainstancedata) > | [`Instance`](#instance-1)  |  |
| `FMovieSceneObjectBindingID` | [`OutputBinding`](#outputbinding)  |  |
| `TObjectPtr< UMovieSceneCameraCutSection >` | [`ManagedCut`](#managedcut)  | Only this generated Cut may be maintained by the instance editor. |

---

#### Instance { #instance-1 }

```cpp
TObjectPtr< UComposableCameraInstanceData > Instance
```

Type: TObjectPtr< [`UComposableCameraInstanceData`](UComposableCameraInstanceData.md#ucomposablecamerainstancedata) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:23

---

#### OutputBinding { #outputbinding }

```cpp
FMovieSceneObjectBindingID OutputBinding
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:25

---

#### ManagedCut { #managedcut }

```cpp
TObjectPtr< UMovieSceneCameraCutSection > ManagedCut
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:28

Only this generated Cut may be maintained by the instance editor.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UMovieSceneComposableCameraInstanceTrack`](#umoviescenecomposablecamerainstancetrack-1)  |  |
| `bool` | [`IsInMovieScene`](#isinmoviescene) `const` | Also accepts prototype root tracks, for non-destructive editor migration. |
| `void` | [`EvaluateParameters`](#evaluateparameters) `const` |  |
| `void` | [`PostLoad`](#postload-7) `virtual` `override` |  |
| `void` | [`AddSection`](#addsection-1) `virtual` `override` |  |
| `bool` | [`SupportsType`](#supportstype-1) `virtual` `const` `override` |  |
| `UMovieSceneSection *` | [`CreateNewSection`](#createnewsection-1) `virtual` `override` |  |
| `bool` | [`SupportsMultipleRows`](#supportsmultiplerows-1) `virtual` `const` `inline` `override` |  |
| `const TArray< UMovieSceneSection * > &` | [`GetAllSections`](#getallsections-1) `virtual` `const` `override` |  |
| `bool` | [`HasSection`](#hassection-1) `virtual` `const` `override` |  |
| `bool` | [`IsEmpty`](#isempty-3) `virtual` `const` `override` |  |
| `void` | [`RemoveSection`](#removesection-1) `virtual` `override` |  |
| `void` | [`RemoveSectionAt`](#removesectionat-1) `virtual` `override` |  |
| `void` | [`RemoveAllAnimationData`](#removeallanimationdata-1) `virtual` `override` |  |

---

#### UMovieSceneComposableCameraInstanceTrack { #umoviescenecomposablecamerainstancetrack-1 }

```cpp
UMovieSceneComposableCameraInstanceTrack(const FObjectInitializer & Initializer)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:21

---

#### IsInMovieScene { #isinmoviescene }

`const`

```cpp
bool IsInMovieScene() const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:30

Also accepts prototype root tracks, for non-destructive editor migration.

---

#### EvaluateParameters { #evaluateparameters }

`const`

```cpp
void EvaluateParameters(FFrameTime Time, TArrayView< const FComposableCameraInstanceField > Fields) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:36

---

#### PostLoad { #postload-7 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:37

---

#### AddSection { #addsection-1 }

`virtual` `override`

```cpp
virtual void AddSection(UMovieSceneSection & Section) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:38

---

#### SupportsType { #supportstype-1 }

`virtual` `const` `override`

```cpp
virtual bool SupportsType(TSubclassOf< UMovieSceneSection > SectionClass) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:39

---

#### CreateNewSection { #createnewsection-1 }

`virtual` `override`

```cpp
virtual UMovieSceneSection * CreateNewSection() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:40

---

#### SupportsMultipleRows { #supportsmultiplerows-1 }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool SupportsMultipleRows() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:41

---

#### GetAllSections { #getallsections-1 }

`virtual` `const` `override`

```cpp
virtual const TArray< UMovieSceneSection * > & GetAllSections() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:42

---

#### HasSection { #hassection-1 }

`virtual` `const` `override`

```cpp
virtual bool HasSection(const UMovieSceneSection & Section) const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:43

---

#### IsEmpty { #isempty-3 }

`virtual` `const` `override`

```cpp
virtual bool IsEmpty() const override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:44

---

#### RemoveSection { #removesection-1 }

`virtual` `override`

```cpp
virtual void RemoveSection(UMovieSceneSection & Section) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:45

---

#### RemoveSectionAt { #removesectionat-1 }

`virtual` `override`

```cpp
virtual void RemoveSectionAt(int32 Index) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:46

---

#### RemoveAllAnimationData { #removeallanimationdata-1 }

`virtual` `override`

```cpp
virtual void RemoveAllAnimationData() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:47

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`UMovieSceneComposableCameraInstanceTrack`](#umoviescenecomposablecamerainstancetrack) * | [`Find`](#find) `static` |  |
| [`UMovieSceneComposableCameraInstanceTrack`](#umoviescenecomposablecamerainstancetrack) * | [`FindForSection`](#findforsection) `static` |  |
| [`UMovieSceneComposableCameraInstanceSection`](UMovieSceneComposableCameraInstanceSection.md#umoviescenecomposablecamerainstancesection) * | [`FindActiveSection`](#findactivesection) `static` |  |
| `bool` | [`RepairConsolidatedMigratedCameraCuts`](#repairconsolidatedmigratedcameracuts) `static` | Repairs legacy multi-shot migrations where one consolidated CameraCutSection spanned multiple unmanaged InstanceTracks. |

---

#### Find { #find }

`static`

```cpp
static UMovieSceneComposableCameraInstanceTrack * Find(UMovieScene * Scene, FGuid Binding)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:31

---

#### FindForSection { #findforsection }

`static`

```cpp
static UMovieSceneComposableCameraInstanceTrack * FindForSection(const UMovieSceneSection & Section)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:32

---

#### FindActiveSection { #findactivesection }

`static`

```cpp
static UMovieSceneComposableCameraInstanceSection * FindActiveSection(const UMovieSceneTrack & Track, FFrameTime Time)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:33

---

#### RepairConsolidatedMigratedCameraCuts { #repairconsolidatedmigratedcameracuts }

`static`

```cpp
static bool RepairConsolidatedMigratedCameraCuts(UMovieScene & Scene)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:35

Repairs legacy multi-shot migrations where one consolidated CameraCutSection spanned multiple unmanaged InstanceTracks.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< TObjectPtr< UMovieSceneSection > >` | [`Sections`](#sections-1)  |  |

---

#### Sections { #sections-1 }

```cpp
TArray< TObjectPtr< UMovieSceneSection > > Sections
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceTrack.h:53
