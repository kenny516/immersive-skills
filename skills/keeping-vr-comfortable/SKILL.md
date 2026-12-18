---
name: keeping-vr-comfortable
description: Use whenever VR or headset MR code moves the camera, the player rig or the world - locomotion, teleport, smooth movement, turning, crouching, vehicles, cutscenes, camera shake, scale changes, fades, seated play - and whenever someone reports motion sickness, eye strain or discomfort, or asks for comfort settings.
---

# Keeping VR comfortable

Discomfort is a bug. The main cause is a mismatch between what the eyes see and
what the inner ear feels, and the main triggers are movement the user did not
cause, acceleration and turning. The numbers below come from Meta's comfort
guidelines and the W3C XR accessibility requirements (see References).

## Non-negotiable rules

1. **Never move or rotate the camera without the user causing it.** No camera
   shake, head bob, forced look-at or scripted camera moves in VR.
2. **Head tracking is always on.** Never freeze the head pose, even while
   loading. Meta's store rules ask for head-tracked graphics within 4 seconds
   of launch, or a loading indicator (VRC Performance.3).
3. **Hold the frame rate** (72 FPS minimum on Quest for interactive apps). See
   `optimizing-xr-performance`.
4. **Real scale and a stable floor.** 1 unit = 1 m. Keep the camera height
   consistent; make crouch or height changes brief.
5. **Brief, infrequent acceleration.** Movement starts and stops quickly at a
   fixed speed rather than easing in and out.

## Locomotion defaults

| Need | Default | Comfort options to offer |
|---|---|---|
| Moving beyond the room | Teleport with a short blink (fade) or warp | Arc length limit, fade duration |
| Free exploration | Smooth move as an option, not the default | Tunneling vignette, fixed speeds, teleport fallback |
| Smooth move speed | Walk about 1.4 m/s, run about 2.8 m/s, fixed steps rather than analogue speed | Slower preset |
| Turning | Snap turn, 30 or 45 degrees | Angles 15, 30, 45, 90, 180; smooth turn as an option |
| Seated play | Supported unless the design truly needs standing | Artificial (snap) turning is required when seated; seated height from the system's player height |
| Vehicles or rides | Avoid, or give a stable cockpit frame | Vignette, slow constant speed |

Expose these as settings, and keep the user's choice between sessions.

In Unity XRI 3.x, the Starter Assets rig ships Teleportation, Snap Turn,
Continuous Turn and Dynamic Move presets. For the vignette, add
`TunnelingVignette.prefab` as a child of the Main Camera and list the
locomotion providers on its controller; tune **Aperture Size** (0 to 1),
**Feathering Effect** and **Ease In/Out Time**.

## Other comfort points

- **Recentre:** give a way to reset the forward direction and height (Meta VRC
  Functional.9, W3C XAUR 4.13 orientation reset).
- **Fades:** short fade to black for scene changes and teleports.
- **Flashes and flicker:** avoid strobing and large bright flashes; they are
  sickness and seizure triggers (XAUR 4.16).
- **Text and UI:** stays in the world, not locked to the head; Meta lists
  head-locked UI as something to avoid (VRC Functional.10). Distances are in
  `designing-xr-interactions`.
- **Turning without the neck:** let people rotate the view with the controller
  (Meta VRC Accessibility.7) so they can play seated or with limited mobility.
- **Session length:** for demos and courses, keep sessions short and plan pauses.

## Review checklist

Before shipping any change that moves the player or camera:
- [ ] The user triggered every camera movement
- [ ] Teleport and snap turn are available; smooth move can be turned off
- [ ] Smooth movement uses fixed speeds and has a vignette
- [ ] No camera shake, head bob or flashing
- [ ] Recentre works; seated play works or the README says why not
- [ ] Frame rate measured at target on the device
- [ ] Tried by at least one person who is not the developer, if possible

If any box is unchecked, say which and why in your report.

## References

- Meta, Locomotion comfort and usability: https://developers.meta.com/horizon/design/locomotion-comfort-usability/
- Meta, Quest store requirements (VRC Performance.3, Functional.9/.10, Accessibility.7): https://developers.meta.com/horizon/resources/publish-quest-req/
- W3C, XR Accessibility User Requirements (XAUR 4.13, 4.16): https://www.w3.org/TR/xaur/
- XR Interaction Toolkit 3.5, Starter Assets and tunneling vignette: https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.5/manual/samples-starter-assets.html#tunneling-vignette
