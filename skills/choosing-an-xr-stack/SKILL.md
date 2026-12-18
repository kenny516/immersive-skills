---
name: choosing-an-xr-stack
description: Use when deciding which engine, SDK, framework or device to build an AR, VR or mixed reality project with (Unity with OpenXR and XR Interaction Toolkit, Meta XR SDK, AR Foundation, WebXR with three.js, React Three Fiber or A-Frame, Godot, Unreal), or when the user asks "what should I use for my XR project".
---

# Choosing an XR stack

Pick the stack from the brief, not from habit. If an engine is imposed (by a
course, a team, a client), skip to the matching setup skill and note the
constraint.

## Step 1: Start from three facts

From the XR brief (run `framing-an-xr-experience` first if there is none):
- Reality level: VR, phone AR or headset MR
- Target device and how people will get the app (store, sideload, a link)
- What the user already knows (C#, TypeScript, Python) and the deadline

## Step 2: Use the decision table

| Need | Default stack | Why |
|---|---|---|
| VR on Meta Quest or PC VR, portable across headsets, or a Unity course | Unity + OpenXR Plugin + XR Interaction Toolkit (XRI) | Vendor-neutral, well documented, ready-made rigs, grab, teleport, UI |
| Quest-only features (passthrough APIs, scene understanding, Meta avatars, Meta-specific hand interactions) | Unity + OpenXR + Unity OpenXR: Meta package, or Meta's own XR SDK | Access to Meta extensions; costs portability |
| Phone or tablet AR (Android and iOS) | Unity + AR Foundation + ARCore / ARKit plug-ins | One code base for both platforms, plane detection, raycasts, anchors, images |
| "Open a link, no install", demos on any headset browser, portfolio piece, web developer | WebXR: React Three Fiber + @react-three/xr (React/TypeScript) or three.js directly | Instant sharing, hot reload, runs in the Quest browser |
| Quick declarative prototype in HTML | A-Frame | Very fast for simple scenes; less control for complex apps |
| Open source engine, small builds | Godot 4 (built-in OpenXR, vendors plugin for Quest) | Fully open, lighter; smaller XR ecosystem |
| High-end PC VR visuals, Blueprint team | Unreal Engine 5 (OpenXR on Windows and Android) | Visual quality; Quest 2 and 3 are validated by Epic with native OpenXR; heavy for short assignments |
| Apple Vision Pro | Native visionOS (SwiftUI, RealityKit) or Unity with PolySpatial | Unity documents PolySpatial and visionOS support as Pro, Enterprise and Industry only |

Why OpenXR matters: it is Khronos' royalty-free, cross-platform standard API
for XR, with conformant runtimes from Meta, Google (Android XR), Valve
(SteamVR), Microsoft, PICO, HTC and others. Building on it keeps a project
portable; vendor SDKs add features on top.

Rules of thumb:
- **No web AR on iPhone.** Safari on iOS does not support WebXR (caniuse, Dec
  2026). If iOS matters, use Unity + AR Foundation or a native app.
- **One headset family and a short deadline** means fewer layers: use the
  template or starter assets of the chosen stack instead of building a rig.
- **The user's language counts.** A TypeScript developer will ship a WebXR
  prototype in a day; the same person may lose a week to Unity setup.

## Step 3: Write the decision down

Add a "Stack" section to `docs/xr-brief.md` with:
- Engine and version line (for example "Unity 6.x LTS", read the exact version
  from the Hub or `ProjectSettings/ProjectVersion.txt`)
- XR packages or libraries, without pinning versions you have not checked
- Target platform and build path (APK sideload, store, HTTPS URL)
- What you rejected and why, in one line each
- The testing plan without the device (see `testing-xr-without-a-headset`)

## Step 4: Hand off

- Unity + headset: `setting-up-unity-vr`
- Unity + phone AR: `setting-up-unity-ar`
- Browser: `setting-up-webxr`
- Godot or Unreal: `building-xr-with-godot-or-unreal`
- Every stack: `designing-xr-interactions`, `keeping-vr-comfortable`,
  `designing-for-accessibility-in-xr`, `preparing-3d-assets-for-xr` and
  `optimizing-xr-performance`.

## Red flags

- Mixing XR frameworks in one Unity project (for example two different camera
  rigs or input stacks) without a reason.
- Choosing a stack the user cannot test on the device they actually have.
- Promising a feature that only one vendor SDK provides while also promising
  "works on every headset".

## References

- Khronos, OpenXR overview and conformant runtimes: https://www.khronos.org/openxr/
- Unity PolySpatial 3.0 (licence note): https://docs.unity3d.com/Packages/com.unity.polyspatial@3.0/manual/index.html
- Unity AR Foundation 6.0, supported provider plug-ins: https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.0/manual/project-setup/install-arfoundation.html
- Godot, Setting up XR: https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html
- Unreal Engine 5.9, OpenXR for head-mounted experiences: https://dev.epicgames.com/documentation/unreal-engine/developing-for-headmounted-experiences-with-openxr-in-unreal-engine
- caniuse, WebXR Device API: https://caniuse.com/webxr
