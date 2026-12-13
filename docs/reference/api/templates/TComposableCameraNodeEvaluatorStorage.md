
# TComposableCameraNodeEvaluatorStorage { #tcomposablecameranodeevaluatorstorage }

```cpp
#include <ComposableCameraNodeEvaluatorStorage.h>
```

```cpp
template<typename BaseEvaluatorType>
class TComposableCameraNodeEvaluatorStorage
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:38

Contiguous 32-byte-aligned Arena allocator for non-UObject [FComposableCameraNodeEvaluator](../structs/FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator) instances.

Pre-reserving the total byte footprint computed by [FComposableCameraCompiledLayout](../structs/FComposableCameraCompiledLayout.md#fcomposablecameracompiledlayout) packs all camera and compute node evaluators (plus their inline [TCameraInterpolatorState](TCameraInterpolatorState.md#tcamerainterpolatorstate) members) into a single cache-local allocation with zero UObject creation and deterministic reverse-order destruction.

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`TComposableCameraNodeEvaluatorStorage`](#tcomposablecameranodeevaluatorstorage-1)  | Defaulted constructor. |
|  | [`TComposableCameraNodeEvaluatorStorage`](#tcomposablecameranodeevaluatorstorage-2) `inline` `noexcept` |  |
| [`TComposableCameraNodeEvaluatorStorage`](#tcomposablecameranodeevaluatorstorage) & | [`operator=`](#operator-25) `inline` `noexcept` |  |
|  | [`~TComposableCameraNodeEvaluatorStorage`](#tcomposablecameranodeevaluatorstorage-3) `inline` |  |
|  | [`TComposableCameraNodeEvaluatorStorage`](#tcomposablecameranodeevaluatorstorage-4)  | Deleted constructor. |
| [`TComposableCameraNodeEvaluatorStorage`](#tcomposablecameranodeevaluatorstorage) & | [`operator=`](#operator-26)  | Deleted assignment operator. |
| `void` | [`ReserveSingleSlab`](#reservesingleslab) `inline` | Ensure the primary slab can hold at least TotalBytes at MaxAlignment in a single block. Destroys any existing objects before resizing. |
| `TEnableIf< TPointerIsConvertibleFromTo< EvaluatorType, BaseEvaluatorType >::Value, EvaluatorType * >::Type` | [`BuildEvaluator`](#buildevaluator) `inline` |  |
| `void` | [`DestroyObjects`](#destroyobjects) `inline` |  |
| `int32` | [`NumObjects`](#numobjects) `const` `inline` |  |
| `uint32` | [`GetAllocatedBytes`](#getallocatedbytes) `const` `inline` |  |

---

#### TComposableCameraNodeEvaluatorStorage { #tcomposablecameranodeevaluatorstorage-1 }

```cpp
TComposableCameraNodeEvaluatorStorage() = default
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:44

Defaulted constructor.

---

#### TComposableCameraNodeEvaluatorStorage { #tcomposablecameranodeevaluatorstorage-2 }

`inline` `noexcept`

```cpp
inline TComposableCameraNodeEvaluatorStorage(TComposableCameraNodeEvaluatorStorage && Other) noexcept
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:46

---

#### operator= { #operator-25 }

`inline` `noexcept`

```cpp
inline TComposableCameraNodeEvaluatorStorage & operator=(TComposableCameraNodeEvaluatorStorage && Other) noexcept
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:52

---

#### ~TComposableCameraNodeEvaluatorStorage { #tcomposablecameranodeevaluatorstorage-3 }

`inline`

```cpp
inline ~TComposableCameraNodeEvaluatorStorage()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:63

---

#### TComposableCameraNodeEvaluatorStorage { #tcomposablecameranodeevaluatorstorage-4 }

```cpp
TComposableCameraNodeEvaluatorStorage(const TComposableCameraNodeEvaluatorStorage &) = delete
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:68

Deleted constructor.

---

#### operator= { #operator-26 }

```cpp
TComposableCameraNodeEvaluatorStorage & operator=(const TComposableCameraNodeEvaluatorStorage &) = delete
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:69

Deleted assignment operator.

---

#### ReserveSingleSlab { #reservesingleslab }

`inline`

```cpp
inline void ReserveSingleSlab(uint32 TotalBytes, uint32 MaxAlignment = DefaultPageAlignment, int32 ExpectedCount = 0)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:75

Ensure the primary slab can hold at least TotalBytes at MaxAlignment in a single block. Destroys any existing objects before resizing.

---

#### BuildEvaluator { #buildevaluator }

`inline`

```cpp
template<typename EvaluatorType, typename... ArgTypes> inline TEnableIf< TPointerIsConvertibleFromTo< EvaluatorType, BaseEvaluatorType >::Value, EvaluatorType * >::Type BuildEvaluator(ArgTypes &&... InArgs)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:104

---

#### DestroyObjects { #destroyobjects }

`inline`

```cpp
inline void DestroyObjects(bool bFreeMemory = false)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:112

---

#### NumObjects { #numobjects }

`const` `inline`

```cpp
inline int32 NumObjects() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:144

---

#### GetAllocatedBytes { #getallocatedbytes }

`const` `inline`

```cpp
inline uint32 GetAllocatedBytes() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:146

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint32` | [`DefaultPageCapacity`](#defaultpagecapacity) `static` `constexpr` |  |
| `uint32` | [`DefaultPageAlignment`](#defaultpagealignment) `static` `constexpr` |  |

---

#### DefaultPageCapacity { #defaultpagecapacity }

`static` `constexpr`

```cpp
uint32 DefaultPageCapacity = 512
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:41

---

#### DefaultPageAlignment { #defaultpagealignment }

`static` `constexpr`

```cpp
uint32 DefaultPageAlignment = 32
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:42

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< FPage, TInlineAllocator< 2 > >` | [`Pages`](#pages)  |  |
| `TArray< BaseEvaluatorType *, TInlineAllocator< 12 > >` | [`BuiltObjects`](#builtobjects)  |  |

---

#### Pages { #pages }

```cpp
TArray< FPage, TInlineAllocator< 2 > > Pages
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:192

---

#### BuiltObjects { #builtobjects }

```cpp
TArray< BaseEvaluatorType *, TInlineAllocator< 12 > > BuiltObjects
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:193

### Private Methods

| Return | Name | Description |
|--------|------|-------------|
| `void *` | [`AllocateRaw`](#allocateraw) `inline` |  |

---

#### AllocateRaw { #allocateraw }

`inline`

```cpp
inline void * AllocateRaw(uint32 Sizeof, uint32 Alignof)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluatorStorage.h:157
