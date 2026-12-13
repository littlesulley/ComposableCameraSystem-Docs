
# FComposableCameraNodePinBinder { #fcomposablecameranodepinbinder }

```cpp
#include <ComposableCameraNodeEvaluator.h>
```

```cpp
struct FComposableCameraNodePinBinder
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:279

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| const [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) * | [`DataBlock`](#datablock)  |  |
| `int32` | [`RuntimeNodeIndex`](#runtimenodeindex-1)  |  |

---

#### DataBlock { #datablock }

```cpp
const FComposableCameraRuntimeDataBlock * DataBlock = nullptr
```

Type: const [`FComposableCameraRuntimeDataBlock`](FComposableCameraRuntimeDataBlock.md#fcomposablecameraruntimedatablock) *

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:281

---

#### RuntimeNodeIndex { #runtimenodeindex-1 }

```cpp
int32 RuntimeNodeIndex = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:282

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
|  | [`FComposableCameraNodePinBinder`](#fcomposablecameranodepinbinder-1) `inline` |  |
| `int32` | [`ResolveValidatedInputOffset`](#resolvevalidatedinputoffset) `const` |  |
| `int32` | [`ResolveValidatedOutputOffset`](#resolvevalidatedoutputoffset) `const` |  |
| `void` | [`BindInput`](#bindinput) `const` `inline` |  |
| `void` | [`BindEnumInput`](#bindenuminput) `const` `inline` |  |
| `void` | [`BindActorInput`](#bindactorinput) `const` `inline` |  |
| `void` | [`BindObjectInput`](#bindobjectinput) `const` `inline` |  |
| `void` | [`BindStructInput`](#bindstructinput) `const` `inline` |  |
| `void` | [`BindDelegateInput`](#binddelegateinput) `const` `inline` |  |
| `void` | [`BindInterpolator`](#bindinterpolator) `const` `inline` |  |
| `void` | [`BindOutput`](#bindoutput) `const` `inline` |  |

---

#### FComposableCameraNodePinBinder { #fcomposablecameranodepinbinder-1 }

`inline`

```cpp
inline FComposableCameraNodePinBinder(const FComposableCameraRuntimeDataBlock * InDataBlock, int32 InRuntimeNodeIndex)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:284

---

#### ResolveValidatedInputOffset { #resolvevalidatedinputoffset }

`const`

```cpp
int32 ResolveValidatedInputOffset(FName PinName, EComposableCameraPinType ExpectedType, int32 ExpectedSize, const UScriptStruct * ExpectedStruct = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:290

---

#### ResolveValidatedOutputOffset { #resolvevalidatedoutputoffset }

`const`

```cpp
int32 ResolveValidatedOutputOffset(FName PinName, EComposableCameraPinType ExpectedType, int32 ExpectedSize, const UScriptStruct * ExpectedStruct = nullptr) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:291

---

#### BindInput { #bindinput }

`const` `inline`

```cpp
template<typename T> inline void BindInput(FName PinName, TComposableCameraNodeInput< T > & OutHandle, const T & FallbackValue) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:294

---

#### BindEnumInput { #bindenuminput }

`const` `inline`

```cpp
template<typename EnumType> inline void BindEnumInput(FName PinName, TComposableCameraNodeEnumInput< EnumType > & OutHandle, EnumType FallbackValue) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:302

---

#### BindActorInput { #bindactorinput }

`const` `inline`

```cpp
template<typename ActorType> inline void BindActorInput(FName PinName, TComposableCameraNodeActorInput< ActorType > & OutHandle, ActorType * FallbackActor) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:309

---

#### BindObjectInput { #bindobjectinput }

`const` `inline`

```cpp
template<typename ObjectType> inline void BindObjectInput(FName PinName, TComposableCameraNodeObjectInput< ObjectType > & OutHandle, ObjectType * FallbackObject) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:316

---

#### BindStructInput { #bindstructinput }

`const` `inline`

```cpp
template<typename StructType> inline void BindStructInput(FName PinName, TComposableCameraNodeStructInput< StructType > & OutHandle, const StructType * FallbackStructPtr) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:323

---

#### BindDelegateInput { #binddelegateinput }

`const` `inline`

```cpp
inline void BindDelegateInput(FName PinName, TComposableCameraNodeDelegateInput & OutHandle, const FScriptDelegate * FallbackDelegatePtr) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:333

---

#### BindInterpolator { #bindinterpolator }

`const` `inline`

```cpp
template<typename ValueType> inline void BindInterpolator(const TCHAR * SubobjectPathPrefix, TComposableCameraNodeInterpolatorInput< ValueType > & OutInterp, const UComposableCameraInterpolatorBase * TemplateAsset) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:340

---

#### BindOutput { #bindoutput }

`const` `inline`

```cpp
template<typename T> inline void BindOutput(FName PinName, TComposableCameraNodeOutput< T > & OutHandle) const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraNodeEvaluator.h:376
