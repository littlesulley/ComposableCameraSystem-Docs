
# FComposableCameraLogCapture { #fcomposablecameralogcapture }

```cpp
#include <ComposableCameraLogCapture.h>
```

```cpp
class FComposableCameraLogCapture
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:67

> **Inherits:** `FOutputDevice`

Output device that watches `GLog` for warnings and errors emitted on any `LogComposableCamera*` log category and keeps the most recent N in a ring buffer for the debug panel's Warnings region to display.

Why this is needed: several non-fatal error paths in the runtime (running-camera null, referenced-director destroyed mid-blend, spline transition missing its rail actor, etc.) emit `UE_LOG(..., Error, ...)` but are only visible in Output Log. Users running PIE without Output Log open would miss them entirely. Mirroring them into the panel surfaces the signal in the same place the rest of the debug state lives.

Thread safety: [`Serialize`](#serialize) is called from whichever thread did the `UE_LOG`. The ring buffer is guarded by a CriticalSection, so the panel's game-thread read and any worker-thread write serialize cleanly. Capacity is small (16) so the critical section is never held long enough to matter.

Compiled out in shipping builds. Both Install/Uninstall and the accessor are `#if !UE_BUILD_SHIPPING`, so shipping games pay zero cost (no output device registered, no ring buffer memory, no lock).

### Public Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Serialize`](#serialize) `virtual` `override` |  |
| `bool` | [`CanBeUsedOnAnyThread`](#canbeusedonanythread) `virtual` `const` `inline` `override` |  |
| `bool` | [`CanBeUsedOnMultipleThreads`](#canbeusedonmultiplethreads) `virtual` `const` `inline` `override` |  |

---

#### Serialize { #serialize }

`virtual` `override`

```cpp
virtual void Serialize(const TCHAR * V, ELogVerbosity::Type Verbosity, const FName & Category) override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:89

---

#### CanBeUsedOnAnyThread { #canbeusedonanythread }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool CanBeUsedOnAnyThread() const override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:90

---

#### CanBeUsedOnMultipleThreads { #canbeusedonmultiplethreads }

`virtual` `const` `inline` `override`

```cpp
virtual inline bool CanBeUsedOnMultipleThreads() const override
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:91

### Public Static Attributes

| Return | Name | Description |
|--------|------|-------------|
| `int32` | [`MaxCapturedEntries`](#maxcapturedentries) `static` `constexpr` | Max entries the ring buffer keeps. Older entries overflow off the front. Exposed so the panel's height pass can reserve rows up front. |

---

#### MaxCapturedEntries { #maxcapturedentries }

`static` `constexpr`

```cpp
int32 MaxCapturedEntries = 16
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:86

Max entries the ring buffer keeps. Older entries overflow off the front. Exposed so the panel's height pass can reserve rows up front.

### Public Static Methods

| Return | Name | Description |
|--------|------|-------------|
| `void` | [`Install`](#install) `static` | Register with `GLog`. Idempotent. Calling twice is a no-op. |
| `void` | [`Uninstall`](#uninstall) `static` | Unregister from `GLog` and clear the ring buffer. Idempotent. |
| `void` | [`GetRecentEntries`](#getrecententries) `static` | Copy the current ring-buffer contents into `OutEntries`, oldest first. Safe to call from any thread; blocks briefly on the ring-buffer critical section but never for more than a few s. |
| `void` | [`Clear`](#clear) `static` | Clear captured warning/error entries from the ring buffer. |

---

#### Install { #install }

`static`

```cpp
static void Install()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:71

Register with `GLog`. Idempotent. Calling twice is a no-op.

---

#### Uninstall { #uninstall }

`static`

```cpp
static void Uninstall()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:74

Unregister from `GLog` and clear the ring buffer. Idempotent.

---

#### GetRecentEntries { #getrecententries }

`static`

```cpp
static void GetRecentEntries(TArray< FComposableCameraLogEntry > & OutEntries)
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:79

Copy the current ring-buffer contents into `OutEntries`, oldest first. Safe to call from any thread; blocks briefly on the ring-buffer critical section but never for more than a few s.

---

#### Clear { #clear }

`static`

```cpp
static void Clear()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:82

Clear captured warning/error entries from the ring buffer.

### Private Attributes

| Return | Name | Description |
|--------|------|-------------|
| TArray< [`FComposableCameraLogEntry`](FComposableCameraLogEntry.md#fcomposablecameralogentry) > | [`RingBuffer`](#ringbuffer)  |  |
| `FCriticalSection` | [`BufferCS`](#buffercs)  |  |
| `FDelegateHandle` | [`PostWorldInitHandle`](#postworldinithandle)  |  |
| `bool` | [`bInstalled`](#binstalled)  |  |

---

#### RingBuffer { #ringbuffer }

```cpp
TArray< FComposableCameraLogEntry > RingBuffer
```

Type: TArray< [`FComposableCameraLogEntry`](FComposableCameraLogEntry.md#fcomposablecameralogentry) >

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:101

---

#### BufferCS { #buffercs }

```cpp
FCriticalSection BufferCS
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:102

---

#### PostWorldInitHandle { #postworldinithandle }

```cpp
FDelegateHandle PostWorldInitHandle
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:103

---

#### bInstalled { #binstalled }

```cpp
bool bInstalled = false
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:104

### Private Static Methods

| Return | Name | Description |
|--------|------|-------------|
| [`FComposableCameraLogCapture`](#fcomposablecameralogcapture) & | [`Get`](#get) `static` | Returns the shared singleton instance. Keyed off static local so the first call installs and lifetime ends with module shutdown. Not exposed publicly: everything users want goes through the static Install / Uninstall / GetRecentEntries surface above. |

---

#### Get { #get }

`static`

```cpp
static FComposableCameraLogCapture & Get()
```

Defined in Source/ComposableCameraSystem/Public/Debug/ComposableCameraLogCapture.h:99

Returns the shared singleton instance. Keyed off static local so the first call installs and lifetime ends with module shutdown. Not exposed publicly: everything users want goes through the static Install / Uninstall / GetRecentEntries surface above.
