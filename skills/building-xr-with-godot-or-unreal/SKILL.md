---
name: building-xr-with-godot-or-unreal
description: Use when an AR, VR or MR project uses Godot 4 or Unreal Engine 5 instead of Unity or WebXR - enabling OpenXR, setting up the XR origin, camera and controllers, choosing a renderer, exporting or packaging for Meta Quest or another Android headset, or fixing "the headset shows nothing" in those engines.
---

# Building XR with Godot or Unreal

Both engines speak OpenXR, so the concepts from the Unity skills carry over:
an origin at the floor, a tracked camera, two tracked hands or controllers,
then interactions. Only the engine-specific steps below are verified; for
anything else, read the engine's XR docs for the exact version in use and say
which version you checked.

## Godot 4

### Project setup (desktop VR first)

1. Renderer: Godot recommends **Mobile** for desktop VR. For standalone
   Android headsets such as Quest, its Android deployment page advises the
   **Compatibility** renderer (OpenGL) while Mobile on Vulkan is refined.
2. Project Settings > **XR > OpenXR > Enabled**, and **XR > Shaders >
   Enabled**, then **Save & Restart** (OpenXR must be on before Godot starts).
3. Scene: `XROrigin3D` with children `XRCamera3D` and two `XRController3D`
   nodes named `LeftHand` and `RightHand` (tracker set to left and right hand).
4. Start XR from the root script:

```gdscript
extends Node3D

func _ready():
    var xr_interface := XRServer.find_interface("OpenXR")
    if xr_interface and xr_interface.is_initialized():
        DisplayServer.window_set_vsync_mode(DisplayServer.VSYNC_DISABLED)
        get_viewport().use_xr = true
    else:
        push_error("OpenXR not initialised, check the headset and runtime")
```

5. Raise `Engine.physics_ticks_per_second` (default 60) to match the headset's
   refresh rate, or physics looks choppy. Turning v-sync off is required
   because OpenXR does its own frame sync.

### Deploying to Quest or another Android headset

1. Android export prerequisites: OpenJDK 17, Android Studio, SDK path set in
   the editor settings.
2. **Project > Install Android Build Template...**
3. Install the **OpenXR vendors** plugin (Asset Library, or copy
   `addons/godotopenxrvendors` from its GitHub release). It provides the
   vendor loaders and settings for Meta, PICO, HTC and others.
4. Export preset: Android, named after the device (for example "Meta Quest"),
   **Use Gradle Build** on, **XR Mode = OpenXR**, **Runnable** on, and under
   **XR Features** pick the headset entry (Meta XR Features for Quest). Make one
   preset per device family: each needs its own loader.
5. Developer mode on the headset (see `setting-up-unity-vr` Step 4 for Meta's
   steps), then one-click deploy from the editor.

## Unreal Engine 5

What Epic's 5.9 documentation states:
- OpenXR is supported for head-mounted devices on **Windows and Android**.
  Handheld AR has a separate path.
- **Meta Quest 2 and 3 are validated by Epic with the native OpenXR plugin**,
  on PC and Android. Meta's own Unreal integration is "externally validated":
  Epic does not support its device-specific features.
- Plugin priority at launch is Oculus, then OpenXR, then Windows Mixed Reality,
  then SteamVR: the first plugin whose runtime connects wins. **If the Oculus
  or Meta plugin is enabled, it takes over from OpenXR**, so enable one stack
  on purpose.

For project creation, the VR template, Android packaging and Quest settings,
follow Epic's and Meta's Unreal setup pages for the exact engine version.
Steps were not checked here, so read them before giving instructions, and note
that Unreal projects are heavy for short course assignments.

## Then, for both engines

Apply `designing-xr-interactions`, `keeping-vr-comfortable`,
`designing-for-accessibility-in-xr`, `preparing-3d-assets-for-xr` and
`optimizing-xr-performance`. The budgets and comfort rules are about the
device and the human, not the engine.

## References

- Godot, Setting up XR: https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html
- Godot, Deploying to Android (XR): https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html
- Unreal Engine 5.9, Developing for head-mounted experiences with OpenXR: https://dev.epicgames.com/documentation/unreal-engine/developing-for-headmounted-experiences-with-openxr-in-unreal-engine
- Khronos, OpenXR: https://www.khronos.org/openxr/
