
# FComposableCameraInstanceField { #fcomposablecamerainstancefield }

```cpp
#include <ComposableCameraInstanceData.h>
```

```cpp
struct FComposableCameraInstanceField
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:23

Compiled against an evaluation copy. Never retain across a layout/array change.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`Path`](#path)  |  |
| `FProperty *` | [`Property`](#property)  |  |
| `void *` | [`Value`](#value-3)  |  |
| [`EComposableCameraInstanceFieldType`](../enumerations/Enumerations.md#ecomposablecamerainstancefieldtype) | [`Type`](#type-1)  |  |
| `bool` | [`bRequiredActor`](#brequiredactor)  |  |

---

#### Path { #path }

```cpp
FName Path
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:25

---

#### Property { #property }

```cpp
FProperty * Property = nullptr
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:26

---

#### Value { #value-3 }

```cpp
void * Value = nullptr
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:27

---

#### Type { #type-1 }

```cpp
EComposableCameraInstanceFieldType Type = EComposableCameraInstanceFieldType::Number
```

Type: [`EComposableCameraInstanceFieldType`](../enumerations/Enumerations.md#ecomposablecamerainstancefieldtype)

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:28

---

#### bRequiredActor { #brequiredactor }

```cpp
bool bRequiredActor = false
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:29

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `double` | [`ReadNumber`](#readnumber) `const` |  |
| `void` | [`WriteNumber`](#writenumber) `const` |  |
| `void` | [`WriteObject`](#writeobject) `const` |  |

---

#### ReadNumber { #readnumber }

`const`

```cpp
double ReadNumber() const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:30

---

#### WriteNumber { #writenumber }

`const`

```cpp
void WriteNumber(double Number) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:31

---

#### WriteObject { #writeobject }

`const`

```cpp
void WriteObject(UObject * Object) const
```

Defined in Source/ComposableCameraSystem/Public/MovieScene/ComposableCameraInstanceData.h:32
