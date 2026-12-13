
# StaticStruct specializations { #staticstruct }

```cpp
#include <ComposableCameraParameterBlock.h>
```

```cpp
template<typename T>
struct THasStaticStruct<T, std::void_t<decltype(T::StaticStruct())>> : std::true_type {};
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:30

This specialization of [THasStaticStruct](../templates/THasStaticStruct.md) detects a usable `T::StaticStruct()` expression.

## TNodePinScriptStructResolver specialization { #staticstruct-1 }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename T>
struct TNodePinScriptStructResolver<T, std::void_t<decltype(T::StaticStruct())>>
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:138

The [node pin resolver](../templates/TNodePinScriptStructResolver.md) returns `T::StaticStruct()` for these types.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `const UScriptStruct *` | [`Get`](#get-10) `static` `inline` |  |

---

#### Get { #get-10 }

`static` `inline`

```cpp
static inline const UScriptStruct * Get()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:140
