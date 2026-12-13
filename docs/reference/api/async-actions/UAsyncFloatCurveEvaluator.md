
# UAsyncFloatCurveEvaluator { #uasyncfloatcurveevaluator }

```cpp
#include <AsyncFloatCurveEvaluator.h>
```

```cpp
class UAsyncFloatCurveEvaluator
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:18

> **Inherits:** `UBlueprintAsyncActionBase`, `FTickableGameObject`

An async action evaluating a given float curve lasting for a given duration.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FOnTickFloatCurve` | [`OnTick`](#ontick)  |  |
| `FOnCompleteFloatCurve` | [`OnComplete`](#oncomplete)  |  |

---

#### OnTick { #ontick }

```cpp
FOnTickFloatCurve OnTick
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:35

---

#### OnComplete { #oncomplete }

```cpp
FOnCompleteFloatCurve OnComplete
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:38

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Tick`](#tick) `virtual` `override` |  |
| `TStatId` | [`GetStatId`](#getstatid) `virtual` `const` `override` |  |
| `bool` | [`IsTickable`](#istickable) `virtual` `const` `override` |  |
| `UWorld *` | [`GetTickableGameObjectWorld`](#gettickablegameobjectworld) `virtual` `const` `inline` `override` |  |
| `void` | [`BeginDestroy`](#begindestroy) `virtual` `override` |  |

---

#### Tick { #tick }

`virtual` `override`

```cpp
virtual void Tick(float DeltaTime) override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:25

---

#### GetStatId { #getstatid }

`virtual` `const` `override`

```cpp
virtual TStatId GetStatId() const override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:26

---

#### IsTickable { #istickable }

`virtual` `const` `override`

```cpp
virtual bool IsTickable() const override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:27

---

#### GetTickableGameObjectWorld { #gettickablegameobjectworld }

`virtual` `const` `inline` `override`

```cpp
virtual inline UWorld * GetTickableGameObjectWorld() const override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:28

---

#### BeginDestroy { #begindestroy }

`virtual` `override`

```cpp
virtual void BeginDestroy() override
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:29

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`UAsyncFloatCurveEvaluator`](#uasyncfloatcurveevaluator) * | [`AsyncFloatCurveEvaluator`](#asyncfloatcurveevaluator) `static` |  |

---

#### AsyncFloatCurveEvaluator { #asyncfloatcurveevaluator }

`static`

```cpp
static UAsyncFloatCurveEvaluator * AsyncFloatCurveEvaluator(UObject * WorldContextObject, UCurveFloat * Curve, float Duration)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:32

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< UCurveFloat >` | [`Curve`](#curve)  |  |
| `TWeakObjectPtr< UWorld >` | [`CachedWorld`](#cachedworld)  |  |
| `FDelegateHandle` | [`WorldCleanupHandle`](#worldcleanuphandle)  |  |
| `bool` | [`bHadWorldContext`](#bhadworldcontext)  |  |
| `float` | [`Duration`](#duration)  |  |
| `float` | [`ElapsedTime`](#elapsedtime)  |  |
| `bool` | [`bShouldTick`](#bshouldtick)  |  |

---

#### Curve { #curve }

```cpp
TObjectPtr< UCurveFloat > Curve { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:45

---

#### CachedWorld { #cachedworld }

```cpp
TWeakObjectPtr< UWorld > CachedWorld
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:47

---

#### WorldCleanupHandle { #worldcleanuphandle }

```cpp
FDelegateHandle WorldCleanupHandle
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:48

---

#### bHadWorldContext { #bhadworldcontext }

```cpp
bool bHadWorldContext { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:49

---

#### Duration { #duration }

```cpp
float Duration { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:51

---

#### ElapsedTime { #elapsedtime }

```cpp
float ElapsedTime { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:52

---

#### bShouldTick { #bshouldtick }

```cpp
bool bShouldTick { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:58

### Protected Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`StopAndCleanup`](#stopandcleanup)  |  |
| `void` | [`HandleWorldCleanup`](#handleworldcleanup)  |  |

---

#### StopAndCleanup { #stopandcleanup }

```cpp
void StopAndCleanup()
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:41

---

#### HandleWorldCleanup { #handleworldcleanup }

```cpp
void HandleWorldCleanup(UWorld * World, bool bSessionEnded, bool bCleanupResources)
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:42
