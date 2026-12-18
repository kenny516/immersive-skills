---
name: texturing-xr-materials
description: Use when making a 3D object or surface in AR, VR or WebXR look good - PBR materials, base color, metallic, roughness or smoothness, normal, occlusion and emissive maps, Substance Painter or other texturing tools, texture resolution, texel density, channel packing, colour space (sRGB vs linear), ASTC, ETC2 or KTX2 compression, Unity URP Lit or three.js MeshStandardMaterial - or when a material looks flat, plastic, too dark, washed out, blurry, noisy or shimmering in the headset.
---

# Texturing XR materials

Most "this looks cheap" problems are material problems, not polygon problems.
A correct physically based (PBR) material looks right under any light; a wrong
one looks like plastic, glows, or goes black. In a headset the user also walks
up to things, so texture resolution and filtering show more than on a monitor.

Read this together with `preparing-3d-assets-for-xr` (export, scale, file size)
and `lighting-xr-scenes` (materials only look as good as the light on them).

## Step 1: Use the metallic-roughness workflow

glTF 2.0 and Unity URP Lit both use **metallic-roughness**. Unity calls the
inverse of roughness **smoothness** (1 = sharp highlight). Stick to one
workflow per project. The maps:

| Map | Holds | Colour space |
|---|---|---|
| Base color (albedo) | Surface colour, no lighting | sRGB |
| Metallic | 0 = not metal, 1 = raw metal | Linear |
| Roughness / smoothness | How blurred reflections are | Linear |
| Normal | Small surface detail | Linear |
| Ambient occlusion (AO) | Contact shadow in crevices | Linear |
| Emissive | Light the surface gives off | sRGB |

Wrong colour space is the most common bug. Metallic, roughness, normal and any
packed texture must be **linear** (in Unity, untick sRGB / Color Texture). Using
sRGB on them gives wrong reflections (Android texture guide). In three.js, set
`.map` and `.emissiveMap` to `SRGBColorSpace`; leave normal and roughness maps
at the default `NoColorSpace`; set `renderer.outputColorSpace =
THREE.SRGBColorSpace`.

## Step 2: Keep values in physical ranges

From Adobe's PBR guide (values are in 8-bit sRGB, 0 to 255):

- **Base color for non-metals:** no darker than **30** (strict: **50**) and no
  brighter than **240**.
- **No light or shadow painted into base color.** The engine adds lighting.
  Micro-occlusion in tiny cracks is the only exception.
- **Raw metal base color:** bright, **180 to 255**, because it holds the metal's
  reflectance colour (gold is yellow, copper orange).
- **Metallic map is mostly black or white.** Raw metal is **235 to 255**.
  Rust, paint, dirt and oxide on metal are **not** metal: paint them black in
  the metallic map. Greys are only for blending at the edge between the two.
- **Non-metal reflectance is fixed** at about 4% (0.04 linear) in this
  workflow; you do not paint it.
- **Roughness carries the story.** Fingerprints, wear, puddles and polish live
  here. A flat roughness value is the main reason a material looks like
  plastic.

## Step 3: Pick resolution by texel density, not by habit

**Texel density** is texture pixels per metre of surface. Keep it about the
same across everything the user sees at the same distance, or some objects
look sharp and their neighbours blurry (Foundry Modo docs).

- Decide one density for the project early, then size each UV island to it.
- Give more density only to what the user holds or inspects up close.
- Do not spend texels the user never sees: a small, distant prop does not need
  a 4096 texture (Android guide).
- Secondary maps can be smaller than base color: a 1024 base color with a 512
  roughness/metallic map is a common split (Android guide). Khronos suggests
  an occlusion-roughness-metallic (ORM) map can be a quarter of the base color
  resolution.

Size limits from the vendors:

| Target | Guidance | Source |
|---|---|---|
| glTF / WebXR | Usually no larger than 2048, power of two | Khronos KTX artist guide |
| Meta Spatial SDK | Limit glTF textures to 1024 x 1024 | Meta art assets |
| Any engine | Power-of-two sizes so mipmaps generate cleanly | Android guide |

Memory, not file size, is the real cost: a 4096 x 4096 texture with mipmaps
takes about 90 MB of GPU memory when it is not GPU-compressed (Don McCurdy).

## Step 4: Pack channels and share materials

- **Channel packing:** put single-channel maps in one texture. Unity URP Lit
  reads smoothness from the **alpha of the metallic map** by default, and can
  take metallic, smoothness and occlusion from one packed texture. glTF uses
  ORM: occlusion in R, roughness in G, metallic in B.
- **Fewer materials, fewer draw calls.** Objects that share a material (and its
  textures) can be batched. Atlases and trim sheets (see
  `building-xr-environments`) let many objects share one material.
- In Unity, every enabled Lit feature (normal map, occlusion, emission, alpha
  clipping) is a shader variant that affects batching. Turn off what a material
  does not use.

## Step 5: Compress for the target

GPU-compressed formats stay small in GPU memory; PNG, JPEG and WebP only shrink
the download.

