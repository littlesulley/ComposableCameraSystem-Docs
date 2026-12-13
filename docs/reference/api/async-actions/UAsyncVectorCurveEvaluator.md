
# UAsyncVectorCurveEvaluator { #uasyncvectorcurveevaluator }

```cpp
#include <AsyncVectorCurveEvaluator.h>
```

```cpp
class UAsyncVectorCurveEvaluator
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:18

> **Inherits:** `UBlueprintAsyncActionBase`, `FTickableGameObject`

An async action evaluating a given vector curve lasting for a given duration.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnTickVectorCurve` | [`OnTick`](#ontick-1)  |  |
| `FOnCompleteVectorCurve` | [`OnComplete`](#oncomplete-1)  |  |

---

#### OnTick { #ontick-1 }

```cpp
FOnTickVectorCurve OnTick
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:35

---

#### OnComplete { #oncomplete-1 }

```cpp
FOnCompleteVectorCurve OnComplete
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:38

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Tick`](#tick-1) `virtual` `override` |  |
| `TStatId` | [`GetStatId`](#getstatid-1) `virtual` `const` `override` |  |
| `bool` | [`IsTickable`](#istickable-1) `virtual` `const` `override` |  |
| `UWorld *` | [`GetTickableGameObjectWorld`](#gettickablegameobjectworld-1) `virtual` `const` `inline` `override` |  |
| `void` | [`BeginDestroy`](#begindestroy-2) `virtual` `override` |  |

---

#### Tick { #tick-1 }

`virtual` `override`

```cpp
virtual void Tick(float DeltaTime) override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:25

---

#### GetStatId { #getstatid-1 }

`virtual` `const` `override`

```cpp
virtual TStatId GetStatId() const override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:26

---

#### IsTickable { #istickable-1 }

`virtual` `const` `override`

```cpp
virtual bool IsTickable() const override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:27

---

#### GetTickableGameObjectWorld { #gettickablegameobjectworld-1 }

`virtual` `const` `inline` `override`

```cpp
virtual inline UWorld * GetTickableGameObjectWorld() const override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:28

---

#### BeginDestroy { #begindestroy-2 }

`virtual` `override`

```cpp
virtual void BeginDestroy() override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:29

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`UAsyncVectorCurveEvaluator`](#uasyncvectorcurveevaluator) * | [`AsyncVectorCurveEvaluator`](#asyncvectorcurveevaluator) `static` |  |

---

#### AsyncVectorCurveEvaluator { #asyncvectorcurveevaluator }

`static`

```cpp
static UAsyncVectorCurveEvaluator * AsyncVectorCurveEvaluator(UObject * WorldContextObject, UCurveVector * Curve, float Duration)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:32

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< UCurveVector >` | [`Curve`](#curve-1)  |  |
| `TWeakObjectPtr< UWorld >` | [`CachedWorld`](#cachedworld-2)  |  |
| `FDelegateHandle` | [`WorldCleanupHandle`](#worldcleanuphandle-2)  |  |
| `bool` | [`bHadWorldContext`](#bhadworldcontext-1)  |  |
| `float` | [`Duration`](#duration-1)  |  |
| `float` | [`ElapsedTime`](#elapsedtime-1)  |  |
| `bool` | [`bShouldTick`](#bshouldtick-1)  |  |

---

#### Curve { #curve-1 }

```cpp
TObjectPtr< UCurveVector > Curve { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:45

---

#### CachedWorld { #cachedworld-2 }

```cpp
TWeakObjectPtr< UWorld > CachedWorld
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:47

---

#### WorldCleanupHandle { #worldcleanuphandle-2 }

```cpp
FDelegateHandle WorldCleanupHandle
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:48

---

#### bHadWorldContext { #bhadworldcontext-1 }

```cpp
bool bHadWorldContext { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:49

---

#### Duration { #duration-1 }

```cpp
float Duration { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:51

---

#### ElapsedTime { #elapsedtime-1 }

```cpp
float ElapsedTime { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:52

---

#### bShouldTick { #bshouldtick-1 }

```cpp
bool bShouldTick { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:58

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`StopAndCleanup`](#stopandcleanup-1)  |  |
| `void` | [`HandleWorldCleanup`](#handleworldcleanup-2)  |  |

---

#### StopAndCleanup { #stopandcleanup-1 }

```cpp
void StopAndCleanup()
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:41

---

#### HandleWorldCleanup { #handleworldcleanup-2 }

```cpp
void HandleWorldCleanup(UWorld * World, bool bSessionEnded, bool bCleanupResources)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncVectorCurveEvaluator.h:42
