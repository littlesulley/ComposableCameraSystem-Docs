
# FComposableCameraPose { #fcomposablecamerapose }

```cpp
#include <ComposableCameraCameraBase.h>
```

```cpp
struct FComposableCameraPose
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:51

Camera pose state produced by node evaluation and consumed by the PCM.

Field categories:

* Transform (Position, Rotation). Always lerped.
* FOV dual-mode (FieldOfView, FocalLength). A pose expresses FOV either in degrees (FieldOfView > 0) or via physical optics (FocalLength > 0), never both. Use [GetEffectiveFieldOfView()](#geteffectivefieldofview) to resolve to degrees. [BlendBy()](#blendby) resolves both sides to degrees BEFORE lerping and emits a degrees-mode result (FocalLength = -1). See "FOV resolution invariant" in DesignDoc.
* Physical camera (SensorWidth/Height, Aperture, FocusDistance, ISO, etc.). Always lerped; only applied to post-process when PhysicalCameraBlendWeight > 0 for DoF or ExposureBlendWeight > 0 for exposure.
* Projection & aspect (ProjectionMode, ConstrainAspectRatio, ...). Booleans and enums snap at 50% blend factor; numerics (OrthographicWidth etc.) lerp normally.
* Post-process (PostProcessSettings). Blended via FPostProcessUtils::BlendPostProcessSettings in [BlendBy()](#blendby). Individual properties are only active when their corresponding bOverride_* flag is true; a default-constructed FPostProcessSettings (all overrides off) contributes nothing, so cameras without a PostProcess node pay no cost. At apply-time in PopulateCameraViewFromCameraPose, pose PP is layered on top of the base PP settings using OverridePostProcessSettings.

Sentinel semantics (<= 0 means "unset"):

* FieldOfView: -1 means "use FocalLength".
* FocusDistance: -1 means "no DoF override". These fields use LerpOptional semantics in [BlendBy()](#blendby): if one side is unset, the valid side's value is inherited across the blend rather than lerped through a meaningless range.

### Public Attributes

| Return | Name | Description |
|--------|------|-------------|
| `FVector` | [`Position`](#position)  |  |
| `FRotator` | [`Rotation`](#rotation)  |  |
| `double` | [`FieldOfView`](#fieldofview)  | Horizontal FOV in degrees. If <= 0, FocalLength is used instead. |
| `float` | [`FocalLength`](#focallength)  | Focal length in mm. If <= 0, FieldOfView (in degrees) is used instead. |
| `float` | [`SensorWidth`](#sensorwidth)  | Sensor width in mm. Super35 default. |
| `float` | [`SensorHeight`](#sensorheight)  | Sensor height in mm. |
| `float` | [`Aperture`](#aperture-1)  | Lens aperture in f-stops. Used for DoF when PhysicalCameraBlendWeight > 0. |
| `float` | [`FocusDistance`](#focusdistance)  | Focus distance in world units. <= 0 means "no DoF override" (sentinel). |
| `float` | [`ShutterSpeed`](#shutterspeed)  | Shutter speed in 1/seconds. Used for exposure when ExposureBlendWeight > 0. |
| `float` | [`ISO`](#iso)  | Sensor sensitivity in ISO. |
| `int32` | [`DiaphragmBladeCount`](#diaphragmbladecount)  | Number of blades in the lens diaphragm (affects bokeh shape). |
| `float` | [`SqueezeFactor`](#squeezefactor)  | Anamorphic squeeze factor. 1.0 = spherical. |
| `float` | [`Overscan`](#overscan)  | Sensor overscan percentage (0 = none). |
| `float` | [`PhysicalCameraBlendWeight`](#physicalcamerablendweight)  | Blend weight for physical-camera DoF post-process contribution. 0 = skip DoF-derived physical settings. 1 = apply DoF settings at full strength. Naturally gates the fade-in of DoF during non-physical -> physical transitions. |
| `float` | [`ExposureBlendWeight`](#exposureblendweight)  | Blend weight for physical-camera exposure contribution (ISO / ShutterSpeed). 0 = leave exposure untouched. 1 = apply exposure settings at full strength. |
| `TEnumAsByte< ECameraProjectionMode::Type >` | [`ProjectionMode`](#projectionmode)  | Projection mode (Perspective or Orthographic). Snapped at 50% blend. |
| `bool` | [`ConstrainAspectRatio`](#constrainaspectratio)  | Whether to constrain aspect ratio (letterbox). Snapped at 50% blend. |
| `bool` | [`OverrideAspectRatioAxisConstraint`](#overrideaspectratioaxisconstraint)  | Whether to override the default aspect ratio axis constraint. Snapped at 50% blend. |
| `TEnumAsByte< EAspectRatioAxisConstraint >` | [`AspectRatioAxisConstraint`](#aspectratioaxisconstraint)  | Axis constraint (only honored when OverrideAspectRatioAxisConstraint is true). Snapped at 50% blend. |
| `float` | [`OrthographicWidth`](#orthographicwidth)  | Orthographic view width in world units (only honored when ProjectionMode = Orthographic). |
| `float` | [`OrthoNearClipPlane`](#orthonearclipplane)  | Ortho near clip plane (only honored when ProjectionMode = Orthographic). |
| `float` | [`OrthoFarClipPlane`](#orthofarclipplane)  | Ortho far clip plane (only honored when ProjectionMode = Orthographic). |

---

#### Position { #position }

```cpp
FVector Position { 0, 0, 0 }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:59

