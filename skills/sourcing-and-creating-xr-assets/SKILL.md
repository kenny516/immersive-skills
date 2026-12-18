---
name: sourcing-and-creating-xr-assets
description: Use when an AR, VR or WebXR project needs 3D models, textures, HDRIs or props and someone has to decide whether to model them, buy them, download free ones, scan them or generate them with AI - Blender or other modelling tools, Substance or other texturing tools, Unity Asset Store, Fab, Sketchfab, Poly Haven, ambientCG, Kenney, TurboSquid, licences (CC0, CC BY, Standard, Editorial), photogrammetry or AI text-to-3D - or when downloaded assets clash in style, break the budget or have unclear rights.
---

# Sourcing and creating XR assets

A small team, or a student with two weeks, cannot model everything. The work is
to choose, for each asset, the cheapest way to get something that fits the
style, fits the frame budget and is legal to ship. This skill covers that
choice. `preparing-3d-assets-for-xr` covers export and import, and
`texturing-xr-materials` covers making materials look right.

## Step 1: List the assets and rank them

Before downloading anything, write the asset list from the brief
(`framing-an-xr-experience`). For each asset note:
- **Role:** hero (the user holds it, inspects it, or it defines the place),
  supporting (seen often, not inspected), background (seen from afar).
- **Closest view distance** and whether the user can pick it up.
- **Budget:** triangle share and texture size (see Step 5).

Meta's advice on where to spend: put money and effort into high-impact assets
(the hero character, the main environment, the signature UI); free assets are
fine for background props. Concentrate detail where the user looks and do not
over-detail the background.

## Step 2: Pick a way to get each asset

| Way | Good for | Watch out for |
|---|---|---|
| **Free CC0 libraries** | Textures, HDRIs, props, low-poly kits | Popular packs are everywhere; style may not match |
| **Asset stores** (Unity Asset Store, Fab, Sketchfab, TurboSquid, Adobe Substance 3D Assets) | Complete environments, characters, rigs | Licence terms, triangle counts made for PC, overused looks |
| **Model it yourself** (Blender or another modelling tool) | Hero props, anything unique to the story | Time; needs UVs and baking skills |
| **Kitbash and modular kits** | Rooms, buildings, streets | Consistent pivots and texel density (see `building-xr-environments`) |
| **AI text- or image-to-3D** | Quick placeholders, concept checks | Meta warns of unoptimised geometry; needs clean-up, often new UVs |
| **Hire an artist** (ArtStation, Upwork, per Meta) | Hero assets on a budget | Agree on format, budget and licence in writing |

Meta's sourcing page also lists OpenGameArt and points out that heavily used
store assets make a project look generic; change materials or colours to make
them yours.

## Step 3: Check the licence before it enters the project

Record source, author, licence and link for every asset in the README (see
`delivering-an-xr-project`). Check whether the licence allows modification and
redistribution, and whether the asset shows a trademark (Meta).

| Source | Licence (as stated on its own page) | Attribution |
|---|---|---|
| Poly Haven (HDRIs, textures, models) | CC0, commercial use allowed | Not required. Logos and renders on the site are not CC0 |
| ambientCG (textures, HDRIs) | CC0 1.0, commercial use allowed | Not required; a suggested credit line is offered |
| Kenney (game asset packs) | CC0, commercial use allowed | Not required; do not use the Kenney logo |
| Sketchfab Store, Standard licence | Paid, royalty-free; modifications allowed | Credit required where other providers are credited; no use promoting alcohol, tobacco, gambling or weapons |
| Sketchfab, Editorial licence | No commercial or promotional use | Credit required |
| Sketchfab free downloads | Each model shows its own licence on its page | Read it there before downloading |

Creative Commons terms you will meet (Creative Commons' own summary): **BY**
means you must credit the creator; **SA** means adapted versions must use the
same or a compatible licence; **NC** means non-commercial use only; **ND**
means no modified versions, which rules out restyling or optimising the asset.
A school project you later show in a portfolio or sell is worth checking
against NC.

Licences change. Re-read the source's licence page when you download, and do
not scrape a site that does not allow it (Poly Haven asks for permission).

## Step 4: Make your own assets well

The pipeline that holds up in XR:
1. **Reference and style first.** Use the style guide from
   `building-xr-environments`. Meta suggests vision boards (Milanote, PureRef,
   Photoshop, Pinterest) and concept art drawn from several angles.
2. **Block out** at real scale (1 unit = 1 metre) and check it in the headset
   early, before detailing.
3. **Low-poly game mesh** with a clean silhouette. Remove tiny triangles
   (Arm counts 1 to 10 pixels on screen as wasted) and keep triangles close to
   equilateral.
4. **High-poly detail** only if it will be baked into a normal map.
5. **UVs:** straight islands where possible, seams where they are hidden,
   splits on hard edges, consistent texel density, a second UV set or
   Generate Lightmap UVs for baked lighting.
6. **Bake** normal and AO maps with a cage (Substance Painter or Marmoset
   Toolbag are named in the Android guide).
7. **Texture** in a PBR painter (Meta names Substance Painter), following
   the value ranges in `texturing-xr-materials`.
8. **LODs** for anything seen both near and far (Arm, Meta).
9. **Export** as described in `preparing-3d-assets-for-xr`.

Blender's own manual could not be read for this skill (the site blocks
automated readers). For Blender's bake and glTF export options, check the
manual for the installed version.

## Step 5: Fit downloaded assets to the project

Downloaded assets are rarely made for a mobile headset. Before using one:
- Check triangle count, material count and texture sizes against the
  per-device budgets in `optimizing-xr-performance`.
- Reduce: decimate or use the supplied LODs, merge materials, resize textures
  to your texel density, compress (ASTC or KTX2).
- Restyle: shift colour palettes and roughness so it matches the rest of the
  scene. Mixed styles are the clearest sign of a kitbashed project.
- Fix scale, pivot and orientation (see `preparing-3d-assets-for-xr`).

## Step 6: AI-generated assets

Treat AI output as a draft:
- Meta warns of unoptimised geometry; check triangle count and topology.
- Expect to redo UVs and often the textures.
- Check the generator's own terms for commercial use and ownership before you
  ship; they differ by tool and were not checked for this skill.
- Say in the README which assets were generated.

## Step 7: Check before you commit an asset

- [ ] Licence recorded (source, author, licence, link)
- [ ] Fits the style guide and the palette
- [ ] Within its triangle and texture budget, with LODs if needed
- [ ] Real-world scale, pivot at the bottom, faces the user
- [ ] Materials follow the PBR ranges; textures compressed for the target
- [ ] Seen in the headset next to its neighbours

## References

- Meta, Sourcing art assets: https://developers.meta.com/horizon/design/art-sourcing-assets/
- Meta, Art preproduction: https://developers.meta.com/horizon/design/art-preproduction/
- Meta, Art direction for immersive experiences: https://developers.meta.com/horizon/design/art-direction/
- Meta, Art assets: https://developers.meta.com/horizon/design/art-assets/
- Meta blog, Top tips from Arm for VR asset optimization: https://developers.meta.com/horizon/blog/top-tips-from-arm-for-vr-asset-optimization/
- Android Developers, Optimize textures: https://developer.android.com/games/optimize/textures
- Poly Haven, License: https://polyhaven.com/license
- ambientCG, License: https://docs.ambientcg.com/license
- Kenney, Support (licence): https://kenney.nl/support
- Sketchfab, Licenses: https://sketchfab.com/licenses
- Fab: https://www.fab.com/
- Creative Commons, About CC licenses: https://creativecommons.org/share-your-work/cclicenses/
