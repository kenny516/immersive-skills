---
name: testing-xr-without-a-headset
description: Use when there is no headset or AR phone at hand, when iterating quickly in the editor or the browser, when setting up automated or CI checks for an XR project, or when deciding what still has to be tested on a real device. Covers the XR Interaction Simulator, AR Foundation XR Simulation, Meta XR Simulator, IWER and the Immersive Web Emulator, and Quest Link.
---

# Testing XR without a headset

Simulators make iteration fast and let people without a device contribute.
They do not replace the device: comfort, frame rate, tracking quality and real
lighting only show up on hardware. Every report says which was used.

## Step 1: Pick the tool for the stack

| Stack | Tool | What it covers |
|---|---|---|
| Unity + XRI 3.x (VR) | **XR Interaction Simulator** (replaced the XR Device Simulator as the default in XRI 3.1) | Head, controllers and hands from keyboard and mouse in the editor; needs an XR Origin in the scene |
| Unity + Meta XR SDK or any OpenXR app on Windows/macOS | **Meta XR Simulator** (standalone OpenXR runtime) | Device profiles (Quest 3 default, Quest 2, 3S, Pro...), keyboard/mouse, Xbox or real Quest controllers, hands on some profiles, synthetic rooms with passthrough, scene data and anchors, several clients for multiplayer |
| Unity + AR Foundation (phone AR) | **XR Simulation** | Session, tracking, camera, planes (axis-aligned only), images, point clouds, raycasts, anchors, meshing, environment probes, occlusion, in sample rooms; not face, body or object tracking |
| WebXR + @react-three/xr | Built-in **IWER** emulation (default device `metaQuest3`) | Head, controllers, hands in a desktop browser on localhost |
| WebXR, other libraries | Meta's **Immersive Web Emulator** browser extension or IWER | Same idea; do not run both at once |
| Quest owner, PC VR workflow | **Quest Link** with the Windows OpenXR target | Real headset, fast iteration without building an APK; performance is the PC's, not the Quest's |

## Step 2: Set it up

**XR Interaction Simulator (Unity):** Package Manager > XR Interaction Toolkit
> Samples > import **XR Interaction Simulator**. Then either drop its prefab
in the scene or tick Project Settings > XR Plug-in Management > XR Interaction
Toolkit > **Use XR Interaction Simulator in scenes**. In Play mode, Tab
switches between moving the view and moving a device. Editor only.

**XR Simulation (AR Foundation):** Project Settings > XR Plug-in Management >
Plug-in Providers (desktop tab) > tick **XR Simulation**. Window > XR > AR
Foundation > **XR Environment**, open the Environment dropdown > **Install
sample environments**; they land in `Assets/UnityXRContent/ARFoundation`.
Editor only.

**Meta XR Simulator:** download it for Windows or macOS (Apple silicon) from
Meta, then use its toggle to make it the active OpenXR runtime. Apps must
request OpenXR 1.0 to 1.1; restart the app after changing the device profile.
It models the API, not the hardware or Android, so performance numbers from it
mean nothing.

**WebXR:** see `setting-up-webxr` Step 4.

## Step 3: Automate what you can

- Keep game logic out of input callbacks so it can be tested with plain unit
  tests (Unity Test Framework edit-mode tests, Vitest or Jest for web).
- In Unity, script a smoke play-mode test that loads the main scene and checks
  that the XR Origin, interactables and UI exist.
- For WebXR, run type checks, lint and a headless build in CI; IWER's
  experimental action recorder can replay recorded sessions in a browser.

## Step 4: The device test list

Whatever the simulator said, these need a real device before a demo or a
grade:
- [ ] Frame rate and heat over a few minutes of play
- [ ] Comfort of every locomotion and camera change
- [ ] Hand tracking reliability and controller haptics
- [ ] AR tracking on real surfaces and in the real lighting of the demo room
- [ ] Text readability and UI reach at real scale
- [ ] Pause, system menu and resume (focus loss)

If no device is available before the deadline, write in the README what was
tested only in simulation and what remains untested.

## References

- XR Interaction Toolkit 3.1, what's new (XR Interaction Simulator): https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.1/manual/whats-new-3.1.html
- Unity AR Foundation 6.0, XR Simulation getting started: https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.0/manual/xr-simulation/simulation-getting-started.html
- Meta, XR Simulator overview: https://developers.meta.com/horizon/documentation/unity/xrsim-intro/
- Meta, Introducing IWER: https://developers.meta.com/vr/blog/immersive-web-emulation-runtime-iwer-webxr-meta-quest-developer/
- pmndrs/xr, XR store (emulation): https://pmndrs.github.io/xr/docs/tutorials/store
