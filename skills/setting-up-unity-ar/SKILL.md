---
name: setting-up-unity-ar
description: Use when creating or fixing a Unity augmented reality app for phones or tablets with AR Foundation, ARCore (Android) or ARKit (iOS), including plane detection, tap-to-place, anchors, image tracking, AR build settings and "camera is black" or "planes never appear" problems.
---

# Setting up Unity for phone AR (AR Foundation)

Goal: an app that opens the camera on a real phone, detects a surface and lets
the user place one object that stays put, before any feature work.

## Step 0: Check what exists

Read `ProjectSettings/ProjectVersion.txt` and `Packages/manifest.json`.
**Use the provider plug-in versions that Unity lists for your AR Foundation
version** (for AR Foundation 6.0: Google ARCore XR Plug-in 6.0 and Apple ARKit
XR Plug-in 6.0). A mismatch is the first thing to fix.

Confirm the target phones: ARCore needs a device on Google's supported list;
ARKit needs an iPhone or iPad recent enough, and building for iOS needs a Mac
with Xcode.

## Step 1: Create the project

Fastest path: Unity Hub > New project > the AR mobile template, if your Hub
offers it (preconfigured packages, sample scene). Manual path: URP 3D project, then:

1. Package Manager: install `com.unity.xr.arfoundation`, plus
   `com.unity.xr.arcore` (Android) and/or `com.unity.xr.arkit` (iOS).
2. Project Settings > **XR Plug-in Management**: tick **Google ARCore** on the
   Android tab and **Apple ARKit** on the iOS tab.
3. Open **Project Validation** and fix every issue (it covers graphics API,
   minimum API level, architecture and similar settings that change between
   versions; follow it rather than a remembered list).
4. iOS: set a **Camera Usage Description** in Player Settings, or the app is
   rejected or crashes when it opens the camera.

## Step 2: Scene

The AR create menu items appear only once a provider is enabled in XR Plug-in
Management.

1. Delete the default Main Camera.
2. Hierarchy > right-click > XR > **AR Session** and XR > **XR Origin (Mobile AR)**.
   Exactly one of each.
3. On the XR Origin add the managers you need:
   - **AR Plane Manager** (with a plane prefab so users see detected surfaces)
   - **AR Raycast Manager** (for tap-to-place)
   - **AR Anchor Manager** (to keep placed content stable)
   - Others only when needed: AR Tracked Image Manager (needs a reference image
     library), AR Face Manager, AR Occlusion Manager, AR Mesh Manager.
4. Add a tap-to-place script, for example [tap-to-place.md](tap-to-place.md).

## Step 3: UX that AR needs

From Apple's AR guidelines and Google's ARCore design guidelines:

- **Offer AR only where it works.** If AR is optional, hide the feature on
  unsupported devices rather than showing an error (Apple).
- **Coach first.** Until a surface is found, show how to move the phone slowly
  over a textured surface (an animation beats text). Hide other UI meanwhile.
  On iOS the built-in coaching view does this; on Android build a simple one.
- **Show where the object will land** with a reticle aligned to the detected
  plane; a shadow under the object is a good destination cue (Google).
- **Place immediately, refine later.** Respond to the tap at once with what you
  have, then nudge the object onto the plane as detection improves. Do not try
  to align exactly to plane edges, they move (Apple).
- **Use plane classification** when it matters (furniture on "floor", a board
  game on "table"), and set a maximum placement distance (Google).
- **Simple gestures:** one-finger drag to move, two-finger rotate; accept a
  touch near a small object as a touch on it. Real objects at real size
  (1 unit = 1 m); offer scaling only when the app is not about real size.
- **Friendly wording**, no jargon. Examples from Apple's table:
  "Try turning on more lights and moving around." instead of "Insufficient
  features."; "Try moving your phone more slowly." instead of "Excessive motion
  detected."
- **Text:** minimal; critical labels in screen space; 3D text faces the user.
- **Interruptions:** after the app comes back from the background, hide placed
  objects while tracking recovers, and always offer a **Reset** button.
- **Image tracking:** keep 100 or fewer reference images active; when an image
  is lost, wait up to about one second before removing attached content (Apple).
- **Safety and comfort:** introduce movement gradually, avoid sweeping motions,
  keep sessions short when the phone is held up.
- Ignore taps on UI buttons when raycasting into the world.

## Step 4: Build and smoke test

Android: switch platform, connect a phone with USB debugging, Build And Run.
iOS: build the Xcode project, open it on a Mac, set the signing team, run.

- [ ] Camera feed appears (not black)
- [ ] Planes appear within a few seconds on a textured floor or table
- [ ] Tap places the object on the plane at the right scale
- [ ] Object stays in place when walking around it
- [ ] App survives going to background and back

For editor iteration, use AR Foundation's **XR Simulation** (see
`testing-xr-without-a-headset`), and say clearly that it does not replace a test
on a phone.

## Common failures

| Symptom | Usual cause |
|---|---|
| Black camera on device | No AR Camera Background on the camera, provider not enabled for this platform, or missing camera permission or usage description |
| No planes | Plane Manager missing or detection mode off, poor lighting, plain surface, phone moved too fast |
| Object floats or drifts | Placed without an anchor, or placed on a plane that was later merged |
| Works on Android, fails on iOS | ARKit plug-in not enabled or version mismatch with AR Foundation |
| Taps go through the UI | No UI check before raycasting |

## References

- Unity AR Foundation 6.0, Install AR Foundation (supported provider versions): https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.0/manual/project-setup/install-arfoundation.html
- Unity AR Foundation 6.0, XR Simulation getting started: https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.0/manual/xr-simulation/simulation-getting-started.html
- Apple, Human Interface Guidelines, Augmented reality: https://developer.apple.com/design/human-interface-guidelines/augmented-reality
- Google, ARCore design guidelines, Content placement: https://developers.google.com/ar/design/content/content-placement
