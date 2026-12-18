---
name: building-xr-environments
description: Use when designing or building a whole VR world, room, level or mixed reality scene that should look good and hold together - art direction (realistic vs stylized, low-poly, cel-shaded), mood boards, style guides, blockout or greybox, real-world scale, where to put detail, modular kits, trim sheets and tiling textures, colour palette, landmarks, skybox, and making the place comfortable to move through - or when a scene looks generic, mismatched, empty, cluttered or makes people feel sick.
---

# Building XR environments

An environment that looks good in XR is not the one with the most detail. It
is one with a clear style, consistent rules, detail where people look, and a
frame rate that holds. This skill is the order of work for a whole place. Use
`sourcing-and-creating-xr-assets` for single assets, `texturing-xr-materials`
for materials and `lighting-xr-scenes` for light.

## Step 1: Choose the art direction early

Meta's advice: decide **realistic or stylized** at the start, because it drives
every later choice.
- **Stylized** lowers the technical pressure and keeps you out of the uncanny
  valley. It does not have to mean cartoony. Styles Meta names: low-poly,
  voxels, cel-shading, watercolour, abstract.
- **Realistic** is the other side of that trade: it puts the pressure back
  on materials, lighting and texture memory, which a standalone headset has
  little of.
- Meta's order for deciding a feature or a look: is it essential to the
  experience, are the resources there to do it well, then choose the style.

For a short course project, a stylized look with a small palette is almost
always the safer choice.

## Step 2: Write a short style guide

Meta's preproduction stages: **vision board** (Milanote, PureRef, Photoshop or
Pinterest), **concept art** (show scale and several angles), **visual target**
(one near-final piece that sets the bar), **style guide**, then a **vertical
slice** tested on the device.

A one-page style guide for a small project, using Meta's sections:
- **Palette and PBR rules:** a small set of main colours, material value ranges
  (`texturing-xr-materials`), roughness character (worn, clean, wet).
- **Scale:** 1 unit = 1 metre; door, table and eye heights for the project.
- **Lighting:** time of day, key light direction, mood, what is baked.
- **UI and text legibility** (`designing-xr-interactions`).
- **Asset budgets:** triangles, texture sizes, compression, LOD rules.
- **Accessibility** and **passthrough** rules if they apply.
- **Testing:** what is checked on the device and how often.

## Step 3: Block out in the headset

- Build the space from simple boxes at **real-world size** before any detail.
  Real scale makes people feel grounded (Meta, Design in VR).
- Walk it in the headset. Check heights, distances, how far things are to
  reach, sight lines.
- Lay out by the **cone of focus**: important content in front of the user,
  less important to the sides, little behind (Meta). The rest can be rich for
  people who explore.
- Fix layout problems now; they cost much more after art is in.

## Step 4: Build with reusable parts

Reuse is how small teams make large places that hold together.
- **Modular kits:** a few pieces (wall, corner, door frame, floor tile) that
  snap together. Give every piece the same pivot point (for example the front
  lower corner), make sizes multiples of the smallest piece, and test the joins
  from several angles; clipping usually means an inconsistent pivot (Roblox
  environment art guide).
- **Trim sheets:** one texture that tiles in one direction, with rows of
  details (mouldings, panels, pipes, edges). Many objects map their UVs to it,
  so a whole building shares one material. Keep object-specific details off a
  trim sheet; they repeat and stand out (Roblox).
- **Tiling textures** for floors, walls and terrain: no visible seam, details
  spread evenly. One big rock or flower patch makes the repetition obvious.
  Break repetition with decals or variation (Roblox).
- **Consistent texel density** across the kit (`texturing-xr-materials`).
- Shared materials also cut draw calls (`optimizing-xr-performance`).

## Step 5: Put detail where people look

- Concentrate detail in the play area and on the things the user touches;
  keep the background simple (Meta art direction).
- Bake detail into normal maps; check the silhouette still reads (Meta).
- Distinct props become noticeable when they repeat; vary the ones that are
  seen often (Roblox).
