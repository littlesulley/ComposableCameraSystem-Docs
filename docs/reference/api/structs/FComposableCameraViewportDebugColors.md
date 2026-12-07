
# FComposableCameraViewportDebugColors { #fcomposablecameraviewportdebugcolors }

```cpp
#include <ComposableCameraViewportDebug.h>
```

```cpp
struct FComposableCameraViewportDebugColors
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:16

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `FLinearColor` | [`ToLinearColor`](#tolinearcolor) `static` `inline` |  |
| `FColor` | [`SourcePose`](#sourcepose) `static` `inline` |  |
| `FColor` | [`TargetPose`](#targetpose) `static` `inline` |  |
| `FColor` | [`TransitionLinear`](#transitionlinear) `static` `inline` |  |
| `FColor` | [`TransitionSmooth`](#transitionsmooth) `static` `inline` |  |
| `FColor` | [`TransitionEase`](#transitionease) `static` `inline` |  |
| `FColor` | [`TransitionCubic`](#transitioncubic) `static` `inline` |  |
| `FColor` | [`TransitionInertialized`](#transitioninertialized) `static` `inline` |  |
| `FColor` | [`TransitionCylindrical`](#transitioncylindrical) `static` `inline` |  |
| `FColor` | [`TransitionSpline`](#transitionspline) `static` `inline` |  |
| `FColor` | [`TransitionPathGuided`](#transitionpathguided) `static` `inline` |  |
| `FColor` | [`TransitionDynamicDeocclusion`](#transitiondynamicdeocclusion) `static` `inline` |  |
| `FColor` | [`TransitionCompositionPreserving`](#transitioncompositionpreserving) `static` `inline` |  |
| `FColor` | [`PivotOffset`](#pivotoffset-2) `static` `inline` |  |
| `FColor` | [`LockOnAimPoint`](#lockonaimpoint) `static` `inline` |  |
| `FColor` | [`PivotDamping`](#pivotdamping) `static` `inline` |  |
| `FColor` | [`LookAt`](#lookat) `static` `inline` |  |
| `FColor` | [`CollisionPushClear`](#collisionpushclear) `static` `inline` |  |
| `FColor` | [`CollisionPushBlocked`](#collisionpushblocked) `static` `inline` |  |
| `FColor` | [`CollisionPushHit`](#collisionpushhit) `static` `inline` |  |
| `FColor` | [`CollisionPushSelf`](#collisionpushself) `static` `inline` |  |
| `FColor` | [`OcclusionFadeSweep`](#occlusionfadesweep) `static` `inline` |  |
| `FColor` | [`OcclusionFadeProximity`](#occlusionfadeproximity) `static` `inline` |  |
| `FColor` | [`VolumeConstraintClear`](#volumeconstraintclear) `static` `inline` |  |
| `FColor` | [`VolumeConstraintClamping`](#volumeconstraintclamping) `static` `inline` |  |
| `FColor` | [`FocusPull`](#focuspull) `static` `inline` |  |
| `FColor` | [`HitchcockZoom`](#hitchcockzoom) `static` `inline` |  |
| `FColor` | [`SplineNode`](#splinenode) `static` `inline` |  |
| `FColor` | [`SpiralNode`](#spiralnode) `static` `inline` |  |
| `FColor` | [`SpiralPivot`](#spiralpivot) `static` `inline` |  |
| `FColor` | [`ReceivePivotActor`](#receivepivotactor) `static` `inline` |  |
| `FColor` | [`RelativeFixedPose`](#relativefixedpose) `static` `inline` |  |
| `FColor` | [`ScreenSpacePivot`](#screenspacepivot) `static` `inline` |  |
| `FColor` | [`ScreenSpaceConstraints`](#screenspaceconstraints) `static` `inline` |  |
| `FColor` | [`PivotLookAhead`](#pivotlookahead) `static` `inline` |  |
| `FColor` | [`CompositionFramingPlacement`](#compositionframingplacement) `static` `inline` |  |
| `FColor` | [`CompositionFramingAim`](#compositionframingaim) `static` `inline` |  |
| `FColor` | [`CompositionFramingTarget`](#compositionframingtarget) `static` `inline` |  |

---

#### ToLinearColor { #tolinearcolor }

`static` `inline`

```cpp
static inline FLinearColor ToLinearColor(const FColor & Color)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:18

---

#### SourcePose { #sourcepose }

`static` `inline`

```cpp
static inline FColor SourcePose()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:27

---

#### TargetPose { #targetpose }

`static` `inline`

```cpp
static inline FColor TargetPose()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:28

---

#### TransitionLinear { #transitionlinear }

`static` `inline`

```cpp
static inline FColor TransitionLinear()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:30

---

#### TransitionSmooth { #transitionsmooth }

`static` `inline`

```cpp
static inline FColor TransitionSmooth()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:31

