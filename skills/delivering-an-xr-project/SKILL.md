---
name: delivering-an-xr-project
description: Use when finishing, handing in, demoing, sharing, publishing or submitting an AR, VR or WebXR project - building the final APK or IPA, sideloading to a Quest, hosting a WebXR build, recording a video, writing the README, preparing a course submission or jury demo, or checking Meta Quest store requirements (VRCs) before submission.
---

# Delivering an XR project

The person grading, testing or buying your project may have no headset, two
minutes and no patience for setup. Delivery is designing that moment.

## Step 1: Decide how people will run it

| Audience | Deliverable |
|---|---|
| Teacher or jury with a Quest | Signed release APK + sideload steps, or a WebXR HTTPS link |
| Reviewer without a headset | Video capture + WebXR link with emulation, or the editor project with the simulator set up |
| Phone AR users | Android APK (or a store build); iOS needs a Mac, Xcode and an Apple developer account to install |
| Public | Store submission (Meta Horizon Store, Google Play, App Store) or a hosted WebXR site |

## Step 2: Final build checklist (all targets)

- [ ] Release build, not development build; debug overlays and test scenes off
- [ ] Runs from a cold start on the target device; head-tracked graphics
      within 4 seconds or a loading indicator (Meta VRC Performance.3)
- [ ] Frame rate measured on the device (see `optimizing-xr-performance`)
- [ ] No crash, freeze or dead end; there is always a way back to the menu
      (VRC Functional.1 and .3)
- [ ] Pauses and resumes cleanly when the system menu opens (VRC Input.4)
- [ ] Recentre works (VRC Functional.9)
- [ ] Only the permissions the app needs (VRC Security.2)
- [ ] Comfort and accessibility options present (see
      `keeping-vr-comfortable`, `designing-for-accessibility-in-xr`)
- [ ] Every third-party asset, model, sound and font has its licence noted

## Step 3: Platform specifics

**Meta Quest, sideload (course, demo, beta):** the headset needs Developer
Mode (verified developer account, 18+, toggle in the Meta Horizon app, see
`setting-up-unity-vr` Step 4). Install with Build And Run, Meta Quest Developer
Hub, or `adb install -r app.apk`. Write these steps in the README for the
grader.

**Meta Quest, store submission:** Meta's Virtual Reality Checks (VRCs) apply.
Among the required ones: supported SDK and engine version (Packaging.4),
64-bit (Packaging.6), APK signature scheme v2 (Packaging.2), APK under 1 GB
and expansion file under 4 GB (Packaging.5), refresh rate targets
(Performance.1), focus awareness (Input.4), switching between hands and
controllers (Input.7), store assets including a trailer of 2 minutes or less,
and a **privacy policy**. Meta notes its test plans may be slightly out of
date: read the current page before submitting and list every VRC you could
not verify.

**WebXR:** host on HTTPS (Vercel, Netlify, GitHub Pages), set the correct base
path for assets, serve compressed models, and test the deployed URL in the
Quest browser, not only localhost.

**Phone AR:** test on the oldest phone you must support, in the room where the
demo happens; set the iOS camera usage description.

## Step 4: Video and README

- **Video:** record on the device (Quest's built-in recording, or a phone
  screen recording) to show real use, 1 to 3 minutes, starting with the core
  loop in the first 10 seconds. Say what the viewer is seeing.
- **README** sections: what it is (one sentence and a GIF), target device,
  how to install and run, controls, comfort and accessibility options, known
  issues, what was tested on a device vs only in a simulator, credits and
  licences, how it was built (engine and package versions).

## Step 5: Demo day

- Charge the headset and controllers; bring a USB-C data cable.
- Disable automatic updates and sleep; clear the boundary for the demo room.
- Have the video ready as a fallback.
- Prepare a 30-second verbal onboarding and keep the first session short.
- Clean the lenses and face interface between users.

## References

- Meta, Quest store requirements (VRCs): https://developers.meta.com/horizon/resources/publish-quest-req/
- Meta, Device setup and developer mode: https://developers.meta.com/horizon/documentation/native/android/mobile-device-setup/
- Meta, Browser remote debugging (testing the hosted WebXR page): https://developers.meta.com/horizon/documentation/web/browser-remote-debugging/
