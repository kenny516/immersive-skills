---
name: framing-an-xr-experience
description: Use before building any new AR, VR or mixed reality experience, or when given an XR assignment, brief or vague idea, to pin down what the user does, on which device, in what physical space and why XR at all, and to write a one-page XR brief before any code.
---

# Framing an XR experience

Most XR projects that go wrong were never framed: nobody decided where the user
stands, what they hold, or why this needs to be immersive. Ten minutes here
saves days of rebuilding.

## Step 1: Read what already exists

Look for an assignment text, a README, an existing project or notes. Extract
every hard constraint (device, engine imposed by a teacher, deadline, required
features, grading criteria) before asking anything.

## Step 2: Answer these questions

Ask the user only for what you could not find, one question at a time.

1. **Reality level.** VR (fully virtual), AR on a phone or tablet (camera
   passthrough on a screen), or MR on a headset (passthrough, virtual content
   anchored in the room)?
2. **Target device.** Which exact device will it run on for the demo or grade?
   (Quest 2, Quest 3, Quest 3S, PC VR headset, Android phone with ARCore,
   iPhone, any browser.) "Whatever" is an answer: then choose for reach.
3. **Posture and space.** Seated, standing, room scale? How much free floor?
   Indoors, outdoors, a table?
4. **Input.** Controllers, hands, gaze, screen touch, voice?
5. **Core loop in one sentence.** "The user does X to achieve Y." If you cannot
   write it, the idea is not ready.
6. **Why XR.** What does immersion, scale, presence or anchoring in the real
   world give that a flat screen does not? If nothing, say so kindly.
7. **Session length and audience.** A 3-minute demo for a jury is a different
   product from a 30-minute training.
8. **Constraints.** Deadline, team size, engine or language imposed, assets
   available, must it work offline?
9. **Who might be left out.** Seated users, one hand only, no audio, colour
   blindness, glasses? Plan for them now (see
   `designing-for-accessibility-in-xr`); it is far cheaper than retrofitting.

## Step 3: Write the XR brief

Write it to `docs/xr-brief.md` in the project (or show it if there is no project
yet). Keep it to one page:

```markdown
# <Project name> - XR brief
- Reality: VR | phone AR | headset MR
- Target device(s): ...
- Posture / space: ...
- Input: ...
- Core loop: The user ... to ...
- Why XR: ...
- Session length / audience: ...
- Must have (graded or demo-critical): ...
- Nice to have: ...
- Out of scope: ...
- Constraints: deadline, engine, assets, team
- Accessibility: seated play, one-handed, captions, colour, comfort options
- Risks: (tracking conditions, comfort, performance, device access)
- How we will test without the device: ...
```

## Step 4: Get a yes

Show the brief and ask whether it matches what they want. Only then move to
`choosing-an-xr-stack` (or straight to the setup skill if the stack is imposed).

## Red flags

- Starting a Unity project before the target device is known.
- "AR" used loosely: phone AR and headset MR need different setups.
- More than three must-have features for a short assignment.
- No plan for testing when the user does not own the device.

## References

- W3C, XR Accessibility User Requirements (XAUR): https://www.w3.org/TR/xaur/
- Meta, Locomotion comfort and usability: https://developers.meta.com/horizon/design/locomotion-comfort-usability/
- Meta, Mixed reality design guidelines: https://developers.meta.com/horizon/design/mr-design-guideline/
- Apple, Human Interface Guidelines, Augmented reality: https://developer.apple.com/design/human-interface-guidelines/augmented-reality
- Meta, XR Simulator (testing without a headset): https://developers.meta.com/horizon/documentation/unity/xrsim-intro/
