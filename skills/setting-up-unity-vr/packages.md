# Unity XR packages (VR and headset MR)

Install from Package Manager > Unity Registry (by name) or by adding the id to
`Packages/manifest.json`. Versions below are the ones documented for Unity 6.7;
let Package Manager pick the version that matches your editor.

## Unity packages

| Package id | What it is | When |
|---|---|---|
| `com.unity.xr.management` | XR Plug-in Management | Always (pulled in by OpenXR) |
| `com.unity.xr.openxr` (1.18 for Unity 6.7) | OpenXR plug-in, feature groups, interaction profiles | Always |
| `com.unity.xr.interaction.toolkit` (3.x) | XRI: interactors, interactables, locomotion, UI, simulator | Default interaction stack |
| `com.unity.xr.hands` | Hand tracking data and gestures | Hand input |
| `com.unity.xr.meta-openxr` (2.6 for Unity 6.7) | Unity OpenXR: Meta - passthrough, planes, anchors, meshing on Quest through AR Foundation | Headset MR on Quest |
| `com.unity.xr.arfoundation` | AR Foundation | Headset MR (with meta-openxr) or phone AR |
| `com.unity.shadergraph` | Shader Graph | Required by XRI Starter Assets |

## Meta packages (Meta XR SDK)

| Package id | What it is |
|---|---|
| `com.meta.xr.sdk.all` | Meta XR All-in-One SDK (everything below) |
| `com.meta.xr.sdk.core` | Core SDK, camera rig, passthrough, building blocks |
| `com.meta.xr.sdk.interaction` / `com.meta.xr.sdk.interaction.ovr` | Meta Interaction SDK |
| `com.meta.xr.sdk.audio` | Spatial audio |
| `com.meta.xr.sdk.haptics` | Haptics |
| `com.meta.xr.sdk.platform` | Platform services (entitlement, achievements, multiplayer) |
| `com.meta.xr.sdk.voice` | Voice SDK |
| `com.meta.xr.simulator` | Meta XR Simulator (test without a headset) |
| `com.meta.xr.mrutilitykit` | MR Utility Kit (scene understanding helpers) |

**Pick one interaction stack per project**: XRI (cross-vendor OpenXR) or the
Meta Interaction SDK (Quest-specific). Mixing two rigs causes double input and
duplicated cameras. For a course project that may be graded on another headset,
XRI is the safer default.

## Templates (Unity Hub)

| Template id | Use |
|---|---|
| `com.unity.template.vr` | VR starter with XRI and OpenXR |
| `com.unity.template.mixed-reality` | Headset MR starter |
| `com.unity.template.vr-multiplayer` | VR with networking |
| `com.unity.template.mr-multiplayer` | MR with networking |

## Still to confirm per project

- The XRI major version the course or team expects (2.x and 3.x differ: Near-Far
  Interactor, Input Modality Manager and the simulator are 3.x).
- The Meta SDK and engine versions Meta currently accepts for store submission
  (VRC Packaging.4 says "supported", the window moves).

## Sources

- Unity 6.7 Manual, Meta Quest development (packages, templates, build profile): https://docs.unity3d.com/Manual/xr-meta-quest-build-profile-settings.html
- Unity OpenXR plug-in docs: https://docs.unity3d.com/Packages/com.unity.xr.openxr@1.17/manual/index.html
- Meta, Unity project setup and Meta XR packages: https://developers.meta.com/horizon/documentation/unity/unity-project-setup/
