
# TComposableCameraNodeInterpolatorInput { #tcomposablecameranodeinterpolatorinput }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
template<typename ValueType>
struct TComposableCameraNodeInterpolatorInput
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:194

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| [`TCameraInterpolatorState`](TCameraInterpolatorState.md#tcamerainterpolatorstate)< ValueType > | [`State`](#state)  |  |
| [`TComposableCameraNodeInput`](TComposableCameraNodeInput.md#tcomposablecameranodeinput)< float > | [`PrimaryRate`](#primaryrate-1)  |  |
| [`TComposableCameraNodeInput`](TComposableCameraNodeInput.md#tcomposablecameranodeinput)< float > | [`SecondaryParam`](#secondaryparam-1)  |  |
| [`TComposableCameraNodeInput`](TComposableCameraNodeInput.md#tcomposablecameranodeinput)< bool > | [`bUseFixedStep`](#busefixedstep-3)  |  |

---

#### State { #state }

```cpp
TCameraInterpolatorState< ValueType > State
```

Type: [`TCameraInterpolatorState`](TCameraInterpolatorState.md#tcamerainterpolatorstate)< ValueType >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:196

---

#### PrimaryRate { #primaryrate-1 }

```cpp
TComposableCameraNodeInput< float > PrimaryRate
```

Type: [`TComposableCameraNodeInput`](TComposableCameraNodeInput.md#tcomposablecameranodeinput)< float >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:197

---

#### SecondaryParam { #secondaryparam-1 }

```cpp
TComposableCameraNodeInput< float > SecondaryParam
```

Type: [`TComposableCameraNodeInput`](TComposableCameraNodeInput.md#tcomposablecameranodeinput)< float >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:198

---

#### bUseFixedStep { #busefixedstep-3 }

```cpp
TComposableCameraNodeInput< bool > bUseFixedStep
```

Type: [`TComposableCameraNodeInput`](TComposableCameraNodeInput.md#tcomposablecameranodeinput)< bool >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:199

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`RefreshParams`](#refreshparams) `inline` |  |
| `bool` | [`IsActive`](#isactive-3) `const` `inline` |  |
| `void` | [`ResetState`](#resetstate-5) `inline` |  |
| `void` | [`ShiftLastTarget`](#shiftlasttarget-1) `inline` |  |
| `ValueType` | [`Run`](#run-4) `inline` |  |
| `ValueType` | [`DampDelta`](#dampdelta-1) `inline` |  |

---

#### RefreshParams { #refreshparams }

`inline`

```cpp
inline void RefreshParams(const FComposableCameraRuntimeDataBlock * DataBlock)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:201

---

#### IsActive { #isactive-3 }

`const` `inline`

```cpp
inline bool IsActive() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:222

---

#### ResetState { #resetstate-5 }

`inline`

```cpp
inline void ResetState()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:223

---

#### ShiftLastTarget { #shiftlasttarget-1 }

`inline`

```cpp
inline void ShiftLastTarget(const ValueType & Offset)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:224

---

#### Run { #run-4 }

`inline`

```cpp
inline ValueType Run(const FComposableCameraRuntimeDataBlock * DataBlock, const ValueType & Current, const ValueType & Target, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:226

---

#### DampDelta { #dampdelta-1 }

`inline`

```cpp
inline ValueType DampDelta(const FComposableCameraRuntimeDataBlock * DataBlock, const ValueType & RemainingDelta, float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:236
