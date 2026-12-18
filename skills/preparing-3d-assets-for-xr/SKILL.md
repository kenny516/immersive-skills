---
name: preparing-3d-assets-for-xr
description: Use when creating, exporting, importing, converting or optimising 3D models for AR, VR or WebXR - Blender, Maya or other DCC tools, glTF/GLB, FBX, units and scale, pivots and orientation, polycount, LOD, textures and PBR materials, Draco, meshopt or KTX2/Basis compression, gltf-transform, glTFast, drei useGLTF - or when a model shows up huge, tiny, rotated, black, untextured or slow.
---

# Preparing 3D assets for XR

In XR a model is seen at real size, from up close, in stereo, at 72 to 90
frames per second on a mobile GPU. An asset that looks fine in a desktop viewer
can be 100 times too big, face the wrong way or ruin the frame rate. This skill
is the pipeline from the modelling tool to the engine. For where assets come
from, see `sourcing-and-creating-xr-assets`; for how their materials should
look, see `texturing-xr-materials`.

## Step 1: Pick the exchange format

| Target | Preferred format | Why |
|---|---|---|
| WebXR (three.js, R3F, A-Frame, Babylon) | **GLB** (binary glTF 2.0) | Open Khronos standard, one file, PBR materials, compression extensions |
| Unity | **FBX** (built-in importer) or **GLB** with glTFast | FBX for rigs and animation in the classic pipeline; glTF when the same asset also goes to the web, or for runtime loading |
| Godot | glTF 2.0 | Same open format as the web; check Godot's import docs for your version |
| Phone AR quick look or commerce | GLB, following Khronos 3D Commerce guidelines | Predictable size and look across viewers |

glTF 2.0 facts that matter: right-handed coordinates, **+Y up**, the front of
an asset faces **+Z**, units in **metres**, angles in radians.

## Step 2: Model to real-world rules

From the Khronos 3D Commerce real-time asset guidelines and Unity's model
preparation page:
- **1 unit = 1 metre.** Model at real size. Unity's physics and lighting expect
  it.
- **Pivot / origin at the bottom centre** of the object, so it sits on the
  floor or a table when placed.
- **Front facing +Z** in glTF (the exporter converts axes; check the result).
- **Apply transforms** (scale and rotation) before export, so the object's
  scale is 1.
- **Triangles only at the end:** NURBS, subdivision surfaces and splines must
  be converted to polygons.
- **Bake deformers** (and complex constraints) into the animation before
  exporting FBX.
- **Clean names:** lower case letters, digits, `_` and `-`.

## Step 3: Budgets

| Item | Starting point | Source |
|---|---|---|
| Single product or prop for web/AR | 100,000 triangles at most, ideally under 5 MB per file | Khronos 3D Commerce |
| Whole scene on Quest 2 / Pro | 750k to 1M triangles, 80 to 200 draw calls comfortable | Meta, Unity perf guide |
| Whole scene on Quest 3 / 3S | 1.3M to 1.8M triangles, 200 to 300 draw calls comfortable | Meta, Unity perf guide |
| Textures | Power of two, 1K or 2K (normal maps up to 2K), PBR metallic-roughness | Khronos 3D Commerce |
| UVs | Inside 0 to 1, no overlap (needed for lightmaps and baking) | Khronos 3D Commerce |

Meta calls its numbers internally recommended ranges: measure the real scene
(see `optimizing-xr-performance`). Use LOD groups for anything seen both near
and far, merge static meshes that share a material, and use one material per
object where you can.

## Step 4: Export and import

**Unity, FBX:**
- Default import scale factors: `.fbx`, `.max`, `.jas` 0.01; `.3ds` 0.1;
  `.blend`, `.mb`, `.ma`, `.dae` 1. If a model arrives 100 times too big or
  small, fix the export units or use **Convert Units** in the import settings,
  rather than scaling the GameObject.
- Do not use **Embed Media**: keep textures in the project (a `Textures`
  folder), embedding slows import and bloats the project.
