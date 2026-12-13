
# FComposableCameraEvaluationTreeNode { #fcomposablecameraevaluationtreenode }

```cpp
#include <ComposableCameraEvaluationTree.h>
```

```cpp
struct FComposableCameraEvaluationTreeNode
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:174

A node in the evaluation tree. Can be a leaf (camera), a reference leaf (another context's Director), or an inner (transition) node.

### Friends

| Name | Description |
|------|-------------|
| [`UComposableCameraEvaluationTree`](#ucomposablecameraevaluationtree-2)  |  |

---

#### UComposableCameraEvaluationTree { #ucomposablecameraevaluationtree-2 }

```cpp
friend class UComposableCameraEvaluationTree
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:219

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| TVariant< [`FComposableCameraEvaluationTreeLeafNodeWrapper`](FComposableCameraEvaluationTreeLeafNodeWrapper.md#fcomposablecameraevaluationtreeleafnodewrapper), [`FComposableCameraEvaluationTreeReferenceLeafNodeWrapper`](FComposableCameraEvaluationTreeReferenceLeafNodeWrapper.md#fcomposablecameraevaluationtreereferenceleafnodewrapper), [`FComposableCameraEvaluationTreeInnerNodeWrapper`](FComposableCameraEvaluationTreeInnerNodeWrapper.md#fcomposablecameraevaluationtreeinnernodewrapper) > | [`Wrapper`](#wrapper)  |  |
| [`FGCMutex`](FGCMutex.md#fgcmutex-3) | [`GCReferenceMutex`](#gcreferencemutex-1)  |  |

---

#### Wrapper { #wrapper }

```cpp
TVariant< FComposableCameraEvaluationTreeLeafNodeWrapper, FComposableCameraEvaluationTreeReferenceLeafNodeWrapper, FComposableCameraEvaluationTreeInnerNodeWrapper > Wrapper
```

Type: TVariant< [`FComposableCameraEvaluationTreeLeafNodeWrapper`](FComposableCameraEvaluationTreeLeafNodeWrapper.md#fcomposablecameraevaluationtreeleafnodewrapper), [`FComposableCameraEvaluationTreeReferenceLeafNodeWrapper`](FComposableCameraEvaluationTreeReferenceLeafNodeWrapper.md#fcomposablecameraevaluationtreereferenceleafnodewrapper), [`FComposableCameraEvaluationTreeInnerNodeWrapper`](FComposableCameraEvaluationTreeInnerNodeWrapper.md#fcomposablecameraevaluationtreeinnernodewrapper) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:180

---

#### GCReferenceMutex { #gcreferencemutex-1 }

```cpp
FGCMutex GCReferenceMutex
```

Type: [`FGCMutex`](FGCMutex.md#fgcmutex-3)

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:216

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraPose`](FComposableCameraPose.md#fcomposablecamerapose) | [`Evaluate`](#evaluate-7)  |  |
| `void` | [`EvaluateInto`](#evaluateinto-4)  |  |
| `bool` | [`IsLeaf`](#isleaf) `const` | Returns true if this is a leaf node (wraps a camera). |
| `bool` | [`IsReferenceLeaf`](#isreferenceleaf) `const` | Returns true if this is a reference leaf node (wraps another context's Director). |
| `bool` | [`IsInner`](#isinner) `const` | Returns true if this is an inner node (wraps a transition). |
| [`FComposableCameraEvaluationTreeLeafNodeWrapper`](FComposableCameraEvaluationTreeLeafNodeWrapper.md#fcomposablecameraevaluationtreeleafnodewrapper) & | [`AsLeaf`](#asleaf)  | Access the leaf wrapper. Only valid when [IsLeaf()](#isleaf) is true. |
| const [`FComposableCameraEvaluationTreeLeafNodeWrapper`](FComposableCameraEvaluationTreeLeafNodeWrapper.md#fcomposablecameraevaluationtreeleafnodewrapper) & | [`AsLeaf`](#asleaf-1) `const` |  |
| [`FComposableCameraEvaluationTreeReferenceLeafNodeWrapper`](FComposableCameraEvaluationTreeReferenceLeafNodeWrapper.md#fcomposablecameraevaluationtreereferenceleafnodewrapper) & | [`AsReferenceLeaf`](#asreferenceleaf)  | Access the reference leaf wrapper. Only valid when [IsReferenceLeaf()](#isreferenceleaf) is true. |
| const [`FComposableCameraEvaluationTreeReferenceLeafNodeWrapper`](FComposableCameraEvaluationTreeReferenceLeafNodeWrapper.md#fcomposablecameraevaluationtreereferenceleafnodewrapper) & | [`AsReferenceLeaf`](#asreferenceleaf-1) `const` |  |
| [`FComposableCameraEvaluationTreeInnerNodeWrapper`](FComposableCameraEvaluationTreeInnerNodeWrapper.md#fcomposablecameraevaluationtreeinnernodewrapper) & | [`AsInner`](#asinner)  | Access the inner wrapper. Only valid when [IsInner()](#isinner) is true. |
| const [`FComposableCameraEvaluationTreeInnerNodeWrapper`](FComposableCameraEvaluationTreeInnerNodeWrapper.md#fcomposablecameraevaluationtreeinnernodewrapper) & | [`AsInner`](#asinner-1) `const` |  |

---

#### Evaluate { #evaluate-7 }

```cpp
FComposableCameraPose Evaluate(float DeltaTime)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:183

---

#### EvaluateInto { #evaluateinto-4 }

```cpp
void EvaluateInto(float DeltaTime, FComposableCameraPose & OutPose)
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:184

---

#### IsLeaf { #isleaf }

`const`

```cpp
bool IsLeaf() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:187

Returns true if this is a leaf node (wraps a camera).

---

#### IsReferenceLeaf { #isreferenceleaf }

`const`

```cpp
bool IsReferenceLeaf() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:190

Returns true if this is a reference leaf node (wraps another context's Director).

---

#### IsInner { #isinner }

`const`

```cpp
bool IsInner() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:193

Returns true if this is an inner node (wraps a transition).

---

#### AsLeaf { #asleaf }

```cpp
FComposableCameraEvaluationTreeLeafNodeWrapper & AsLeaf()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:196

Access the leaf wrapper. Only valid when [IsLeaf()](#isleaf) is true.

---

#### AsLeaf { #asleaf-1 }

`const`

```cpp
const FComposableCameraEvaluationTreeLeafNodeWrapper & AsLeaf() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:197

---

#### AsReferenceLeaf { #asreferenceleaf }

```cpp
FComposableCameraEvaluationTreeReferenceLeafNodeWrapper & AsReferenceLeaf()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:200

Access the reference leaf wrapper. Only valid when [IsReferenceLeaf()](#isreferenceleaf) is true.

---

#### AsReferenceLeaf { #asreferenceleaf-1 }

`const`

```cpp
const FComposableCameraEvaluationTreeReferenceLeafNodeWrapper & AsReferenceLeaf() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:201

---

#### AsInner { #asinner }

```cpp
FComposableCameraEvaluationTreeInnerNodeWrapper & AsInner()
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:204

Access the inner wrapper. Only valid when [IsInner()](#isinner) is true.

---

#### AsInner { #asinner-1 }

`const`

```cpp
const FComposableCameraEvaluationTreeInnerNodeWrapper & AsInner() const
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:205

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `uint64` | [`LastPrunedOperation`](#lastprunedoperation)  | Per-operation DAG cleanup cache. Weak even for self-results: never owns a tree path. |
| TWeakPtr< [`FComposableCameraEvaluationTreeNode`](#fcomposablecameraevaluationtreenode) > | [`PrunedReplacement`](#prunedreplacement)  |  |

---

#### LastPrunedOperation { #lastprunedoperation }

```cpp
uint64 LastPrunedOperation { 0 }
```

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:222

Per-operation DAG cleanup cache. Weak even for self-results: never owns a tree path.

---

#### PrunedReplacement { #prunedreplacement }

```cpp
TWeakPtr< FComposableCameraEvaluationTreeNode > PrunedReplacement
```

Type: TWeakPtr< [`FComposableCameraEvaluationTreeNode`](#fcomposablecameraevaluationtreenode) >

Defined in Source/ComposableCameraSystem/Public/Core/ComposableCameraEvaluationTree.h:223
