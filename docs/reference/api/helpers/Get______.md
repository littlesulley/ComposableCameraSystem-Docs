
# THasBaseStructure specialization { #get-8 }

```cpp
#include <ComposableCameraParameterBlock.h>
```

```cpp
template<typename T>
struct THasBaseStructure<T, std::void_t<decltype(TBaseStructure<T>::Get())>> : std::true_type {};
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:24

This specialization of [THasBaseStructure](../templates/THasBaseStructure.md) detects a usable `TBaseStructure<T>::Get()` expression.
