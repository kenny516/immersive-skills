---
name: lighting-xr-scenes
description: Use when lighting a VR, AR, mixed reality or WebXR scene, or when a scene looks flat, dark, fake or too costly - baked lightmaps, light probes, Adaptive Probe Volumes, reflection probes, realtime vs mixed lights, shadows, emissive, fog, skybox and environment maps, HDR image-based lighting in three.js, AR light estimation, passthrough lighting, or making placed AR objects match the real room.
---

# Lighting XR scenes

Light is what turns a set of models into a place. On a standalone headset or a
phone it is also one of the biggest costs. The rule from Meta and Unity is the
same: **bake whatever does not move, and light moving things cheaply from the
baked data.** Good materials (`texturing-xr-materials`) only look right under
good light.

## Step 1: Decide what moves

List what changes at runtime:
- **Static:** walls, floor, furniture, terrain, buildings. Bake them.
- **Dynamic:** hands, grabbed objects, characters, doors. Light them from
  probes.
- **Lights that change:** a switch, a day-night cycle, a flashlight. Keep these
  few; Meta notes animated lights are not free.

Meta's guidance for Quest: bake whenever possible, use realtime lights
sparingly, avoid dynamic shadows where you can, and skip effects with a high
fill-rate cost (bloom, motion blur, real-time AO, tone mapping, per-pixel
outlines) on all-in-one headsets.

## Step 2: Bake lightmaps (Unity)

From the Unity 6.7 manual:
1. Use **URP**. The Built-In Render Pipeline is deprecated (supported through
   the 6.7 LTS) and Unity tells new work to use URP.
2. Give static meshes lightmap UVs: tick **Generate Lightmap UVs** in the model
   import settings, or author a clean, non-overlapping second UV set.
3. Mark the objects as **Contribute Global Illumination**. Unity's advice: do
   this only for large, complex objects; small props are better lit by probes.
4. Choose each light's **mode** (Unity 6.7):

   | Mode | What it does | Runtime cost | Use for |
   |---|---|---|---|
   | Baked | Direct and indirect light baked; no realtime shadows on dynamic objects | None | Background and ambient lights |
   | Mixed | Direct light realtime, indirect baked; dynamic objects get realtime shadows | High | A fixed key light (sun, ceiling lamp) whose shadow on hands and props matters |
   | Realtime | Everything at runtime; no indirect light without Enlighten | Highest | Moving, flickering or switchable lights |

   Meta asks for realtime light to be used sparingly on headsets, so start
   with every light Baked and promote one key light to Mixed only if dynamic
   objects need its shadow. Measure before adding more.
5. Open **Window > Rendering > Lighting**, set a lightmap resolution, and bake.
   The **Light Explorer** lists every light in one place.

Keep lightmap resolution as low as still looks clean, and raise it only where
the user stands close.

## Step 3: Light moving objects with probes

**Light probes** store light at points in space; dynamic objects sample the
probes around them (Unity 6.7).
- **Light Probe Groups:** you place probes by hand. Put more where light
  changes (doorways, shadow edges) and fewer in even areas.
- **Adaptive Probe Volumes (APV, URP):** Unity places probes for you and lights
  **per pixel** rather than per object, which looks better on large objects.
  Use rendering layer masks against light leaks through walls. Check the cost
  on your target device before committing; Unity's APV page gives no mobile or
  XR guidance.
- Built-In pipeline only: a **Light Probe Proxy Volume** gives a big dynamic
  object more than one probe sample.

## Step 4: Reflections

Shiny and metal materials need something to reflect, or they look black.
- Place **reflection probes** in each room. In URP an object uses at most
  **two** probes. Unity picks higher **Importance** first, then the smaller
  box.
- Each probe affects pixels inside its box. Use **Blend Distance** to fade
  between probes; outside every box, objects reflect the skybox or the
  environment source set in the Lighting window.
- Matte materials gain little from reflections; you do not need a probe for a
  room of plaster and wood.

## Step 5: WebXR (three.js and React Three Fiber)

- Use **image-based lighting**: an HDR environment map turned into a PMREM with
  `PMREMGenerator` (`fromEquirectangular` or `fromCubemap`), assigned to
  `scene.environment`. `RoomEnvironment` gives a neutral studio light without a
  file. Dispose of the generator when done.
- Keep HDR environment maps as small as you can: no common GPU-compressed
  format covers HDR, so they stay large in memory (Don McCurdy).
- Set colour spaces correctly (`texturing-xr-materials`, Step 1). Changing light
  intensity will not fix a colour space bug (three.js manual).
- With post-processing, add the `OutputPass` so the output colour space is
  applied.
- For static scenes, bake lighting and shadows into textures to save runtime
  work (Meta).

## Step 6: Phone AR and passthrough MR

The virtual object must match the real room, not a studio.

**AR Foundation light estimation** offers flags you can combine:
`AmbientIntensity`, `AmbientColor`, `AmbientSphericalHarmonics`,
`MainLightDirection`, `MainLightIntensity`. Which ones work depends on the
device and provider.