- Dense foliage is overdraw: keep it static, lower-poly, or block it off from
  the play area (Meta). Alpha-card trees are costly on all-in-one headsets.
- Plan streaming or level splits for large open worlds (Meta).

## Step 6: Light and colour the place

Use `lighting-xr-scenes`. For the whole environment:
- Light leads the eye: light the path and the goal; keep the rest calmer
  (Meta).
- Keep one palette; mixed-style downloads clash most in colour.
- Avoid pure white and pure black on big surfaces and UI (Meta suggests
  #DADADA and #1A1A1A as limits). Colours can look more saturated in the
  headset than on a monitor.
- Fog adds mood and a sense of depth (Meta).

## Step 7: Make it comfortable to move through

The environment itself affects motion sickness (Meta, locomotion in virtual
environments):
- **Open spaces** reduce optic flow. Busy textures on nearby walls increase it.
- Simplify textures around **stairs and elevators**; prefer gentle slopes over
  stairs and keep movement on flat ground where possible.
- Lay out paths so people mostly move **forward**; avoid spiral staircases and
  tight turns.
- **Check ceiling heights and overhead obstacles** for tall and short users:
  a fixed-height player capsule can block tall users under low ceilings, or
  stop short users passing under things they could physically clear.
- Build a small test level with slopes, door sizes, step heights, ceilings,
  ledges and ladders, and walk it.
Pair this with `keeping-vr-comfortable` for locomotion settings.

## Step 8: Mixed reality scenes

When the real room is the environment (Meta MR guidance):
- Use scene understanding so virtual objects sit on real walls and tables.
- Do not overlay a different reality on the whole room; separate virtual and
  real along natural borders, or mark the transition clearly.
- Change passthrough brightness or style gradually.
- See `lighting-xr-scenes`, Step 6, for matching light and shadow.

## Step 9: Review on the device

- [ ] Style guide written and followed; one palette
- [ ] Blockout walked in the headset at real scale before detailing
- [ ] Modular pieces snap cleanly; one trim sheet or atlas per kit
- [ ] Detail concentrated where the user looks; background simple
- [ ] No obvious texture repetition in the play area
- [ ] Comfortable to walk through (open paths, no spiral stairs)
- [ ] Frame rate measured on the device with all art and light in

## Common failures

| Symptom | Usual cause |
|---|---|
| Looks like a mix of asset packs | No style guide; different palettes and roughness |
| Feels empty or flat | Flat lighting, one roughness value everywhere, nothing lit to guide the eye |
| Feels cluttered and slow | Detail everywhere, not where users look; too many unique materials |
| Floor or wall pattern repeats visibly | Tiling texture with a standout feature; no decals or variation |
| Gaps or z-fighting between modules | Inconsistent pivots or sizes |
| People feel sick walking a corridor | Narrow space, busy wall textures, stairs, frequent turns |

## References

- Meta, Art direction for immersive experiences: https://developers.meta.com/horizon/design/art-direction/
- Meta, Art preproduction: https://developers.meta.com/horizon/design/art-preproduction/
- Meta, Balancing art and performance: https://developers.meta.com/horizon/design/art-and-performance/
- Meta blog, Art direction for all-in-one VR performance: https://developers.meta.com/horizon/blog/art-direction-for-all-in-one-vr-performance/
- Meta blog, Design in VR: 6 tips to get you started: https://developers.meta.com/horizon/blog/design-in-vr-6-tips-to-get-you-started/
- Meta, Lighting and effects: https://developers.meta.com/horizon/design/lighting-and-effects/
- Meta, Color: https://developers.meta.com/horizon/design/styles_color/
- Meta, Locomotion in virtual environments: https://developers.meta.com/vr/llmstxt/design/locomotion-virtual-environments.md
- Meta, Blend virtual objects with the physical environment: https://developers.meta.com/vr/llmstxt/design/mr-design-passthrough.md
- Roblox Creator Hub, Develop polished assets (environmental art): https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets
- Foundry Modo docs, Texel density: https://learn.foundry.com/modo/Content/help/pages/uving/texel_density.html
