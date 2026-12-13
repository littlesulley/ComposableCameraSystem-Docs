
# FComposableCameraNodeEvaluatorBuilder { #fcomposablecameranodeevaluatorbuilder }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
struct FComposableCameraNodeEvaluatorBuilder
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:392

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraNodeEvaluatorStorage`](../helpers/Typedefs.md#fcomposablecameranodeevaluatorstorage) & | [`Storage`](#storage-1)  |  |
| [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) * | [`OwningEvaluator`](#owningevaluator-3)  |  |
| `UObject *` | [`SubobjectOuter`](#subobjectouter)  |  |
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex-5)  |  |
| `bool` | [`bWrapExistingInstanceInPlace`](#bwrapexistinginstanceinplace)  | True when wrapping an already-instantiated ad-hoc UObject node (e.g. unit-test `GetCameraNodes().Add(Node)`). |

---

#### Storage { #storage-1 }

```cpp
FComposableCameraNodeEvaluatorStorage & Storage
```

Type: [`FComposableCameraNodeEvaluatorStorage`](../helpers/Typedefs.md#fcomposablecameranodeevaluatorstorage) &

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:394

---

#### OwningEvaluator { #owningevaluator-3 }

```cpp
FComposableCameraEvaluator * OwningEvaluator = nullptr
```

Type: [`FComposableCameraEvaluator`](FComposableCameraEvaluator.md#fcomposablecameraevaluator) *

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:395

---

#### SubobjectOuter { #subobjectouter }

```cpp
UObject * SubobjectOuter = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:396

---

#### RuntimeNodeIndex { #runtimenodeindex-5 }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:397

---

#### bWrapExistingInstanceInPlace { #bwrapexistinginstanceinplace }

```cpp
bool bWrapExistingInstanceInPlace = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:399

True when wrapping an already-instantiated ad-hoc UObject node (e.g. unit-test `GetCameraNodes().Add(Node)`).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraNodeEvaluatorBuilder`](#fcomposablecameranodeevaluatorbuilder-1) `inline` |  |
| `EvaluatorType *` | [`Build`](#build) `inline` |  |

---

#### FComposableCameraNodeEvaluatorBuilder { #fcomposablecameranodeevaluatorbuilder-1 }

`inline`

```cpp
inline FComposableCameraNodeEvaluatorBuilder(FComposableCameraNodeEvaluatorStorage & InStorage, FComposableCameraEvaluator * InOwningEvaluator, UObject * InSubobjectOuter, int32 InRuntimeNodeIndex, bool bInWrapExisting = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:401

---

#### Build { #build }

`inline`

```cpp
template<typename EvaluatorType, typename... ArgTypes> inline EvaluatorType * Build(const UComposableCameraCameraNodeBase * TemplateNode, ArgTypes &&... InArgs)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:416