Google's ARCore guidance on making objects look real:
- Cast **shadows** in the direction and length of the main real light; the
  shadow tells the eye where the light comes from.
- Use **ambient spherical harmonics** to shape the object's form.
- Use the **HDR environment cubemap** for reflections on glossy or metal
  objects; matte objects gain little.
- Tint the object to the room's colour; per-frame colour correction helps it
  blend in.
- **Ambient intensity only** is the cheaper mode: fine for objects with baked
  lighting or when precision does not matter.

**Passthrough MR on Quest (Meta):**
- Dim or tint passthrough to suggest the room is lit or darkened, for example a
  virtual flashlight cone in a dimmed room.
- **Animate light changes gradually**; sudden jumps in brightness are
  uncomfortable.
- Passthrough is greyscale on Quest 2 and colour on Quest Pro: check your
  device. In greyscale, colour on virtual objects draws the eye.
- Do not lay a mismatched virtual layer (like a grid) over the whole room;
  users cannot tell which reality to follow.

## Step 7: Use light to guide and to set the mood

- **Light leads the eye.** Lighting an object draws the user to it; pair this
  with colour, spatial sound and placement in front of the user (Meta).
- Highlight things the user can interact with, with a glow or outline (Meta).
- **Fog** adds mood and a sense of depth (Meta).
- **Emissive** materials make screens, signs and lamps read as light sources
  without a real light. Bake them into GI where the engine allows.
- **No harsh brightness changes** between rooms or on teleport (Meta).
- Keep pure white and pure black out of UI and large surfaces: Meta suggests
  backgrounds no brighter than #DADADA and no darker than #1A1A1A. On LCD
  Quests, sRGB levels below about 13 out of 255 blend together, so very dark
  scenes lose detail (Meta colour guide).
- Frame rate first: Meta asks for at least 60 FPS, with 90 FPS ideal for VR.
  See `optimizing-xr-performance` for the real per-device targets.

## Step 8: Check in the headset

- [ ] Static geometry baked; only a few realtime lights
- [ ] Dynamic objects pick up the baked light (probes placed or APV on)
- [ ] Shiny surfaces have a reflection probe nearby; nothing turns black
- [ ] No light leaking through walls
- [ ] Dark areas still show detail on the device
- [ ] AR object has a shadow and matches the room's brightness and colour
- [ ] Frame rate measured on the device after lighting is in

## Common failures

| Symptom | Usual cause |
|---|---|
| Dynamic object looks pasted on, too bright or too dark | No light probes, or probes far from where it moves |
| Metal looks black | No reflection probe and no environment map |
| Blotchy or seamed lightmaps | Overlapping or missing lightmap UVs; resolution too low |
| Light bleeds through walls | Probes on both sides of a thin wall; use rendering layer masks (APV) or move probes |
| AR object floats | No contact shadow; light direction not matched |
| Scene fine in the editor, slow on Quest | Realtime shadows, bloom or post-processing left on |
| Web scene washed out or too dark | Colour space settings, missing OutputPass |

## References

- Unity 6.7 Manual, Lightmapping (baking before runtime): https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/lightmapping
- Unity 6.7 Manual, Light probes: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/light-probes
- Unity 6.7 Manual, Adaptive Probe Volumes in URP: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/lighting/probevolumes
- Unity 6.7 Manual, Reflection probes in URP: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/lighting/reflection-probes/introduction
- Unity AR Foundation 6.1, LightEstimation enum: https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.1/api/UnityEngine.XR.ARFoundation.LightEstimation.html
- Google ARCore, Get the lighting right: https://developers.google.com/ar/develop/lighting-estimation
- three.js docs, PMREMGenerator: https://threejs.org/docs/pages/PMREMGenerator.html
- three.js manual, Color management: https://threejs.org/manual/en/color-management.html
- Don McCurdy, Choosing texture formats for WebGL and WebGPU applications: https://www.donmccurdy.com/2024/02/11/web-texture-formats/
- Meta, Lighting and effects: https://developers.meta.com/horizon/design/lighting-and-effects/
- Meta, Balancing art and performance: https://developers.meta.com/horizon/design/art-and-performance/
- Meta blog, Art direction for all-in-one VR performance: https://developers.meta.com/horizon/blog/art-direction-for-all-in-one-vr-performance/
- Meta, Blend virtual objects with the physical environment: https://developers.meta.com/vr/llmstxt/design/mr-design-passthrough.md
- Unity 6.7 Manual, Choose a light mode: https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/lighting-light-sources/components/configuring/light-modes/choose
- Meta, Color management guide: https://developers.meta.com/horizon/resources/color-management-guide/
- Meta, Color: https://developers.meta.com/horizon/design/styles_color/
- Meta blog, Design in VR: 6 tips to get you started: https://developers.meta.com/horizon/blog/design-in-vr-6-tips-to-get-you-started/
