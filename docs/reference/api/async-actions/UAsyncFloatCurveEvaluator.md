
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

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:34

---

#### OnComplete { #oncomplete }

```cpp
FOnCompleteFloatCurve OnComplete
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:37

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Tick`](#tick) `virtual` `override` |  |
| `TStatId` | [`GetStatId`](#getstatid) `virtual` `const` `override` |  |
| `bool` | [`IsTickable`](#istickable) `virtual` `const` `override` |  |
| `UWorld *` | [`GetTickableGameObjectWorld`](#gettickablegameobjectworld) `virtual` `const` `inline` `override` |  |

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

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:31

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< UCurveFloat >` | [`Curve`](#curve)  |  |
| `TWeakObjectPtr< UWorld >` | [`CachedWorld`](#cachedworld)  |  |
| `bool` | [`bHadWorldContext`](#bhadworldcontext)  |  |
| `float` | [`Duration`](#duration)  |  |
| `float` | [`ElapsedTime`](#elapsedtime)  |  |
| `bool` | [`bShouldTick`](#bshouldtick)  |  |

---

#### Curve { #curve }

```cpp
TObjectPtr< UCurveFloat > Curve { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:41

---

#### CachedWorld { #cachedworld }

```cpp
TWeakObjectPtr< UWorld > CachedWorld
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:43

---

#### bHadWorldContext { #bhadworldcontext }

```cpp
bool bHadWorldContext { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:44

---

#### Duration { #duration }

```cpp
float Duration { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:46

---

#### ElapsedTime { #elapsedtime }

```cpp
float ElapsedTime { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:47

---

#### bShouldTick { #bshouldtick }

```cpp
bool bShouldTick { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:53
