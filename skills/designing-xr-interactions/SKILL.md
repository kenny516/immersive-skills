---
name: designing-xr-interactions
description: Use when designing or implementing how users act in AR, VR or MR - grabbing, pointing with rays, pressing buttons, world-space UI and menus, text size, hand tracking, object placement, haptics, audio and visual feedback - or when an interaction feels wrong, is hard to discover, hard to hit or unreliable.
---

# Designing XR interactions

In XR the user's body is the controller. Good interactions are obvious without
a tutorial, forgiving of shaky hands and always answer back. Numbers below come
from Meta's and Apple's design guidelines (see References); treat them as
starting points and check them on the device.

## Step 1: List the verbs

From the brief's core loop, list every verb (pick up, throw, point, press,
place, rotate, scale, move, open a menu). For each, decide:
- **Near or far?** Direct touch or grab within arm's reach; ray beyond it, or
  teleport closer.
- **Which input?** Controller trigger or grip, hand pinch or poke, screen tap
  (phone AR). Plan the switch between hands and controllers (Meta VRC Input.7)
  and a one-handed way to play (VRC Accessibility.4, recommended).
- **What confirms it?** Visual state, sound, haptics on controllers.

Write the table into `docs/xr-brief.md` under "Interactions".

## Step 2: Use the stack's building blocks first

- **Unity XRI 3.x:** Near-Far Interactor (grab and ray), XR Grab Interactable
  (movement type Instantaneous, Kinematic or Velocity Tracking for physics
  feel), XR Simple Interactable, Teleportation Area/Anchor, XR Socket
  Interactor for "put this here", poke interaction for pressing UI with a
  finger, XR Input Modality Manager for hands vs controllers. Open the Starter
  Assets DemoScene before writing custom code.
- **AR Foundation:** raycast against planes, then place (see
  `setting-up-unity-ar`); XRI's touchscreen gesture input covers drag, pinch
  and twist.
- **React Three Fiber / @react-three/xr:** pointer events on meshes
  (`onClick`, `onPointerEnter`, `onPointerLeave`) work with controllers and
  hands. Check the current pmndrs docs before naming grab or teleport helpers.

Write custom interaction code only when the building block cannot do it, and
say why.

## Step 3: Where UI goes

| Rule | Value | Source |
|---|---|---|
| Direct-touch UI distance | 42 to 46 cm from the user | Meta hands UI |
| Ray UI distance | 0.8 to 3 m | Meta hands UI |
| Avoid | 0.5 to 0.8 m: too far to touch, too close for a comfortable ray | Meta hands UI |
| Frequent controls | Lower half of the panel | Meta hands UI |
| Panels | User can move them; not on the wrist; not locked to the head | Meta hands UI, VRC Functional.10 |
| Field of view | Keep important content in the centre, not at the sides | Meta comfort, Apple HIG |
| Mixed reality | Content about 1 m away, slightly below eye level, aligned to real surfaces | Meta MR guidelines |
| Phone AR | Controls in screen space; few on screen | Apple HIG AR |

## Step 4: Make targets hittable and text readable

- **Hit targets:** at least 48 dp at panel scale (about 22 mm), visuals at
  least 32 dp; for rays, an angular size of about 2.5 to 3 degrees. Leave about
  12 mm between touch buttons; a pressable button travels about 7 mm (Meta).
- **Spacing on visionOS:** button centres at least 60 pt apart (Apple HIG).
- **Text:** 14 px minimum, 18 px or more for comfortable reading, plain sans
  serif, no italics, no depth effects on text (Meta typography). Contrast at
  least 4.5:1, 3:1 for large text and UI shapes (WCAG, cited by Meta). See
  `designing-for-accessibility-in-xr`.
- **Colliders** a bit larger than the visible object; snapping (rotation steps,
  sockets, grid) when precision is not the point.

## Step 5: Feedback on every state

Every interactable needs visible **idle**, **hovered** and **selected** states.
Add:
- A short haptic pulse on select with controllers. With hands there is no
  haptics: use visual plus audio feedback (Meta).
- A sound on press, drop and placement, spatialised at the object. Never make
  sound the only cue (XAUR, Meta accessibility).
- A visible ray or cursor whenever far interaction is possible.

## Step 6: Focus, pause and recovery

- When the system menu opens or the headset loses focus, keep rendering, hide
  the hands and ignore input (Meta VRC Input.4).
- Never leave the user stuck: a way back to the menu, respawn for dropped
  objects, a "reset scene" action (VRC Functional.3).
- Do not require simultaneous presses or two-handed actions unless the brief
  needs them, and let people remap or use either hand (Meta accessibility).

## Step 7: Test like a stranger

Before calling an interaction done, describe how a first-time user discovers
it. If the answer is "they read the README", add an affordance (label,
highlight, ghost hand, arrow). Test on the device; simulator input hides most
problems.

## Red flags

- Grabbable objects with no hover feedback
- Small buttons on a far panel, or UI in the 0.5 to 0.8 m band
- Menus attached to the head or the wrist
- Interactions only discoverable from documentation
- Physics objects falling through the floor (missing colliders or thin floors)

## References

- Meta, Hands UI best practices: https://developers.meta.com/horizon/design/hands-ui-best-practices/
- Meta, Typography: https://developers.meta.com/horizon/design/styles_typography/
- Meta, Mixed reality design guidelines: https://developers.meta.com/horizon/design/mr-design-guideline/
- Meta, Accessibility design guidelines: https://developers.meta.com/horizon/design/accessibility/
- Meta, Quest store requirements (VRC Input.4, Input.7, Functional.3, Functional.10, Accessibility.4): https://developers.meta.com/horizon/resources/publish-quest-req/
- Apple, Human Interface Guidelines, Spatial layout: https://developer.apple.com/design/human-interface-guidelines/spatial-layout
- Apple, Human Interface Guidelines, Augmented reality: https://developer.apple.com/design/human-interface-guidelines/augmented-reality
- XR Interaction Toolkit 3.5, Starter Assets: https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-starter-assets.html
- W3C, XR Accessibility User Requirements: https://www.w3.org/TR/xaur/
