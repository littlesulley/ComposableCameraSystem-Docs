
# FComposableCameraInstanceChannel { #fcomposablecamerainstancechannel }

```cpp
#include <MovieSceneComposableCameraInstanceSection.h>
```

```cpp
struct FComposableCameraInstanceChannel
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:20

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`Input`](#input-2)  |  |
| [`EComposableCameraInstanceFieldType`](../enumerations/Enumerations.md#ecomposablecamerainstancefieldtype) | [`Type`](#type-2)  |  |
| `FMovieSceneDoubleChannel` | [`Number`](#number)  |  |
| `FMovieSceneIntegerChannel` | [`Integer`](#integer)  |  |
| `FMovieSceneBoolChannel` | [`Boolean`](#boolean)  |  |

---

#### Input { #input-2 }

```cpp
FName Input
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:24

---

#### Type { #type-2 }

```cpp
EComposableCameraInstanceFieldType Type = EComposableCameraInstanceFieldType::Number
```

Type: [`EComposableCameraInstanceFieldType`](../enumerations/Enumerations.md#ecomposablecamerainstancefieldtype)

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:26

---

#### Number { #number }

```cpp
FMovieSceneDoubleChannel Number
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:28

---

#### Integer { #integer }

```cpp
FMovieSceneIntegerChannel Integer
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:30

---

#### Boolean { #boolean }

```cpp
FMovieSceneBoolChannel Boolean
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/MovieSceneComposableCameraInstanceSection.h:32
