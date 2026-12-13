
# FComposableCameraModifierPropertyDebugSnapshot { #fcomposablecameramodifierpropertydebugsnapshot }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
struct FComposableCameraModifierPropertyDebugSnapshot
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:81

Owned, display-ready values. Built only when the runtime debug panel is visible.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FString` | [`NodeClassPath`](#nodeclasspath)  |  |
| `FString` | [`NodeClassName`](#nodeclassname)  |  |
| `FString` | [`PropertyName`](#propertyname-2)  |  |
| `FString` | [`OwnerName`](#ownername)  |  |
| `FString` | [`CurrentValue`](#currentvalue-1)  |  |
| `FString` | [`TargetValue`](#targetvalue)  |  |
| [`EComposableCameraModifierPropertyPhase`](../enumerations/Enumerations.md#ecomposablecameramodifierpropertyphase) | [`Phase`](#phase-3)  |  |
| `float` | [`Progress`](#progress)  |  |

---

#### NodeClassPath { #nodeclasspath }

```cpp
FString NodeClassPath
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:83

---

#### NodeClassName { #nodeclassname }

```cpp
FString NodeClassName
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:84

---

#### PropertyName { #propertyname-2 }

```cpp
FString PropertyName
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:85

---

#### OwnerName { #ownername }

```cpp
FString OwnerName
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:86

---

#### CurrentValue { #currentvalue-1 }

```cpp
FString CurrentValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:87

---

#### TargetValue { #targetvalue }

```cpp
FString TargetValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:88

---

#### Phase { #phase-3 }

```cpp
EComposableCameraModifierPropertyPhase Phase =
EComposableCameraModifierPropertyPhase::Active
```

Type: [`EComposableCameraModifierPropertyPhase`](../enumerations/Enumerations.md#ecomposablecameramodifierpropertyphase)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:89

---

#### Progress { #progress }

```cpp
float Progress = 1.f
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:91
