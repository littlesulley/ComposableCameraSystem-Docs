
# ComposableCameraDebug { #composablecameradebug }

Debug formatters used by the ShowDebug HUD (runtime) and the editor debug overlay (WITH_EDITOR). Two faces per formatter:

AppendX(Builder, ...) . Writes into a caller-provided FStringBuilderBase. Zero-alloc as long as the builder's inline buffer is big enough (TStringBuilder<256> comfortably fits any single pin value). Use this on any hot path that produces one text line per tick.

FormatX(...) . Returns a freshly-allocated FString. Thin wrapper around AppendX. Kept for cold call sites (property customizations, tests, showdebug sub-headers). Do NOT introduce new hot-path uses.

### Functions

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`AppendFloat`](#appendfloat) `inline` | Append a float to the builder with 2-decimal precision. |
| `void` | [`AppendVector`](#appendvector) `inline` | Append an FVector in `(X, Y, Z)` form, 1-decimal precision. |
| `void` | [`AppendRotator`](#appendrotator) `inline` | Append an FRotator in `(P=..., Y=..., R=...)` form, 1-decimal precision. |
| `void` | [`AppendTransform`](#appendtransform) `inline` | Append an FTransform with Loc/Rot/Scale components. |
| `void` | [`AppendTypedValue`](#appendtypedvalue) `inline` | Read a typed value at a byte offset from the data block and append as text. EnumType is consulted only when PinType == Enum; when supplied, the int64 slot is rendered as the authored entry name. When omitted for an Enum slot, the raw int64 is printed so debug output never silently lies about the slot. |
| `void` | [`AppendOutputPinValue`](#appendoutputpinvalue) `inline` | Read a typed output pin value from the data block and append as text. |
| `bool` | [`TryAppendInputPinValue`](#tryappendinputpinvalue) `inline` | Try to format a wired, exposed-parameter, or authored-override input pin value from DataBlock. Returns true and sets OutSourceTag ("wire" / "param" / "override") when resolved from DataBlock; returns false for plain C++ default inputs so callers can skip cluttering debug output. |
| `bool` | [`TryAppendNodePoseDelta`](#tryappendnodeposedelta) `inline` | Append compact non-zero pose delta contributed by a single node tick; returns true if any component changed. |
| `void` | [`AppendIndent`](#appendindent) `inline` | Append `N` spaces to the builder. |
| `void` | [`AppendTreeNodeLine`](#appendtreenodeline) `inline` | Append one tree-node snapshot as a single text line (no trailing newline). `BaseIndentCols` is the number of spaces prefixed before the per-depth indent (2 spaces per Depth level). Used by both `showdebug camera` and any future dump command that emits the tree as text. |
| `FString` | [`FormatTypedValue`](#formattypedvalue) `inline` |  |
| `FString` | [`FormatOutputPinValue`](#formatoutputpinvalue) `inline` |  |

---

#### AppendFloat { #appendfloat }

`inline`

```cpp
inline void AppendFloat(FStringBuilderBase & Builder, double Value)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:30

Append a float to the builder with 2-decimal precision.

---

#### AppendVector { #appendvector }

`inline`

```cpp
inline void AppendVector(FStringBuilderBase & Builder, const FVector & V)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:36

Append an FVector in `(X, Y, Z)` form, 1-decimal precision.

---

#### AppendRotator { #appendrotator }

`inline`

```cpp
inline void AppendRotator(FStringBuilderBase & Builder, const FRotator & R)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:42

Append an FRotator in `(P=..., Y=..., R=...)` form, 1-decimal precision.

---

#### AppendTransform { #appendtransform }

`inline`

```cpp
inline void AppendTransform(FStringBuilderBase & Builder, const FTransform & T)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:48

Append an FTransform with Loc/Rot/Scale components.

---

#### AppendTypedValue { #appendtypedvalue }

`inline`

```cpp
inline void AppendTypedValue(FStringBuilderBase & Builder, const FComposableCameraRuntimeDataBlock & DataBlock, int32 Offset, EComposableCameraPinType PinType, const UEnum * EnumType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:62

Read a typed value at a byte offset from the data block and append as text. EnumType is consulted only when PinType == Enum; when supplied, the int64 slot is rendered as the authored entry name. When omitted for an Enum slot, the raw int64 is printed so debug output never silently lies about the slot.

---

#### AppendOutputPinValue { #appendoutputpinvalue }

`inline`

```cpp
inline void AppendOutputPinValue(FStringBuilderBase & Builder, const FComposableCameraRuntimeDataBlock & DataBlock, int32 NodeIndex, FName PinName, EComposableCameraPinType PinType, const UEnum * EnumType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:166

Read a typed output pin value from the data block and append as text.

---

#### TryAppendInputPinValue { #tryappendinputpinvalue }

`inline`

```cpp
inline bool TryAppendInputPinValue(FStringBuilderBase & Builder, const FComposableCameraRuntimeDataBlock & DataBlock, int32 NodeIndex, FName PinName, EComposableCameraPinType PinType, const UEnum * EnumType, const TCHAR *& OutSourceTag)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:187

Try to format a wired, exposed-parameter, or authored-override input pin value from DataBlock. Returns true and sets OutSourceTag ("wire" / "param" / "override") when resolved from DataBlock; returns false for plain C++ default inputs so callers can skip cluttering debug output.

---

#### TryAppendNodePoseDelta { #tryappendnodeposedelta }

`inline`

```cpp
inline bool TryAppendNodePoseDelta(FStringBuilderBase & Builder, const FComposableCameraPose & Before, const FComposableCameraPose & After)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:220

Append compact non-zero pose delta contributed by a single node tick; returns true if any component changed.

---

#### AppendIndent { #appendindent }

`inline`

```cpp
inline void AppendIndent(FStringBuilderBase & Builder, int32 N)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:257

Append `N` spaces to the builder.

---

#### AppendTreeNodeLine { #appendtreenodeline }

`inline`

```cpp
inline void AppendTreeNodeLine(FStringBuilderBase & Builder, const FComposableCameraTreeNodeSnapshot & Node, int32 BaseIndentCols)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:269

Append one tree-node snapshot as a single text line (no trailing newline). `BaseIndentCols` is the number of spaces prefixed before the per-depth indent (2 spaces per Depth level). Used by both `showdebug camera` and any future dump command that emits the tree as text.

---

#### FormatTypedValue { #formattypedvalue }

`inline`

```cpp
inline FString FormatTypedValue(const FComposableCameraRuntimeDataBlock & DataBlock, int32 Offset, EComposableCameraPinType PinType, const UEnum * EnumType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:319

---

#### FormatOutputPinValue { #formatoutputpinvalue }

`inline`

```cpp
inline FString FormatOutputPinValue(const FComposableCameraRuntimeDataBlock & DataBlock, int32 NodeIndex, FName PinName, EComposableCameraPinType PinType, const UEnum * EnumType = nullptr)
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraDebugFormatUtils.h:330
