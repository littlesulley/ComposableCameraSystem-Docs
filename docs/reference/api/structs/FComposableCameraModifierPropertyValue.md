
# FComposableCameraModifierPropertyValue { #fcomposablecameramodifierpropertyvalue }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
struct FComposableCameraModifierPropertyValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:55

Compact per-property snapshot replacing whole-node DuplicateObject clones.

Continuous and POD values (up to FTransform 96B) live inline in PodBytes with zero heap and zero UObject allocations; UObject and non-POD USTRUCT values use reflected ObjectValue / StructValue fields so GC tracks them automatically.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TArray< uint8, TInlineAllocator< 96 > >` | [`PodBytes`](#podbytes)  |  |
| `FInstancedStruct` | [`StructValue`](#structvalue)  |  |
| `TObjectPtr< UObject >` | [`ObjectValue`](#objectvalue)  |  |
| `TSharedPtr< void >` | [`DynamicPropertyStorage`](#dynamicpropertystorage)  | Fallback for rare non-POD non-struct properties (e.g. FString / FText / TSoftObjectPtr). |
| `bool` | [`bValid`](#bvalid)  |  |

---

#### PodBytes { #podbytes }

```cpp
TArray< uint8, TInlineAllocator< 96 > > PodBytes
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:59

---

#### StructValue { #structvalue }

```cpp
FInstancedStruct StructValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:62

---

#### ObjectValue { #objectvalue }

```cpp
TObjectPtr< UObject > ObjectValue
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:65

---

#### DynamicPropertyStorage { #dynamicpropertystorage }

```cpp
TSharedPtr< void > DynamicPropertyStorage
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:68

Fallback for rare non-POD non-struct properties (e.g. FString / FText / TSoftObjectPtr).

---

#### bValid { #bvalid }

```cpp
bool bValid = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:70

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Reset`](#reset-2) `inline` |  |

---

#### Reset { #reset-2 }

`inline`

```cpp
inline void Reset()
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:72
