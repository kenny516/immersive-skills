---
name: setting-up-unity-vr
description: Use when creating, configuring or repairing a Unity VR or headset mixed reality project (Meta Quest, PC VR, other OpenXR headsets) - OpenXR feature groups and interaction profiles, XR Interaction Toolkit and Starter Assets, XR Origin, Meta Quest build profile, developer mode and sideloading, in-editor simulation, or "nothing shows in the headset" and "controllers do nothing" problems.
---

# Setting up Unity for VR and headset MR

Goal: a project that opens on the headset, tracks the head and both hands or
controllers, and lets the user grab one object and teleport, before any feature
work. Everything below was checked against Unity 6.7 and Meta's developer docs
(see References). Versions move fast: when the project's Unity version differs,
trust **Project Validation** and the package docs for that version.

## Step 0: Check what exists

Read `ProjectSettings/ProjectVersion.txt` and `Packages/manifest.json`.
- Note the Unity version and every `com.unity.xr.*` and `com.meta.xr.*` package.
- **Meta deprecated the Oculus XR plugin (`com.unity.xr.oculus`).** New Quest
  projects use OpenXR with the Meta feature group. If an old project still uses
  it, plan the move before adding features.
- If the course or team imposes a Unity or XRI version, keep it and adapt the
  steps; say which step differs.

## Step 1: Create the project

Unity Hub > New project, Unity 6:
- **VR** template (`com.unity.template.vr`): XRI, OpenXR, sample scene. Best
  default for a VR course project.
- **Mixed Reality** template (`com.unity.template.mixed-reality`): passthrough,
  plane and mesh detection, for headset MR.
- Multiplayer variants exist (VR Multiplayer, MR Multiplayer). Only pick them
  when the brief needs networking.

Manual path: URP 3D project, then the packages in [packages.md](packages.md).

## Step 2: XR Plug-in Management and OpenXR

1. Project Settings > **XR Plug-in Management**: tick **OpenXR** on the Android
   tab (Quest) and on the Windows tab (PC VR, Quest Link).
2. On the Android tab, under **OpenXR Feature Groups**, tick **Meta Quest
   Support**, then open its settings and tick the **Target Devices**.
3. Project Settings > XR Plug-in Management > **OpenXR** > **Interaction
   Profiles**: add **Oculus Touch Controller Profile** (Unity recommends it for
   Quest). Add **Meta Quest Touch Plus** or **Touch Pro** profiles only if you
   target those controllers. For hands, add the **Hand Interaction Profile**
   and install **XR Hands** (`com.unity.xr.hands`).
4. For Meta-specific features (passthrough, planes, anchors through AR
   Foundation) add **Unity OpenXR: Meta** (`com.unity.xr.meta-openxr`).
5. Open **Project Validation** (same window) and fix every item. It covers the
   settings that change between versions.

## Step 3: Interaction rig (XR Interaction Toolkit 3.x)

1. Install `com.unity.xr.interaction.toolkit`, then import **Starter Assets**
   from its Samples tab (needs Shader Graph). Also import the **XR Interaction
   Simulator** sample for editor testing.
2. In the scene, delete Main Camera and add the **XR Origin (XR Rig)** prefab
   from Starter Assets. It includes the **XR Input Modality Manager**, which
   switches between hands and controllers.
3. Floor: a plane with a collider plus **Teleportation Area**. Snap turn and
   continuous move come from the Starter Assets presets.
4. Grabbable object: Rigidbody, collider, **XR Grab Interactable**.
5. World-space UI: Canvas in World Space with **Tracked Device Graphic
   Raycaster**, and **XR UI Input Module** on the EventSystem. Place ray UI
   about 1 to 3 m away; touch UI within arm's reach (see
   `designing-xr-interactions` for the numbers).
6. Comfort: add `TunnelingVignette.prefab` as a child of the Main Camera and
   assign the locomotion providers to its controller (see
   `keeping-vr-comfortable`).
7. Editor testing: Project Settings > XR Plug-in Management > XR Interaction
   Toolkit > **Use XR Interaction Simulator in scenes**. In Play mode, Tab
   switches between moving the view and moving a device.

## Step 4: Build for Meta Quest

Use **File > Build Profiles > Meta Quest** (Unity 6.3+ can also install the
Meta packages from the Platform Browser). Defaults on Unity 6.7:

| Setting | Default |
|---|---|
| Graphics API | Vulkan |
| Minimum API level | 29 (Android 10) |
| Target API level | 32 (Android 12L) |
| Scripting backend | IL2CPP |
| Target architecture | ARM64 |
| Stereo rendering | Multiview (Instancing) |

Keep them: Meta's store requirements ask for 64-bit builds and a supported
SDK/engine version (VRC Packaging.6 and .4).

Headset setup, once per headset:
1. Verified Meta developer account (you must be 18 or older).
2. Meta Horizon phone app > headset icon > your headset > **Headset Settings >
   Developer Mode** on.
3. Connect a USB-C **data** cable. In the headset, Quick Settings > Settings >
   Developer > turn on **MTP Notification**, then accept the USB debugging
   prompt with **Always allow from this computer**.
4. Build And Run. For quick PC iteration, Quest Link with the Windows OpenXR
   target also works.

## Step 5: Smoke test on the device

- [ ] Scene appears within a few seconds, head tracking works, no black screen
- [ ] Both controllers (or hands) show and point
- [ ] Grab, release and throw the object
- [ ] Teleport and snap turn work; vignette shows during movement
- [ ] UI buttons react to the ray
- [ ] Open the system menu: the app pauses or hides hands and ignores input,
      and resumes cleanly (Meta VRC Input.4, focus awareness)
- [ ] Frame rate holds (see `optimizing-xr-performance`)

Say clearly in the report what was only tested in the simulator.

## Common failures

| Symptom | Usual cause |
|---|---|
| Black screen or app shows flat on Quest | OpenXR not ticked on the Android tab, or Meta Quest Support feature group off |
| Controllers visible but nothing reacts | No interaction profile added, or input actions not enabled (Starter Assets input action manager missing) |
| Hands not tracked | Hand Interaction Profile or XR Hands missing; hand tracking off in headset settings |
| Build fails on architecture | ARMv7 selected or Mono backend instead of IL2CPP |
| Device not listed in Build And Run | Developer Mode off, charge-only cable, or USB debugging prompt not accepted |
| Two conflicting rigs | XRI rig and Meta Interaction SDK rig in the same scene; pick one stack |

## References

- Unity 6.7 Manual, Meta Quest build profile settings: https://docs.unity3d.com/Manual/xr-meta-quest-build-profile-settings.html
- Unity OpenXR plug-in 1.17, Meta Quest Support: https://docs.unity3d.com/Packages/com.unity.xr.openxr@1.17/manual/features/metaquest.html
- XR Interaction Toolkit 3.5, Starter Assets (rig, presets, tunneling vignette): https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-starter-assets.html
- XR Interaction Toolkit 3.1, what's new (XR Interaction Simulator): https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.1/manual/whats-new-3.1.html
- Meta, Unity project setup (OculusXR plugin deprecated): https://developers.meta.com/horizon/documentation/unity/unity-project-setup/
- Meta, Device setup and developer mode: https://developers.meta.com/horizon/documentation/native/android/mobile-device-setup/
- Meta, Quest store requirements (VRCs): https://developers.meta.com/horizon/resources/publish-quest-req/