- After import: check scale against a 1 m cube, check normals and materials,
  set up colliders, mark static objects static.

**Unity, glTF/GLB:** install **glTFast** (`com.unity.cloud.gltfast`, 6.x):
editor and runtime import; editor export is experimental. Compressed files need
the matching decoder package: Draco (`com.unity.cloud.draco`), KTX/Basis
(`com.unity.cloud.ktx`), meshopt (`com.unity.meshopt.decompress`).

**Blender:** export glTF 2.0 as GLB with transforms applied. Check the
exporter's options in the Blender manual for your version; they were not
verified here.

## Step 5: Optimise for the web with gltf-transform

```bash
npm install --global @gltf-transform/cli
gltf-transform inspect model.glb               # sizes, draw calls, textures
gltf-transform optimize model.glb model-opt.glb --compress draco --texture-compress webp
```

Other useful commands: `meshopt` (geometry and animation compression),
`uastc` and `etc1s` (KTX2 textures; UASTC for quality, ETC1S for size),
`resize`, `simplify`. Run `gltf-transform help <command>` for options. Keep the
original file; compression is a build step.

Meta recommends KTX2/Basis textures for WebXR performance. KTX2 stays
compressed in GPU memory, while WebP or JPEG only shrink the download and are
decoded to full size.

## Step 6: Load compressed models in the browser

React Three Fiber with drei: `useGLTF(path, useDraco = true, useMeshOpt =
true, extendLoader)`. Draco decoders load from Google's CDN by default; self
host them with `useGLTF.setDecoderPath('/draco/')` when the app must work
offline. `useGLTF.preload(path)` starts loading early. For KTX2:

```tsx
import { useGLTF } from '@react-three/drei'
import { useThree } from '@react-three/fiber'
import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js'

const ktx2 = new KTX2Loader().setTranscoderPath('/basis/')

export function Model() {
  const gl = useThree((s) => s.gl)
  const { scene } = useGLTF('/model-opt.glb', true, true, (loader) => {
    loader.setKTX2Loader(ktx2.detectSupport(gl))
  })
  return <primitive object={scene} />
}
```

Copy the Basis transcoder files (`three/examples/jsm/libs/basis/`) to
`public/basis/` so the transcoder path resolves.

## Step 7: Check before you call it done

- [ ] Placed next to a 1 m reference cube, the size is right
- [ ] Sits on the floor (pivot at the bottom centre), faces the user
- [ ] Materials look right under the scene's lights; no black or pink
- [ ] Triangle count and file size within the budget above
- [ ] Textures power of two and compressed for the target
- [ ] Licence of every downloaded asset noted in the README (source, author,
      licence)

## Common failures

| Symptom | Usual cause |
|---|---|
| Model 100 times too big or small | Exporter units vs importer scale factor; fix units or Convert Units |
| Lying on its back or facing away | Axis conversion at export; apply rotation in the modelling tool |
| Black or missing textures | Textures embedded or not copied, wrong relative paths, or KTX2 without a transcoder |
| "No DRACOLoader instance provided" | Draco-compressed GLB loaded without a Draco decoder |
| Floats above the table | Pivot not at the bottom of the object |
| Slow in the headset | Too many triangles, materials or uncompressed 4K textures |

## References

- Khronos, glTF 2.0 specification: https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html
- Khronos, 3D Commerce Real-time Asset Creation Guidelines 1.0: https://registry.khronos.org/3DCommerce/AssetCreation/
- Unity 6.7 Manual, Prepare your model files for export: https://docs.unity3d.com/Manual/models-preparing.html
- Unity glTFast 6.0: https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.0/manual/index.html
- glTF Transform CLI: https://gltf-transform.dev/cli
- drei, useGLTF: https://drei.docs.pmnd.rs/loaders/gltf-use-gltf
- Meta, Unity performance targets (triangles, draw calls): https://developers.meta.com/horizon/documentation/unity/unity-perf/
- Meta, WebXR performance best practices: https://developers.meta.com/horizon/documentation/web/webxr-perf-bp/