---

#### Rotation { #rotation }

```cpp
FRotator Rotation { 0, 0, 0 }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:62

---

#### FieldOfView { #fieldofview }

```cpp
double FieldOfView { -1.0 }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:68

Horizontal FOV in degrees. If <= 0, FocalLength is used instead.

---

#### FocalLength { #focallength }

```cpp
float FocalLength { 35.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:72

Focal length in mm. If <= 0, FieldOfView (in degrees) is used instead.

---

#### SensorWidth { #sensorwidth }

```cpp
float SensorWidth { 24.89f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:78

Sensor width in mm. Super35 default.

---

#### SensorHeight { #sensorheight }

```cpp
float SensorHeight { 18.67f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:82

Sensor height in mm.

---

#### Aperture { #aperture-1 }

```cpp
float Aperture { 2.8f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:86

Lens aperture in f-stops. Used for DoF when PhysicalCameraBlendWeight > 0.

---

#### FocusDistance { #focusdistance }

```cpp
float FocusDistance { -1.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:90

Focus distance in world units. <= 0 means "no DoF override" (sentinel).

---

#### ShutterSpeed { #shutterspeed }

```cpp
float ShutterSpeed { 60.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:94

Shutter speed in 1/seconds. Used for exposure when ExposureBlendWeight > 0.

---

#### ISO { #iso }

```cpp
float ISO { 100.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:98

Sensor sensitivity in ISO.

---

#### DiaphragmBladeCount { #diaphragmbladecount }

```cpp
int32 DiaphragmBladeCount { 8 }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:102

Number of blades in the lens diaphragm (affects bokeh shape).

---

#### SqueezeFactor { #squeezefactor }

```cpp
float SqueezeFactor { 1.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:106

Anamorphic squeeze factor. 1.0 = spherical.

---

#### Overscan { #overscan }

```cpp
float Overscan { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:110

Sensor overscan percentage (0 = none).

---

#### PhysicalCameraBlendWeight { #physicalcamerablendweight }

```cpp
float PhysicalCameraBlendWeight { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:119

Blend weight for physical-camera DoF post-process contribution. 0 = skip DoF-derived physical settings. 1 = apply DoF settings at full strength. Naturally gates the fade-in of DoF during non-physical -> physical transitions.

---

#### ExposureBlendWeight { #exposureblendweight }

```cpp
float ExposureBlendWeight { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:126

Blend weight for physical-camera exposure contribution (ISO / ShutterSpeed). 0 = leave exposure untouched. 1 = apply exposure settings at full strength.

---

#### ProjectionMode { #projectionmode }

```cpp
TEnumAsByte< ECameraProjectionMode::Type > ProjectionMode { ECameraProjectionMode::Perspective }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:132

Projection mode (Perspective or Orthographic). Snapped at 50% blend.

---

#### ConstrainAspectRatio { #constrainaspectratio }

```cpp
bool ConstrainAspectRatio { false }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:136

Whether to constrain aspect ratio (letterbox). Snapped at 50% blend.

---

#### OverrideAspectRatioAxisConstraint { #overrideaspectratioaxisconstraint }

```cpp
bool OverrideAspectRatioAxisConstraint { false }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:140

Whether to override the default aspect ratio axis constraint. Snapped at 50% blend.

---

#### AspectRatioAxisConstraint { #aspectratioaxisconstraint }

```cpp
TEnumAsByte< EAspectRatioAxisConstraint > AspectRatioAxisConstraint { EAspectRatioAxisConstraint::AspectRatio_MaintainYFOV }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:144

Axis constraint (only honored when OverrideAspectRatioAxisConstraint is true). Snapped at 50% blend.

---

#### OrthographicWidth { #orthographicwidth }

```cpp
float OrthographicWidth { 512.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:148

Orthographic view width in world units (only honored when ProjectionMode = Orthographic).

---

#### OrthoNearClipPlane { #orthonearclipplane }

```cpp
float OrthoNearClipPlane { 0.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:152

Ortho near clip plane (only honored when ProjectionMode = Orthographic).

---

#### OrthoFarClipPlane { #orthofarclipplane }

```cpp
float OrthoFarClipPlane { 10000.f }
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:156

Ortho far clip plane (only honored when ProjectionMode = Orthographic).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `bool` | [`HasPostProcessSettings`](#haspostprocesssettings) `const` `inline` | True when this pose carries post-process overrides. |
| `const FPostProcessSettings *` | [`GetPostProcessSettings`](#getpostprocesssettings) `const` `inline` | Read-only pointer to this pose's post-process settings, or nullptr when unset. |
| `FPostProcessSettings &` | [`EnsureMutablePostProcessSettings`](#ensuremutablepostprocesssettings)  | Acquire exclusive mutable post-process settings via the zero-alloc steady-state COW pool. |
| `void` | [`SetPostProcessSettings`](#setpostprocesssettings)  | Copy external post-process settings into this pose's pooled payload. |
| `void` | [`ClearPostProcessSettings`](#clearpostprocesssettings) `inline` | Drop any post-process payload carried by this pose. |
| `void` | [`AddStructReferencedObjects`](#addstructreferencedobjects) `const` | Surface UObject references inside PostProcessPayload (LUT textures, blendable materials) to GC. |
| `double` | [`GetEffectiveFieldOfView`](#geteffectivefieldofview) `const` | Resolve the effective horizontal FOV in degrees. Uses FocalLength + SensorWidth if FocalLength > 0, otherwise uses FieldOfView directly. Falls back to a reasonable default if both are unset. |
| `void` | [`SetFieldOfViewDegrees`](#setfieldofviewdegrees)  | Set FOV in degrees, clearing the FocalLength sentinel so this pose is unambiguously in degrees mode. Nodes that produce an FOV in degrees (like FieldOfViewNode) should call this instead of assigning FieldOfView directly. |
| `bool` | [`ApplyPhysicalCameraSettings`](#applyphysicalcamerasettings) `const` | Apply physical-camera-derived settings (DoF, exposure) to a post-process settings block. DoF is gated by PhysicalCameraBlendWeight; exposure is gated by ExposureBlendWeight. The physical-exposure enable flag is preserved, not toggled here. When that flag is enabled upstream, Lens-driven f-stop changes follow UE's physical-camera semantics and may affect exposure. |
| `void` | [`BlendBy`](#blendby)  | Blend this pose toward Other by OtherWeight in [0, 1]. Blend rules (see struct comment for categories): |

---

#### HasPostProcessSettings { #haspostprocesssettings }

`const` `inline`

```cpp
inline bool HasPostProcessSettings() const
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:178

True when this pose carries post-process overrides.

---

#### GetPostProcessSettings { #getpostprocesssettings }

`const` `inline`

```cpp
inline const FPostProcessSettings * GetPostProcessSettings() const
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:181

Read-only pointer to this pose's post-process settings, or nullptr when unset.

---

#### EnsureMutablePostProcessSettings { #ensuremutablepostprocesssettings }

```cpp
FPostProcessSettings & EnsureMutablePostProcessSettings()
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:184

Acquire exclusive mutable post-process settings via the zero-alloc steady-state COW pool.

---

#### SetPostProcessSettings { #setpostprocesssettings }

```cpp
void SetPostProcessSettings(const FPostProcessSettings & InSettings)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:187

Copy external post-process settings into this pose's pooled payload.

---

#### ClearPostProcessSettings { #clearpostprocesssettings }

`inline`

```cpp
inline void ClearPostProcessSettings()
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:190

Drop any post-process payload carried by this pose.

---

#### AddStructReferencedObjects { #addstructreferencedobjects }

`const`

```cpp
void AddStructReferencedObjects(class FReferenceCollector & Collector) const
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:197

Surface UObject references inside PostProcessPayload (LUT textures, blendable materials) to GC.

---

#### GetEffectiveFieldOfView { #geteffectivefieldofview }

`const`

```cpp
double GetEffectiveFieldOfView() const
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:208

Resolve the effective horizontal FOV in degrees. Uses FocalLength + SensorWidth if FocalLength > 0, otherwise uses FieldOfView directly. Falls back to a reasonable default if both are unset.

---

#### SetFieldOfViewDegrees { #setfieldofviewdegrees }

```cpp
void SetFieldOfViewDegrees(double InFieldOfViewDegrees)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:214

Set FOV in degrees, clearing the FocalLength sentinel so this pose is unambiguously in degrees mode. Nodes that produce an FOV in degrees (like FieldOfViewNode) should call this instead of assigning FieldOfView directly.

---

#### ApplyPhysicalCameraSettings { #applyphysicalcamerasettings }

`const`

```cpp
bool ApplyPhysicalCameraSettings(FPostProcessSettings & InOutPostProcessSettings, bool bOverwriteSettings = false) const
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:227

Apply physical-camera-derived settings (DoF, exposure) to a post-process settings block. DoF is gated by PhysicalCameraBlendWeight; exposure is gated by ExposureBlendWeight. The physical-exposure enable flag is preserved, not toggled here. When that flag is enabled upstream, Lens-driven f-stop changes follow UE's physical-camera semantics and may affect exposure.

**Returns**

true if any settings were written, false if the call was a no-op.

##### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `InOutPostProcessSettings` | `FPostProcessSettings &` | Target to modify. |
| `bOverwriteSettings` | `bool` | If true, overwrites already-set post-process entries; else only writes unset ones. |

---

#### BlendBy { #blendby }

```cpp
void BlendBy(const FComposableCameraPose & Other, float OtherWeight)
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:239

Blend this pose toward Other by OtherWeight in [0, 1]. Blend rules (see struct comment for categories):

* Position: linear lerp.
* Rotation: delta-angle lerp (normalized).
* FOV: resolve both sides via [GetEffectiveFieldOfView()](#geteffectivefieldofview), lerp degrees, emit degrees-mode result (FocalLength = -1).
* Physical numerics: linear lerp.
* Sentinel fields (FocusDistance): LerpOptional. Inherit valid side if the other is unset.
* Projection booleans/enums: snap at OtherWeight >= 0.5.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`StartupPostProcessPool`](#startuppostprocesspool) `static` | Module lifecycle hooks for the reusable FPostProcessSettings payload pool. |
| `void` | [`ShutdownPostProcessPool`](#shutdownpostprocesspool) `static` |  |

---

#### StartupPostProcessPool { #startuppostprocesspool }

`static`

```cpp
static void StartupPostProcessPool()
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:200

Module lifecycle hooks for the reusable FPostProcessSettings payload pool.

---

#### ShutdownPostProcessPool { #shutdownpostprocesspool }

`static`

```cpp
static void ShutdownPostProcessPool()
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:201

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| `TSharedPtr< FPostProcessSettings >` | [`PostProcessPayload`](#postprocesspayload)  | Optional pooled Copy-on-Write post-process payload. Null when no node or proxy contributed post-process overrides, keeping sizeof(FComposableCameraPose) compact (~136 bytes vs ~2.5 KB) and making pose copies and blends zero-cost for the common non-PP case. |
| `uint32` | [`PostProcessPayloadPoolGeneration`](#postprocesspayloadpoolgeneration)  | Generation token stamped by FPostProcessPayloadPool when PostProcessPayload was acquired from the active pool; 0 means unpooled (exclusive when IsUnique()). Prevents COW aliasing across pool Shutdown/Startup cycles. |

---

#### PostProcessPayload { #postprocesspayload }

```cpp
TSharedPtr< FPostProcessSettings > PostProcessPayload
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:167

Optional pooled Copy-on-Write post-process payload. Null when no node or proxy contributed post-process overrides, keeping sizeof(FComposableCameraPose) compact (~136 bytes vs ~2.5 KB) and making pose copies and blends zero-cost for the common non-PP case.

---

#### PostProcessPayloadPoolGeneration { #postprocesspayloadpoolgeneration }

```cpp
uint32 PostProcessPayloadPoolGeneration = 0
```

Defined in Source/ComposableCameraSystem/Public/Cameras/ComposableCameraCameraBase.h:172

Generation token stamped by FPostProcessPayloadPool when PostProcessPayload was acquired from the active pool; 0 means unpooled (exclusive when IsUnique()). Prevents COW aliasing across pool Shutdown/Startup cycles.
