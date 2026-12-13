
# UMovieSceneComposableCameraInstanceSection { #umoviescenecomposablecamerainstancesection }

```cpp
#include <MovieSceneComposableCameraInstanceSection.h>
```

```cpp
class UMovieSceneComposableCameraInstanceSection
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:37

> **Inherits:** `UMovieSceneSection`, `IMovieSceneEntityProvider`

An activation/animation interval of its owning instance, not another camera instance.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraInstanceChannel`](../structs/FComposableCameraInstanceChannel.md#fcomposablecamerainstancechannel) > | [`Channels`](#channels)  |  |

---

#### Channels { #channels }

```cpp
TArray< FComposableCameraInstanceChannel > Channels
```

Type: TArray< [`FComposableCameraInstanceChannel`](../structs/FComposableCameraInstanceChannel.md#fcomposablecamerainstancechannel) >

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:43

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`UMovieSceneComposableCameraInstanceSection`](#umoviescenecomposablecamerainstancesection-1)  |  |
| `bool` | [`AddKey`](#addkey)  |  |
| `void` | [`Evaluate`](#evaluate-12) `const` |  |
| `void` | [`RebuildChannelProxy`](#rebuildchannelproxy)  |  |
| `EMovieSceneChannelProxyType` | [`CacheChannelProxy`](#cachechannelproxy) `virtual` `override` |  |
| `void` | [`PostLoad`](#postload-10) `virtual` `override` |  |
| `void` | [`ImportEntityImpl`](#importentityimpl-1) `virtual` `override` |  |

---

#### UMovieSceneComposableCameraInstanceSection { #umoviescenecomposablecamerainstancesection-1 }

```cpp
UMovieSceneComposableCameraInstanceSection(const FObjectInitializer & Initializer)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:41

---

#### AddKey { #addkey }

```cpp
bool AddKey(const FComposableCameraInstanceField & Field, FFrameNumber Time, EMovieSceneKeyInterpolation Interpolation = EMovieSceneKeyInterpolation::Auto)
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:44

---

#### Evaluate { #evaluate-12 }

`const`

```cpp
void Evaluate(FFrameTime Time, TArrayView< const FComposableCameraInstanceField > Fields) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:45

---

#### RebuildChannelProxy { #rebuildchannelproxy }

```cpp
void RebuildChannelProxy()
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:46

---

#### CacheChannelProxy { #cachechannelproxy }

`virtual` `override`

```cpp
virtual EMovieSceneChannelProxyType CacheChannelProxy() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:47

---

#### PostLoad { #postload-10 }

`virtual` `override`

```cpp
virtual void PostLoad() override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:48

---

#### ImportEntityImpl { #importentityimpl-1 }

`virtual` `override`

```cpp
virtual void ImportEntityImpl(UMovieSceneEntitySystemLinker * Linker, const UE::MovieScene::FEntityImportParams & Params, UE::MovieScene::FImportedEntity * Entity) override
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:54
