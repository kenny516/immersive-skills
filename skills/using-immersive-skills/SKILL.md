---
name: using-immersive-skills
description: Use at the start of any AR, VR, mixed reality or XR work (Unity XR, OpenXR, Meta Quest, AR Foundation, ARCore, ARKit, WebXR, three.js, React Three Fiber, A-Frame), including a school XR assignment, before planning, writing code, answering setup questions or debugging. Routes to the right immersive-skills skill.
---

# Using Immersive Skills

XR work fails in ways ordinary app work does not: a build that runs fine in the
editor makes people sick in a headset, a package version mismatch silently
breaks tracking, a WebXR page refuses to start because it is not served over
HTTPS. These skills exist so those problems are caught on purpose, not by luck.

## The rule

When a task touches AR, VR, MR or XR, check the table below **before** you act
and invoke every skill that applies with the Skill tool. Announce it in one line
("Using immersive-skills:choosing-an-xr-stack to pick the engine"), then follow it.

If a skill turns out not to fit, say so and move on. Do not skip a skill
because the task "looks small": a two-line locomotion change is exactly where
comfort problems come from.

## Which skill when

| Situation | Skill |
|---|---|
| New idea, vague brief, assignment text, "I want to make an AR app that..." | `framing-an-xr-experience` |
| Which engine, device, SDK or library to use | `choosing-an-xr-stack` |
| Unity project for a headset (Quest, PC VR, other OpenXR headsets) | `setting-up-unity-vr` |
| Unity project for phone or tablet AR (Android, iOS) | `setting-up-unity-ar` |
| Browser experience (WebXR, three.js, React Three Fiber, A-Frame) | `setting-up-webxr` |
| Godot 4 or Unreal Engine 5 | `building-xr-with-godot-or-unreal` |
| Models from Blender or elsewhere, glTF/FBX, scale, polycount, textures, compression | `preparing-3d-assets-for-xr` |
| Getting assets: model, buy, download free, scan or generate; licences | `sourcing-and-creating-xr-assets` |
| Materials and textures that look good: PBR values, texel density, compression | `texturing-xr-materials` |
| Lighting: baked lightmaps, probes, reflections, AR light estimation, mood | `lighting-xr-scenes` |
| A whole world, room or level: art direction, style guide, blockout, modular kits | `building-xr-environments` |
| Grabbing, pointing, UI in 3D, text size, hands, placement, feedback | `designing-xr-interactions` |
| Anything that moves the camera or the player in VR | `keeping-vr-comfortable` |
| Seated, one-handed, captions, contrast, colour, motion sensitivity | `designing-for-accessibility-in-xr` |
| Low frame rate, stutter, heat, big scenes, "is it fast enough?" | `optimizing-xr-performance` |
| No headset or no phone at hand, CI, quick iteration | `testing-xr-without-a-headset` |
| Live access to Unity or Blender from Claude (plugins, MCP servers) | `connecting-xr-tools` |
| Handing in, demoing, recording, store submission, README | `delivering-an-xr-project` |

Typical order for a new project: framing, stack, one setup skill; environment
art direction and blockout early; assets, materials, lighting, interactions,
comfort and accessibility while building; performance and
testing throughout; delivery at the end.

## Rules that apply in every skill

1. **Versions are facts to check, not to remember.** XR packages move fast.
   Before you name a package version, a menu path or an API, read it from the
   project (`Packages/manifest.json`, `package.json`, lock files) or from the
   official docs for that version. If you could not check, say which version you
   assumed.
2. **The editor is not the device.** Say plainly what was only tested in the
   editor, a simulator or an emulator, and what still needs a real headset or phone.
3. **Comfort and safety beat features.** Never ship camera motion the user did
   not cause without going through `keeping-vr-comfortable`.
4. **Frame rate is a requirement, not a polish item.** A VR app below its target
   refresh rate is broken. Measure on the target device.
5. **Cite, do not invent.** Each skill ends with the official sources its
   numbers come from. When you give a number or a requirement that is not in a
   skill, check an official source first and name it.
6. **Talk in the user's language.** These skills are written in English; answer
   the user in the language they write in.

## When something is unclear

Ask one question at a time, and only when the answer changes what you build
(target device, AR vs VR, deadline, required features). Otherwise pick a safe
default, say which, and keep going.
