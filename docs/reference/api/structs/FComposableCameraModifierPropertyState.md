# FComposableCameraModifierPropertyState { #fcomposablecameramodifierpropertystate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

One cached in-place Modifier property operation.

Reflection and input-pin discovery happen when this state is built. Per-frame
application then reuses the cached property, field offset, optional pin
declaration, transition progress, and source/target node snapshots.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PropertyName`](#propertyname) | Reflected node property targeted by the binding. |
| `FProperty *` | [`Property`](#property) | Cached reflected property pointer used for value reads and writes. |
| `int32` | [`FieldOffset`](#fieldoffset) | Byte offset used to register and release node override ownership. |
| `bool` | [`bHasInputPin`](#bhasinputpin) | True when the property is backed by a matching top-level input pin. |
| `FComposableCameraNodePinDeclaration` | [`InputPin`](#inputpin) | Matching input-pin declaration for pin-backed properties. |
| `bool` | [`bContinuous`](#bcontinuous) | True when the property type supports continuous interpolation. |
| `bool` | [`bSourceUsesLiveLower`](#bsourceuseslivelower) | True when the transition source should read the current lower pin layer. |
| `bool` | [`bDiscreteTargetApplied`](#bdiscretetargetapplied) | Tracks whether a discrete target value has crossed its switch threshold. |
| `bool` | [`bPendingRemoval`](#bpendingremoval) | True when exit release work still has to restore/unregister the binding. |
| `EComposableCameraModifierPropertyPhase` | [`Phase`](#phase) | Current Entering / Replacing / Active / Exiting lifecycle phase. |
| `float` | [`ElapsedTime`](#elapsedtime) | Seconds accumulated for the active value transition. |
| `TObjectPtr< UComposableCameraCameraNodeBase >` | [`SourceSnapshot`](#sourcesnapshot) | Node snapshot used as the transition source value. |
| `TObjectPtr< UComposableCameraCameraNodeBase >` | [`TargetTemplate`](#targettemplate) | Modifier node template used as the transition target value. |
| `TObjectPtr< UComposableCameraModifierTransitionBase >` | [`Transition`](#transition) | Timing template currently driving this binding. |
| `TObjectPtr< UComposableCameraModifierBase >` | [`DesiredModifier`](#desiredmodifier) | Current winning Modifier wrapper for this property. |
| `TObjectPtr< UComposableCameraNodeModifierDataAsset >` | [`DesiredAsset`](#desiredasset) | Current winning Modifier asset for this property. |

---

#### PropertyName { #propertyname }

```cpp
FName PropertyName
```

---

#### Property { #property }

```cpp
FProperty * Property = nullptr
```

---

#### FieldOffset { #fieldoffset }

```cpp
int32 FieldOffset = INDEX_NONE
```

---

#### bHasInputPin { #bhasinputpin }

```cpp
bool bHasInputPin = false
```

---

#### InputPin { #inputpin }

```cpp
FComposableCameraNodePinDeclaration InputPin
```

---

#### bContinuous { #bcontinuous }

```cpp
bool bContinuous = false
```

---

#### bSourceUsesLiveLower { #bsourceuseslivelower }

```cpp
bool bSourceUsesLiveLower = false
```

---

#### bDiscreteTargetApplied { #bdiscretetargetapplied }

```cpp
bool bDiscreteTargetApplied = false
```

---

#### bPendingRemoval { #bpendingremoval }

```cpp
bool bPendingRemoval = false
```

---

#### Phase { #phase }

```cpp
EComposableCameraModifierPropertyPhase Phase = EComposableCameraModifierPropertyPhase::Entering
```

---

#### ElapsedTime { #elapsedtime }

```cpp
float ElapsedTime = 0.f
```

---

#### SourceSnapshot { #sourcesnapshot }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > SourceSnapshot
```

---

#### TargetTemplate { #targettemplate }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > TargetTemplate
```

---

#### Transition { #transition }

```cpp
TObjectPtr< UComposableCameraModifierTransitionBase > Transition
```

---

#### DesiredModifier { #desiredmodifier }

```cpp
TObjectPtr< UComposableCameraModifierBase > DesiredModifier
```

---

#### DesiredAsset { #desiredasset }

```cpp
TObjectPtr< UComposableCameraNodeModifierDataAsset > DesiredAsset
```
