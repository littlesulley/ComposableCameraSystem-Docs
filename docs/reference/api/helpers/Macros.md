

# Macros

---

### UE_COMPOSABLE_CAMERA_TRACE { #ue_composable_camera_trace }

```cpp
#define UE_COMPOSABLE_CAMERA_TRACE 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTrace.h:12

---

### COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_NODE_EVALUATOR { #composablecamerasystem_declare_camera_node_evaluator }

```cpp
#define COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_NODE_EVALUATOR() virtual bool HasNativeNodeEvaluator() const override; \
virtual FComposableCameraNodeEvaluatorSizeInfo GetNodeEvaluatorSizeInfo() const override; \
virtual FComposableCameraNodeEvaluator* BuildNodeEvaluator(FComposableCameraNodeEvaluatorBuilder& Builder) const override;
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:1305

Place inside a native [UComposableCameraCameraNodeBase](../uobjects-other/UComposableCameraCameraNodeBase.md#ucomposablecameracameranodebase) / [UComposableCameraComputeNodeBase](../uobjects-other/UComposableCameraComputeNodeBase.md#ucomposablecameracomputenodebase) subclass declaration (public section) and pair with COMPOSABLECAMERASYSTEM_DEFINE_CAMERA_NODE_EVALUATOR in its .cpp file so the concrete F*NodeEvaluator class can remain private to the translation unit.

---

### COMPOSABLECAMERASYSTEM_DEFINE_CAMERA_NODE_EVALUATOR { #composablecamerasystem_define_camera_node_evaluator }

```cpp
#define COMPOSABLECAMERASYSTEM_DEFINE_CAMERA_NODE_EVALUATOR(NodeClass, EvaluatorClass) bool NodeClass::HasNativeNodeEvaluator() const \
{ \
    return !UsesBlueprintNodeEvaluator() && GetClass() == NodeClass::StaticClass(); \
} \
FComposableCameraNodeEvaluatorSizeInfo NodeClass::GetNodeEvaluatorSizeInfo() const \
{ \
    return (UsesBlueprintNodeEvaluator() || GetClass() != NodeClass::StaticClass()) \
        ? Super::GetNodeEvaluatorSizeInfo() \
        : FComposableCameraNodeEvaluatorSizeInfo::For<EvaluatorClass>(); \
} \
FComposableCameraNodeEvaluator* NodeClass::BuildNodeEvaluator(FComposableCameraNodeEvaluatorBuilder& Builder) const \
{ \
    return (UsesBlueprintNodeEvaluator() || GetClass() != NodeClass::StaticClass()) \
        ? Super::BuildNodeEvaluator(Builder) \
        : Builder.Build<EvaluatorClass>(this); \
}
```

Defined in Source/ComposableCameraSystem/Public/Nodes/ComposableCameraCameraNodeBase.h:1310

---

### COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR { #composablecamerasystem_declare_camera_interpolator }

```cpp
#define COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR() public: \
    virtual TUniquePtr<TCameraInterpolator<TValueTypeWrapper<double>>> BuildDoubleInterpolator() const override; \
    virtual TUniquePtr<TCameraInterpolator<TValueTypeWrapper<FVector3d>>> BuildVector3dInterpolator() const override; \
    virtual TUniquePtr<TCameraInterpolator<TValueTypeWrapper<FRotator>>> BuildRotatorInterpolator() const override;
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:156

---

### COMPOSABLECAMERASYSTEM_DEFINE_CAMERA_INTERPOLATOR { #composablecamerasystem_define_camera_interpolator }

```cpp
#define COMPOSABLECAMERASYSTEM_DEFINE_CAMERA_INTERPOLATOR(ThisClass, TInterpolatorClass) TUniquePtr<TCameraInterpolator<TValueTypeWrapper<double>>> ThisClass::BuildDoubleInterpolator() const \
{ \
    return MakeUnique<TInterpolatorClass<double>>(this); \
} \
TUniquePtr<TCameraInterpolator<TValueTypeWrapper<FVector3d>>> ThisClass::BuildVector3dInterpolator() const \
{ \
    return MakeUnique<TInterpolatorClass<FVector3d>>(this); \
} \
TUniquePtr<TCameraInterpolator<TValueTypeWrapper<FRotator>>> ThisClass::BuildRotatorInterpolator() const \
{ \
    return MakeUnique<TInterpolatorClass<FRotator>>(this); \
}
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:162