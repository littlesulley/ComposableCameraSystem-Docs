
# FComposableCameraModifierPropertyState { #fcomposablecameramodifierpropertystate }

```cpp
#include <ComposableCameraModifierRuntimeState.h>
```

```cpp
struct FComposableCameraModifierPropertyState
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:96

One cached property operation. Reflection and pin discovery happen only when this is built.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FName` | [`PropertyName`](#propertyname)  |  |
| `FProperty *` | [`Property`](#property-2)  |  |
| `int32` | [`FieldOffset`](#fieldoffset-1)  |  |
| [`EComposableCameraModifierValueKind`](../enumerations/Enumerations.md#ecomposablecameramodifiervaluekind) | [`ValueKind`](#valuekind)  |  |
| `bool` | [`bHasInputPin`](#bhasinputpin)  |  |
| [`FComposableCameraNodePinDeclaration`](FComposableCameraNodePinDeclaration.md#fcomposablecameranodepindeclaration) | [`InputPin`](#inputpin)  |  |
| `bool` | [`bContinuous`](#bcontinuous)  |  |
| `bool` | [`bSourceUsesLiveLower`](#bsourceuseslivelower)  |  |
| `bool` | [`bDiscreteSourceApplied`](#bdiscretesourceapplied)  |  |
| `bool` | [`bTargetApplied`](#btargetapplied)  |  |
| `bool` | [`bPendingRemoval`](#bpendingremoval)  |  |
| [`EComposableCameraModifierPropertyPhase`](../enumerations/Enumerations.md#ecomposablecameramodifierpropertyphase) | [`Phase`](#phase-2)  |  |
| `float` | [`ElapsedTime`](#elapsedtime-7)  |  |
| [`FComposableCameraModifierPropertyValue`](FComposableCameraModifierPropertyValue.md#fcomposablecameramodifierpropertyvalue) | [`BaselineValue`](#baselinevalue)  | Original un-modified value captured when this property binding was first created. |
| [`FComposableCameraModifierPropertyValue`](FComposableCameraModifierPropertyValue.md#fcomposablecameramodifierpropertyvalue) | [`SourceValue`](#sourcevalue)  | Live value captured on Replace / Exit transition start (invalid when bSourceUsesLiveLower). |
| [`FComposableCameraModifierPropertyValue`](FComposableCameraModifierPropertyValue.md#fcomposablecameramodifierpropertyvalue) | [`CurrentValue`](#currentvalue)  | Latest applied snapshot for native non-UObject Node Evaluators (used by Replace/Exit capture & Debug snapshots). |
| `int32` | [`ModifierDataSlotOffset`](#modifierdataslotoffset)  | Offset inside DataBlock (`ModifierOverrideOffsets`) when targeting a native [FComposableCameraNodeEvaluator](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator). |
| TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) > | [`TargetTemplate`](#targettemplate)  |  |
| TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) > | [`Transition`](#transition-2)  |  |
| TObjectPtr< [`UComposableCameraModifierBase`](../modifiers/UComposableCameraModifierBase.md#ucomposablecameramodifierbase) > | [`DesiredModifier`](#desiredmodifier)  |  |
| TObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) > | [`DesiredAsset`](#desiredasset)  |  |

---

#### PropertyName { #propertyname }

```cpp
FName PropertyName
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:100

---

#### Property { #property-2 }

```cpp
FProperty * Property = nullptr
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:101

---

#### FieldOffset { #fieldoffset-1 }

```cpp
int32 FieldOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:102

---

#### ValueKind { #valuekind }

```cpp
EComposableCameraModifierValueKind ValueKind = EComposableCameraModifierValueKind::PodBytes
```

Type: [`EComposableCameraModifierValueKind`](../enumerations/Enumerations.md#ecomposablecameramodifiervaluekind)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:103

---

#### bHasInputPin { #bhasinputpin }

```cpp
bool bHasInputPin = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:105

---

#### InputPin { #inputpin }

```cpp
FComposableCameraNodePinDeclaration InputPin
```

Type: [`FComposableCameraNodePinDeclaration`](FComposableCameraNodePinDeclaration.md#fcomposablecameranodepindeclaration)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:107

---

#### bContinuous { #bcontinuous }

```cpp
bool bContinuous = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:108

---

#### bSourceUsesLiveLower { #bsourceuseslivelower }

```cpp
bool bSourceUsesLiveLower = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:109

---

#### bDiscreteSourceApplied { #bdiscretesourceapplied }

```cpp
bool bDiscreteSourceApplied = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:110

---

#### bTargetApplied { #btargetapplied }

```cpp
bool bTargetApplied = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:111

---

#### bPendingRemoval { #bpendingremoval }

```cpp
bool bPendingRemoval = false
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:112

---

#### Phase { #phase-2 }

```cpp
EComposableCameraModifierPropertyPhase Phase =
EComposableCameraModifierPropertyPhase::Entering
```

Type: [`EComposableCameraModifierPropertyPhase`](../enumerations/Enumerations.md#ecomposablecameramodifierpropertyphase)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:114

---

#### ElapsedTime { #elapsedtime-7 }

```cpp
float ElapsedTime = 0.f
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:116

---

#### BaselineValue { #baselinevalue }

```cpp
FComposableCameraModifierPropertyValue BaselineValue
```

Type: [`FComposableCameraModifierPropertyValue`](FComposableCameraModifierPropertyValue.md#fcomposablecameramodifierpropertyvalue)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:120

Original un-modified value captured when this property binding was first created.

---

#### SourceValue { #sourcevalue }

```cpp
FComposableCameraModifierPropertyValue SourceValue
```

Type: [`FComposableCameraModifierPropertyValue`](FComposableCameraModifierPropertyValue.md#fcomposablecameramodifierpropertyvalue)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:124

Live value captured on Replace / Exit transition start (invalid when bSourceUsesLiveLower).

---

#### CurrentValue { #currentvalue }

```cpp
FComposableCameraModifierPropertyValue CurrentValue
```

Type: [`FComposableCameraModifierPropertyValue`](FComposableCameraModifierPropertyValue.md#fcomposablecameramodifierpropertyvalue)

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:128

Latest applied snapshot for native non-UObject Node Evaluators (used by Replace/Exit capture & Debug snapshots).

---

#### ModifierDataSlotOffset { #modifierdataslotoffset }

```cpp
int32 ModifierDataSlotOffset = INDEX_NONE
```

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:131

Offset inside DataBlock (`ModifierOverrideOffsets`) when targeting a native [FComposableCameraNodeEvaluator](FComposableCameraNodeEvaluator.md#fcomposablecameranodeevaluator).

---

#### TargetTemplate { #targettemplate }

```cpp
TObjectPtr< UComposableCameraCameraNodeBase > TargetTemplate
```

Type: TObjectPtr< [`UComposableCameraCameraNodeBase`](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:134

---

#### Transition { #transition-2 }

```cpp
TObjectPtr< UComposableCameraModifierTransitionBase > Transition
```

Type: TObjectPtr< [`UComposableCameraModifierTransitionBase`](../transitions/UComposableCameraModifierTransitionBase.md#ucomposablecameramodifiertransitionbase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:137

---

#### DesiredModifier { #desiredmodifier }

```cpp
TObjectPtr< UComposableCameraModifierBase > DesiredModifier
```

Type: TObjectPtr< [`UComposableCameraModifierBase`](../modifiers/UComposableCameraModifierBase.md#ucomposablecameramodifierbase) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:140

---

#### DesiredAsset { #desiredasset }

```cpp
TObjectPtr< UComposableCameraNodeModifierDataAsset > DesiredAsset
```

Type: TObjectPtr< [`UComposableCameraNodeModifierDataAsset`](../data-assets/UComposableCameraNodeModifierDataAsset.md#ucomposablecameranodemodifierdataasset) >

Defined in Source/ComposableCameraSystem/Public/Modifiers/ComposableCameraModifierRuntimeState.h:143
