---
name: designing-for-accessibility-in-xr
description: Use when designing, reviewing or shipping any AR, VR or MR experience, to make it usable seated, with one hand, without sound, with low vision or colour blindness, with limited mobility or sensitivity to motion - captions, text size and contrast, input remapping, seated mode, audio cues, comfort options, time limits - or when a store, a client or a course asks about accessibility.
---

# Designing for accessibility in XR

XR asks more of the body than a flat screen: standing, turning, two hands,
good eyesight, hearing spatial sound. Every one of those is a barrier for
someone, and often for the same user on a tired day. The requirements below
come from the W3C XR Accessibility User Requirements (XAUR), Meta's
accessibility guidelines and Meta's store requirements.

## Step 1: Pick the must-haves for this project

For a course project or demo, aim at least for the **baseline**; for a
product, go through the whole list.

**Baseline**
- Playable **seated**, with the view rotatable by controller (snap turn) so
  nobody has to turn their neck or body (Meta VRC Accessibility.7, XAUR 4.2).
- Playable **without audio**: every sound that carries information has a
  visual equivalent (Meta VRC Accessibility.1, XAUR 4.17).
- **No colour-only information**: add shape, icon or label (Meta, XAUR 4.6).
- **Readable text**: 14 px minimum, 18 px or more for body text, contrast
  4.5:1 (3:1 for large text and UI shapes) (Meta typography and accessibility).
- **Comfort options** from `keeping-vr-comfortable`: teleport, snap turn,
  vignette, recentre.

**Product level**
- **One-handed play** and either-hand use; remappable inputs; no required
  simultaneous presses (Meta VRC Accessibility.4, Meta guidelines, XAUR 4.4).
- **Captions** for speech: placed about 1 m away, movable, always visible,
  at least three text sizes, on a background box, around 32 characters per
  line and two lines, with the speaker identified (Meta).
- **Mono audio** option (XAUR 4.18).
- **Brightness and contrast** settings, and colour-blind friendly palettes or
  modes (Meta VRC Accessibility.5 and .6, recommended).
- **No flashing** content that could trigger seizures or sickness (XAUR 4.16).
- **Time limits** can be extended or turned off (XAUR 4.12).
- **Interaction speed:** no task that needs fast reactions unless it is the
  point of the game, and then offer an easier mode (XAUR 4.15).
- **Safe harbour:** a way to pause and leave an overwhelming moment, such as a
  calm menu or a pause that blanks the scene (XAUR 4.11).
- **Reclining or lying down** supported where the design allows (Meta).
- **Larger hit targets:** 48 dp interactive area, 32 dp visual minimum (Meta).

## Step 2: Put it in the plan

Add an "Accessibility" line to `docs/xr-brief.md` with the chosen items, and a
settings menu to the backlog early: most of these are settings, and settings
are cheap if planned and expensive to retrofit.

## Step 3: Check

- [ ] Played start to finish seated, with one hand, sound off
- [ ] Screenshots checked in greyscale: nothing relies on colour alone
- [ ] Text contrast measured (any WCAG contrast checker)
- [ ] Captions on for every line of speech, if there is speech
- [ ] No flashing or strobing sequences
- [ ] Settings persist between sessions

Report which items are done and which are known gaps. An honest list of gaps
in the README is better than a silent one.

## References

- W3C, XR Accessibility User Requirements (XAUR): https://www.w3.org/TR/xaur/
- Meta, Accessibility design guidelines: https://developers.meta.com/horizon/design/accessibility/
- Meta, Typography: https://developers.meta.com/horizon/design/styles_typography/
- Meta, Quest store requirements (Accessibility VRCs): https://developers.meta.com/horizon/resources/publish-quest-req/
