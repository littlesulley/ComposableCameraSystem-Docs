
# Private { #private }

### Classes

| Name | Description |
|------|-------------|
| [`THasBaseStructure`](../templates/THasBaseStructure.md#thasbasestructure) | TBaseStructure covers native engine structs without StaticStruct(); fallback to T::StaticStruct() covers custom C++ POD USTRUCTs. |
| [`THasBaseStructure specialization`](Get______.md#get-8) |  |
| [`THasStaticStruct`](../templates/THasStaticStruct.md#thasstaticstruct) |  |
| [`THasStaticStruct specialization`](StaticStruct______.md#staticstruct) |  |
| [`TNodePinScriptStructResolver`](../templates/TNodePinScriptStructResolver.md#tnodepinscriptstructresolver) |  |
| [`TNodePinScriptStructResolver specialization`](StaticStruct______.md#staticstruct-1) |  |
| [`TParameterStructType`](../templates/TParameterStructType.md#tparameterstructtype) |  |

### Functions

| Return | Name | Description |
|--------|------|-------------|
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`ExpectedPinTypeFor`](#expectedpintypefor) `constexpr` | Compile-time map from a templated value type T to the [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) the data block tracks for that type. Used by `ReadValue<T>` / `WriteValue<T>` to compare against the recorded `FSlotShape::PinType` for a given offset and refuse cross-shape access. The order of `if constexpr` branches matters: `AActor*` matches both AActor and UObject base checks, so the AActor branch must come first to map it to `Actor`, not `Object`. |

---

#### ExpectedPinTypeFor { #expectedpintypefor }

`constexpr`

```cpp
template<typename T> constexpr EComposableCameraPinType ExpectedPinTypeFor()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:42

Compile-time map from a templated value type T to the [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) the data block tracks for that type. Used by `ReadValue<T>` / `WriteValue<T>` to compare against the recorded `FSlotShape::PinType` for a given offset and refuse cross-shape access. The order of `if constexpr` branches matters: `AActor*` matches both AActor and UObject base checks, so the AActor branch must come first to map it to `Actor`, not `Object`.

Unsupported T (e.g., `uint32`, raw `enum class`, user 4 B POD without `TModels_V<CStaticStructProvider>`) `static_assert`s instead of silently degrading to `Float`. The earlier Float-fallback let any 4-byte T pass the downstream `Shape->Size` check against a `Float` slot -`ReadValue<uint32>(FloatOffset)` would silently reinterpret the float bytes as `uint32`, same class of type-pun the slot-shape work was meant to close. Forcing a compile error makes the caller pick a supported T (`int32` for signed 32-bit, `int64` for enums - which is the canonical enum storage width. Etc.).

### Variables

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`always_false_v`](#always_false_v) `constexpr` | Always-false dependent constant. Needed because `static_assert(false, -` in a discarded `if constexpr` branch fires unconditionally on some compilers (DR2518 only mandates per-instantiation evaluation in C++23). The dependent form defers evaluation until the enclosing template is actually instantiated for the unsupported T. |

---

#### always_false_v { #always_false_v }

`constexpr`

```cpp
bool always_false_v = false
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraRuntimeDataBlock.h:23

Always-false dependent constant. Needed because `static_assert(false, -` in a discarded `if constexpr` branch fires unconditionally on some compilers (DR2518 only mandates per-instantiation evaluation in C++23). The dependent form defers evaluation until the enclosing template is actually instantiated for the unsupported T.
