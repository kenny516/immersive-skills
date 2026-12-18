---
name: optimizing-xr-performance
description: Use when an AR, VR or WebXR app drops frames, stutters, overheats or drains the battery, before a demo or submission, when adding heavy content (big scenes, many objects, shadows, post-processing, particles, transparency), or when someone asks "is it fast enough" for Meta Quest, a phone or the browser. Covers frame budgets, Unity URP settings for standalone headsets, profiling tools and the WebXR performance workflow.
---

# Optimizing XR performance

In a headset, a missed frame is felt, not just seen. Performance is a
requirement measured on the target device, not a polish step. Numbers below
come from Meta's and Unity's documentation (see References).

## Step 1: Know the budget

| Refresh rate | Frame budget | Note |
|---|---|---|
| 72 Hz | 13.7 ms | Minimum for interactive Quest apps (Meta) |
| 90 Hz | 11.1 ms | |
| 60 Hz | 16.6 ms | Acceptable on Quest for media apps only; phone AR updates at 60/s (Apple) |

Meta's internally recommended scene ranges for Unity apps:

| Device | Draw calls (comfortable / possible / upper) | Triangles |
|---|---|---|
| Quest 2, Quest Pro | 80-200 / 200-300 / 400-600 | 750k to 1M |
| Quest 3, Quest 3S | 200-300 / 400-600 / 700-1000 | 1.3M to 1.8M |

These are starting points: the real limit depends on shaders, overdraw and
CPU work. Measure.

## Step 2: Measure on the device first

Never optimise blind. Profile a build on the headset or phone:
- **Unity:** Profiler (attached to the device build), Frame Debugger (draw
  calls and batching), Scene view overdraw mode.
- **Quest:** OVR Metrics Tool / Performance HUD for FPS, CPU and GPU levels,
  GPU time; RenderDoc for a frame capture.
- **WebXR on Quest:** Performance HUD, then Chrome tracing through
  `chrome://inspect` (see `setting-up-webxr`).

Decide whether you are **CPU bound** or **GPU bound** before changing anything:
- WebXR test (Meta): temporarily skip rendering; if frame time stays high, the
  CPU (scripts, physics) is the problem. Then set the framebuffer scale very
  low (three.js `renderer.xr.setFramebufferScaleFactor(0.01)` before entering
  the session): if frame time drops a lot, you are fill-rate bound.
- In Unity, compare main thread vs render thread vs GPU time in the Profiler.

## Step 3: Unity URP settings for standalone headsets

From Unity's "Optimize for untethered XR devices in URP" (Unity 6.x):
- **Vulkan** graphics API, **OpenXR**, stereo rendering **multiview**
  (single pass instanced).
- Turn on **foveated rendering** where the device supports it.
- Rendering path **Forward** or **Forward+**.
- Post-processing: only on-tile post-processing (Unity 6.3+); otherwise turn
  post-processing off.
- **MSAA 2x** is a good balance.
- Turn **off**: depth priming, Opaque Texture, Depth Texture, SSAO, HDR.
- Avoid geometry shaders and the GPU Resident Drawer on these devices.
- Use resolution scaling, and Adaptive Performance (Unity 6.6+) when you need
  dynamic adjustment.
- Consider **Application SpaceWarp** on Quest to render at half rate; test for
  artefacts on fast motion.
- Meta Quest build profile option: URP per-object light limit 1.

## Step 4: Content fixes, in order of payoff

1. **Draw calls:** merge static meshes that share a material, use GPU
   instancing for repeated objects, cut the number of materials (texture
   atlases), mark static objects static for batching.
2. **Lighting:** bake lightmaps and light probes; keep about one real-time
   directional light; real-time shadows are expensive, fake or bake them.
3. **Overdraw:** limit transparent and additive surfaces, big particles and
   full-screen effects; draw opaque objects front to back.
4. **Geometry:** LODs for anything seen at a distance; budgets in
   `preparing-3d-assets-for-xr`.
5. **Textures:** compressed formats (ASTC or ETC on Android/Quest, KTX2/Basis
   on the web), power-of-two sizes, mipmaps on.
6. **CPU:** avoid per-frame work you can cache; update expensive
   systems on a subset of frames; keep physics simple.
7. **Last resort:** lower the eye buffer resolution (Meta suggests a WebXR
   framebuffer scale of 0.8 to 0.9 at most), or lower the refresh rate where
   the content allows. Meta's store recommends keeping render scale at 85% or
   more (VRC Performance.4, recommended).

## Step 5: WebXR specifics (Meta's workflow)

- KTX2/Basis textures, physically based materials only where they matter,
  about one directional or point light, baked lighting.
- Merge meshes, instance repeated ones, add LODs.
- Fixed foveated rendering when the browser offers it.
- Keep JavaScript work per frame small (Meta flags tasks over 2 ms in traces).
- WebXR Layers for text or video panels that must stay sharp.

## Step 6: Report

State the device, refresh rate, average and worst frame time, the bottleneck
(CPU or GPU) and what you changed with before and after numbers. If you could
not measure on the device, say so plainly: editor FPS says nothing about a
headset.

## References

- Meta, Unity performance targets and tools: https://developers.meta.com/horizon/documentation/unity/unity-perf/
- Meta, WebXR performance best practices: https://developers.meta.com/horizon/documentation/web/webxr-perf-bp/
- Meta, WebXR performance workflow: https://developers.meta.com/horizon/documentation/web/webxr-perf-workflow/
- Meta, Quest store requirements (VRC Performance.1, .3, .4): https://developers.meta.com/horizon/resources/publish-quest-req/
- Unity 6.7 Manual, Optimize for untethered XR devices in URP: https://docs.unity.com/en-us/engine/6000.7/manual/xr/graphics/untethered-device-optimization
- Unity 6.7 Manual, Meta Quest build profile settings: https://docs.unity3d.com/Manual/xr-meta-quest-build-profile-settings.html
- Apple, Human Interface Guidelines, Augmented reality: https://developer.apple.com/design/human-interface-guidelines/augmented-reality