---

#### TransitionEase { #transitionease }

`static` `inline`

```cpp
static inline FColor TransitionEase()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:32

---

#### TransitionCubic { #transitioncubic }

`static` `inline`

```cpp
static inline FColor TransitionCubic()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:33

---

#### TransitionInertialized { #transitioninertialized }

`static` `inline`

```cpp
static inline FColor TransitionInertialized()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:34

---

#### TransitionCylindrical { #transitioncylindrical }

`static` `inline`

```cpp
static inline FColor TransitionCylindrical()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:35

---

#### TransitionSpline { #transitionspline }

`static` `inline`

```cpp
static inline FColor TransitionSpline()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:36

---

#### TransitionPathGuided { #transitionpathguided }

`static` `inline`

```cpp
static inline FColor TransitionPathGuided()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:37

---

#### TransitionDynamicDeocclusion { #transitiondynamicdeocclusion }

`static` `inline`

```cpp
static inline FColor TransitionDynamicDeocclusion()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:38

---

#### TransitionCompositionPreserving { #transitioncompositionpreserving }

`static` `inline`

```cpp
static inline FColor TransitionCompositionPreserving()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:39

---

#### PivotOffset { #pivotoffset-2 }

`static` `inline`

```cpp
static inline FColor PivotOffset()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:41

---

#### LockOnAimPoint { #lockonaimpoint }

`static` `inline`

```cpp
static inline FColor LockOnAimPoint()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:42

---

#### PivotDamping { #pivotdamping }

`static` `inline`

```cpp
static inline FColor PivotDamping()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:43

---

#### LookAt { #lookat }

`static` `inline`

```cpp
static inline FColor LookAt()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:44

---

#### CollisionPushClear { #collisionpushclear }

`static` `inline`

```cpp
static inline FColor CollisionPushClear()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:45

---

#### CollisionPushBlocked { #collisionpushblocked }

`static` `inline`

```cpp
static inline FColor CollisionPushBlocked()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:46

---

#### CollisionPushHit { #collisionpushhit }

`static` `inline`

```cpp
static inline FColor CollisionPushHit()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:47

---

#### CollisionPushSelf { #collisionpushself }

`static` `inline`

```cpp
static inline FColor CollisionPushSelf()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:48

---

#### OcclusionFadeSweep { #occlusionfadesweep }

`static` `inline`

```cpp
static inline FColor OcclusionFadeSweep()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:49

---

#### OcclusionFadeProximity { #occlusionfadeproximity }

`static` `inline`

```cpp
static inline FColor OcclusionFadeProximity()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:50

---

#### VolumeConstraintClear { #volumeconstraintclear }

`static` `inline`

```cpp
static inline FColor VolumeConstraintClear()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:51

---

#### VolumeConstraintClamping { #volumeconstraintclamping }

`static` `inline`

```cpp
static inline FColor VolumeConstraintClamping()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:52

---

#### FocusPull { #focuspull }

`static` `inline`

```cpp
static inline FColor FocusPull()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:53

---

#### HitchcockZoom { #hitchcockzoom }

`static` `inline`

```cpp
static inline FColor HitchcockZoom()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:54

---

#### SplineNode { #splinenode }

`static` `inline`

```cpp
static inline FColor SplineNode()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:55

---

#### SpiralNode { #spiralnode }

`static` `inline`

```cpp
static inline FColor SpiralNode()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:56

---

#### SpiralPivot { #spiralpivot }

`static` `inline`

```cpp
static inline FColor SpiralPivot()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:57

---

#### ReceivePivotActor { #receivepivotactor }

`static` `inline`

```cpp
static inline FColor ReceivePivotActor()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:58

---

#### RelativeFixedPose { #relativefixedpose }

`static` `inline`

```cpp
static inline FColor RelativeFixedPose()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:59

---

#### ScreenSpacePivot { #screenspacepivot }

`static` `inline`

```cpp
static inline FColor ScreenSpacePivot()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:60

---

#### ScreenSpaceConstraints { #screenspaceconstraints }

`static` `inline`

```cpp
static inline FColor ScreenSpaceConstraints()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:61

---

#### PivotLookAhead { #pivotlookahead }

`static` `inline`

```cpp
static inline FColor PivotLookAhead()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:62

---

#### CompositionFramingPlacement { #compositionframingplacement }

`static` `inline`

```cpp
static inline FColor CompositionFramingPlacement()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:63

---

#### CompositionFramingAim { #compositionframingaim }

`static` `inline`

```cpp
static inline FColor CompositionFramingAim()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:64

---

#### CompositionFramingTarget { #compositionframingtarget }

`static` `inline`

```cpp
static inline FColor CompositionFramingTarget()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraViewportDebug.h:65
