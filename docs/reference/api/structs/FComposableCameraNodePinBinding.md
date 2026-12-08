
# FComposableCameraNodePinBinding { #fcomposablecameranodepinbinding }

```cpp
#include <ComposableCameraCameraNodeBase.h>
```

```cpp
struct FComposableCameraNodePinBinding
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:32

Cached description of a single pin ->UPROPERTY binding on a camera node class.

Produced per concrete class layout by [UComposableCameraCameraNodeBase::GetOrBuildPinBindings()](../uobjects-other/UComposableCameraCameraNodeBase.md#getorbuildpinbindings) and reused by every instance of that class to resolve declared input pins without per-frame reflection. Bindings are indexed by raw byte offset into the node UObject, with backing FProperty metadata for object, enum and struct validation.

Only top-level pins matched to a top-level UPROPERTY on the node are recorded here. Subobject property pins (compound "Subobject.Field" names) are still handled by ApplySubobjectPinValues and are NOT included.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PinName`](#pinname-4)  | Pin name as declared in GetPinDeclarations and matched against a UPROPERTY FName. |
| [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype) | [`PinType`](#pintype-1)  | Pin type for typed dispatch at resolve time. |
| `UScriptStruct *` | [`StructType`](#structtype-1)  | For PinType == Struct: the specific USTRUCT type. Ignored otherwise. |
| `const FProperty *` | [`BackingProperty`](#backingproperty)  | Backing FProperty captured when the binding table is built. Enum dispatch uses it to narrow-cast canonical int64 values; object and struct dispatch use it for reflected type validation. |
| `int32` | [`FieldOffset`](#fieldoffset)  | Byte offset of the backing UPROPERTY into the node UObject (via FProperty::GetOffset_ForInternal). |

---

#### PinName { #pinname-4 }

```cpp
FName PinName
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:35

Pin name as declared in GetPinDeclarations and matched against a UPROPERTY FName.

---

#### PinType { #pintype-1 }

```cpp
EComposableCameraPinType PinType = EComposableCameraPinType::Float
```

Type: [`EComposableCameraPinType`](../enumerations/Enumerations.md#ecomposablecamerapintype)

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:38

Pin type for typed dispatch at resolve time.

---

#### StructType { #structtype-1 }

```cpp
UScriptStruct * StructType = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:41

For PinType == Struct: the specific USTRUCT type. Ignored otherwise.

---

#### BackingProperty { #backingproperty }

```cpp
const FProperty * BackingProperty = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:46

Backing FProperty captured when the binding table is built. Enum dispatch uses it to narrow-cast canonical int64 values; object and struct dispatch use it for reflected type validation.

---

#### FieldOffset { #fieldoffset }

```cpp
int32 FieldOffset = 0
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:49

Byte offset of the backing UPROPERTY into the node UObject (via FProperty::GetOffset_ForInternal).
