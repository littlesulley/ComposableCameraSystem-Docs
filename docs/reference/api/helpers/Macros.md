

# Macros

---

### UE_COMPOSABLE_CAMERA_TRACE { #ue_composable_camera_trace }

```cpp
#define UE_COMPOSABLE_CAMERA_TRACE 0
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraTrace.h:12

---

### COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR { #composablecamerasystem_declare_camera_interpolator }

```cpp
#define COMPOSABLECAMERASYSTEM_DECLARE_CAMERA_INTERPOLATOR() public: \
    virtual TUniquePtr<TCameraInterpolator<TValueTypeWrapper<double>>> BuildDoubleInterpolator() const override; \
    virtual TUniquePtr<TCameraInterpolator<TValueTypeWrapper<FVector3d>>> BuildVector3dInterpolator() const override; \
    virtual TUniquePtr<TCameraInterpolator<TValueTypeWrapper<FRotator>>> BuildRotatorInterpolator() const override;
```

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:153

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

Defined in Source/ComposableCameraSystem/Public/Interpolator/ComposableCameraInterpolatorBase.h:159

---

### LOCTEXT_NAMESPACE { #loctext_namespace }

```cpp
#define LOCTEXT_NAMESPACE "ComposableCameraSystemBlueprintLibrary"
```

Defined in Source/ComposableCameraSystem/Public/Utils/ComposableCameraBlueprintLibrary.h:30