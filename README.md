# Immersive Skills

Research-backed skills that help [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) build
augmented reality (AR), virtual reality (VR) and mixed reality (MR) projects end to end:
from a vague idea or a course assignment to a build running on a headset or a phone.

Each skill tells Claude *when* to step in and *how* to do the job the way the platform
vendors recommend. Every number and setting in the skills comes from an official source
that was read when the skill was written, and each skill lists those sources at the end.

## Install

In Claude Code:

```
/plugin marketplace add kenny516/immersive-skills
/plugin install immersive-skills@immersive-skills
```

Or from a terminal:

```bash
claude plugin marketplace add kenny516/immersive-skills
claude plugin install immersive-skills@immersive-skills
```

Restart Claude Code, then ask for XR work as you normally would. To try a local copy,
use the folder path instead of `kenny516/immersive-skills`.

## What is inside

| Skill | Claude uses it when |
|---|---|
| `using-immersive-skills` | Any XR work starts. Routes to the right skill and sets the ground rules. |
| `framing-an-xr-experience` | You have an idea or an assignment. Produces a one-page XR brief. |
| `choosing-an-xr-stack` | Picking Unity, WebXR, Godot or Unreal, and the device. |
| `setting-up-unity-vr` | Unity VR or headset MR: OpenXR, XR Interaction Toolkit 3.x, Meta Quest build profile, developer mode. |
| `setting-up-unity-ar` | Phone AR with AR Foundation, ARCore and ARKit: planes, tap to place, anchors, image tracking. |
| `setting-up-webxr` | Browser VR or AR with React Three Fiber and `@react-three/xr`, three.js or A-Frame; HTTPS and Quest debugging. |
| `building-xr-with-godot-or-unreal` | Godot 4 or Unreal Engine 5 with OpenXR, including Android headset export. |
| `preparing-3d-assets-for-xr` | Modelling, exporting and optimising assets: glTF/GLB, FBX, scale, budgets, Draco, meshopt, KTX2. |
| `sourcing-and-creating-xr-assets` | Deciding to model, buy, download, scan or generate each asset; CC0 libraries and licences; AI output clean-up. |
| `texturing-xr-materials` | Materials that look right: PBR value ranges, texel density, channel packing, colour space, ASTC and KTX2. |
| `lighting-xr-scenes` | Baked lightmaps, light and reflection probes, WebXR image-based lighting, AR light estimation, passthrough light. |
| `building-xr-environments` | A whole world or room: art direction, style guide, blockout at real scale, modular kits, trim sheets, comfort. |
| `designing-xr-interactions` | Grab, ray, buttons, world-space UI, text size, hands, feedback. |
| `keeping-vr-comfortable` | Anything moves the camera or the player: teleport, turning, vignettes, seated play. |
| `designing-for-accessibility-in-xr` | Seated and one-handed play, captions, contrast, motion sensitivity. |
| `optimizing-xr-performance` | Frame drops, heat, draw calls, profiling on device, WebXR budgets. |
| `testing-xr-without-a-headset` | XR Interaction Simulator, Meta XR Simulator, AR Foundation simulation, WebXR emulation. |
| `connecting-xr-tools` | Letting Claude drive Unity or Blender through a plugin or MCP server, with consent and safety notes. |
| `delivering-an-xr-project` | Final build, sideloading, hosting, video, README, demo day and store requirements. |

The plugin also has one hook. When a session starts in a folder that looks like an XR
project (a Unity project with XR packages, a web project with a WebXR library, or a Godot
project with OpenXR enabled), it adds a one-line note telling Claude to use these skills.
In any other folder it prints nothing.

## Examples

Ask Claude in plain words. For example:

- "I have to make a VR mini-game in Unity for my course, Quest 3, two weeks. Help me plan it."
- "Set up a Unity 6 project for Quest with OpenXR and the XR Interaction Toolkit."
- "Add tap-to-place on detected planes to my AR Foundation app."
- "My React Three Fiber scene shows no Enter VR button on the Quest browser."
- "This Blender model is huge and the wrong way up in Unity. Fix the export."
- "My VR room looks flat and cheap. Make it look good without killing the frame rate."
- "Where can I get free textures and props I'm allowed to use, and how do I make them match?"
- "The game stutters on the headset. Find out why."
- "Add teleport and snap turn, and make it comfortable for people prone to motion sickness."
- "I don't have a headset at home. How do I test this?"
- "Get the project ready for demo day: build, video and README."

## How the skills are written

- **Sourced.** Each recommendation comes from an official page (Meta, Unity, Apple,
  Google, Khronos, W3C, Godot, Epic, the library maintainers). The full list is in
  [docs/REFERENCES.md](docs/REFERENCES.md), along with points that are still open.
- **Honest about versions.** Where an answer depends on the engine or package version,
  the skill says which version the source covers and asks Claude to check the project's own.
- **Safe with your machine.** The skills never install MCP servers, editor plugins or
  packages on their own. `connecting-xr-tools` explains the options and asks first.
- **Device-aware.** Claude says plainly what was only tested in a simulator and still
  needs a real headset or phone.

## Contributing

Corrections and new skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first:
the main rule is that every recommendation must cite a source you have read.

## Licence

[MIT](LICENSE). The skills are original text. They link to vendor documentation but do
not copy it. Platform names are trademarks of their owners; this project is not affiliated
with Meta, Unity, Apple, Google, Epic Games, the Godot Foundation, Khronos or W3C.
