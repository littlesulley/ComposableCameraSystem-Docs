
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

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:33

---

#### OnComplete { #oncomplete }

```cpp
FOnCompleteFloatCurve OnComplete
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:36

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Tick`](#tick) `virtual` `override` |  |
| `TStatId` | [`GetStatId`](#getstatid) `virtual` `const` `override` |  |
| `bool` | [`IsTickable`](#istickable) `virtual` `const` `override` |  |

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

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:30

### Protected Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TObjectPtr< UCurveFloat >` | [`Curve`](#curve)  |  |
| `float` | [`Duration`](#duration)  |  |
| `float` | [`ElapsedTime`](#elapsedtime)  |  |
| `bool` | [`bShouldTick`](#bshouldtick)  |  |

---

#### Curve { #curve }

```cpp
TObjectPtr< UCurveFloat > Curve { nullptr }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:40

---

#### Duration { #duration }

```cpp
float Duration { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:42

---

#### ElapsedTime { #elapsedtime }

```cpp
float ElapsedTime { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:43

---

#### bShouldTick { #bshouldtick }

```cpp
bool bShouldTick { false }
```

Defined in Source/ComposableCameraSystem/Public/AsyncActions/AsyncFloatCurveEvaluator.h:49
