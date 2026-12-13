
# THasBaseStructure { #thasbasestructure }

```cpp
#include <ComposableCameraParameterBlock.h>
```

```cpp
template<typename T, typename = void>
struct THasBaseStructure
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraParameterBlock.h:21

> **Inherits:** `false_type`

TBaseStructure covers native engine structs without StaticStruct(); fallback to T::StaticStruct() covers custom C++ POD USTRUCTs.