**Android headsets and phones (Quest, Android AR):**
- **ASTC** first, ETC2 as the fallback (Android guide).
- Unity maps its Compression setting to ASTC block size on Android and iOS:
  Low Quality **8x8**, Normal **6x6**, High **4x4**. Smaller blocks look better
  and cost more memory.
- Arm's advice on Meta's blog: start at **5x5 or 6x6**, use bigger blocks for
  things that stay small on screen.
- Set per-platform overrides (Max Size, Format) in the texture importer rather
  than shrinking source files.

**WebXR (glTF):**
- **KTX2 / Basis Universal** (`KHR_texture_basisu`) stays compressed on the GPU.
- **ETC1S** for base color and emissive (smaller files).
- **UASTC** for normal and ORM maps, which break up under ETC1S (Khronos KTX
  artist guide). Encode them as linear.
- `gltf-transform` does both; see `preparing-3d-assets-for-xr` for commands.

## Step 6: Filtering and mipmaps

- **Mipmaps on** for anything in the 3D world. They cost about 33% more memory
  but stop distant textures shimmering (Android guide, Arm). Skip them only for
  textures always drawn at a fixed distance, like some UI.
- **Bilinear** filtering is the usual balance. Bilinear with **2x anisotropic**
  often beats trilinear; above 2x is expensive, so keep it for floors and other
  surfaces seen at a grazing angle (Android guide).

## Step 7: Normal maps and baking

Detail that does not change the silhouette goes in a normal map baked from a
high-poly model. From the Android guide and Meta:
- Bake with a **cage** (a slightly inflated low-poly copy) to stop ray errors
  and seams.
- Match high and low meshes by name where the baker supports it (Substance
  Painter, Marmoset Toolbag), or explode the mesh before baking normals. Bake
  AO from the unexploded mesh.
- Split UVs on hard edges and hide seams where the user rarely looks.
- After baking, check the silhouette still reads: a normal map cannot fix a
  blocky outline (Meta).
- Normal maps cost a texture read and shader work. On low-end targets, use
  them where they show.

Baking AO into the base color is a mobile shortcut for **unlit or very simple
shaders** only. With a PBR shader, keep AO in its own channel; painted shadows
look wrong once the scene lights move (Adobe).

## Step 8: Transparency

- Prefer opaque. Alpha blending needs sorting and causes overdraw.
- For leaves, fences and hair cut-outs, use alpha clipping, and **alpha to
  coverage** where the engine offers it: it looks better than plain alpha test
  with MSAA (Arm on Meta's blog).
- For hair, Meta suggests textured shells over stacks of alpha cards.

## Step 9: Check in the headset

- [ ] No pure black or pure white base colors outside the ranges above
- [ ] Metal and non-metal are clearly separated in the metallic map
- [ ] Roughness varies; nothing looks like wet plastic unless it should
- [ ] Texel density matches between neighbours at arm's length
- [ ] No shimmering on distant or grazing surfaces (mipmaps, filtering)
- [ ] Colour spaces correct (normal and data maps linear)
- [ ] Textures compressed for the target (ASTC on Quest, KTX2 on the web)
- [ ] Looked at on the device: colours can look more saturated in the headset
      than on a monitor (Meta)

## Common failures

| Symptom | Usual cause |
|---|---|
| Everything looks like plastic | Flat roughness; base color too saturated |
| Too dark or muddy | Base color below 30 sRGB, or lighting painted into it |
| Glows or looks washed out | Base color near 255, or sRGB set on a data map |
| Metal looks grey and dull | Metal base color too dark, or metallic grey instead of white |
| Rusty metal looks chrome | Rust painted as metal in the metallic map |
| Seams on normal-mapped edges | No cage, hard edge without a UV split |
| Distant floor shimmers | Mipmaps off, or no anisotropic filtering |
| Normal map looks blocky on the web | Normal map compressed with ETC1S instead of UASTC |

## References

- Adobe, The PBR Guide part 2: https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2
- Android Developers, Optimize textures: https://developer.android.com/games/optimize/textures
- Unity 6.7 Manual, URP Lit shader: https://docs.unity.com/en-us/engine/6000.7/manual/materials-and-shaders/built-in/shaders-in-universalrp/reference/lit-shader
- Unity 6.7 Manual, texture import settings (Default and platform overrides): https://docs.unity.com/en-us/engine/6000.7/manual/materials-and-shaders/textures/textures-reference/class-texture-importer/type-specific
- three.js manual, Color management: https://threejs.org/manual/en/color-management.html
- Khronos, KTX artist guide: https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXArtistGuide.md
- Don McCurdy, Choosing texture formats for WebGL and WebGPU applications: https://www.donmccurdy.com/2024/02/11/web-texture-formats/
- Foundry Modo docs, Texel density: https://learn.foundry.com/modo/Content/help/pages/uving/texel_density.html
- Meta, Art assets: https://developers.meta.com/horizon/design/art-assets/
- Meta, Balancing art and performance: https://developers.meta.com/horizon/design/art-and-performance/
- Meta blog, Top tips from Arm for VR asset optimization: https://developers.meta.com/horizon/blog/top-tips-from-arm-for-vr-asset-optimization/
- Meta, Color: https://developers.meta.com/horizon/design/styles_color/
