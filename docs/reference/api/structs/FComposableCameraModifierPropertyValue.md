
# FComposableCameraModifierPropertyValue { #fcomposablecameramodifierpropertyvalue }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
struct FComposableCameraModifierPropertyValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:57

Compact per-property snapshot replacing whole-node DuplicateObject clones.

Continuous and POD values (up to FTransform 96B) live inline in PodBytes with zero heap and zero UObject allocations; UObject, non-POD USTRUCT, and generic properties (containers, FString, FText, interfaces, soft refs via a transient Shell UObject) use reflected ObjectValue / StructValue fields so GC and FBlueprintCompileReinstancer track and destroy them safely.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< uint8, TInlineAllocator< 96 > >` | [`PodBytes`](#podbytes)  |  |
| `FInstancedStruct` | [`StructValue`](#structvalue)  |  |
| `TObjectPtr< UObject >` | [`ObjectValue`](#objectvalue)  |  |
| `bool` | [`bValid`](#bvalid)  |  |

---

#### PodBytes { #podbytes }

```cpp
TArray< uint8, TInlineAllocator< 96 > > PodBytes
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:61

---

#### StructValue { #structvalue }

```cpp
FInstancedStruct StructValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:64

---

#### ObjectValue { #objectvalue }

```cpp
TObjectPtr< UObject > ObjectValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:67

---

#### bValid { #bvalid }

```cpp
bool bValid = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:69

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset-3) `inline` |  |

---

#### Reset { #reset-3 }

`inline`

```cpp
inline void Reset()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:71
