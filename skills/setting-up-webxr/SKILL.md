---
name: setting-up-webxr
description: Use when building or fixing a browser-based VR or AR experience with WebXR (React Three Fiber with @react-three/xr, three.js, A-Frame), including HTTPS for headsets, opening a dev server on a Meta Quest, the Enter VR or Enter AR button, emulation on desktop and deployment to a static host like Vercel.
---

# Setting up WebXR

Goal: a page that shows a 3D scene on desktop, has an Enter VR (or Enter AR)
button, and opens in the Quest browser from a URL, before any feature work.

## Step 0: Check what exists

Read `package.json`. Note React, `@react-three/fiber`, `@react-three/xr`,
`three`, `aframe` versions and the bundler. Check peer dependency ranges on npm
before upgrading anything (React Three Fiber majors track React majors).

## Step 1: Pick the flavour

- **React / TypeScript developer:** React Three Fiber + `@react-three/xr` (v6 API
  with `createXRStore`). Add `@react-three/drei` for helpers.
- **Plain JavaScript or full control:** three.js with `renderer.xr`.
- **Fast declarative prototype:** A-Frame.

## Step 2: Minimal scene

React Three Fiber (Vite + React + TypeScript):

```tsx
import { Canvas } from '@react-three/fiber'
import { XR, createXRStore } from '@react-three/xr'

const store = createXRStore()

export default function App() {
  return (
    <>
      <button onClick={() => store.enterVR()}>Enter VR</button>
      <button onClick={() => store.enterAR()}>Enter AR</button>
      <Canvas>
        <XR store={store}>
          <ambientLight />
          <mesh position={[0, 1.5, -1]}>
            <boxGeometry args={[0.2, 0.2, 0.2]} />
            <meshStandardMaterial color="orange" />
          </mesh>
        </XR>
      </Canvas>
    </>
  )
}
```

`enterVR()` and `enterAR()` return a promise that resolves to the session, or
`undefined` when the mode is not supported: use that to hide the button that
cannot work. Positions are in meters; y = 1.5 is about eye height for a
standing user.

What the WebXR spec requires, whatever the library:
- An immersive session (`immersive-vr`, or `immersive-ar` from the AR module)
  can only be requested from a user action such as a button click.
- Put features the app cannot run without in `requiredFeatures` and nice-to-have
  ones (hand tracking, hit test, anchors) in `optionalFeatures`, so the session
  still starts on devices that lack them.
- Pick the reference space on purpose: `local-floor` for standing VR with the
  floor at y = 0, `bounded-floor` for room-scale, `local` for seated or AR.

three.js equivalent: set `renderer.xr.enabled = true`, add the button from
`three/addons/webxr/VRButton.js` (or `ARButton.js`), and drive the loop with
`renderer.setAnimationLoop(render)` instead of `requestAnimationFrame`.

## Step 3: HTTPS and getting it onto the headset

WebXR only runs in a secure context: `https://` or `http://localhost`.

Options, simplest first:
1. **USB + port forwarding (Meta's documented way):** with the Quest in
   developer mode and connected, run `adb devices` (headset listed as
   `device`), then `adb reverse tcp:5173 tcp:5173` (your dev server port) and
   open `localhost:5173` in the Quest browser. Debug the page from Chrome on the
   computer at `chrome://inspect/#devices`.
2. **HTTPS on the LAN:** add `@vitejs/plugin-basic-ssl` to the Vite config, run
   `vite --host`, open `https://<computer-ip>:5173` and accept the self-signed
   certificate once.
3. **Deploy a preview:** push to a static host with HTTPS (Vercel, Netlify,
   GitHub Pages) and open the preview URL.

Never tell the user WebXR "doesn't work" before checking the URL is secure.

## Step 4: Emulation on desktop

- `@react-three/xr` emulates a device with IWER (default `"metaQuest3"`) when
  WebXR is missing and the page runs on localhost, or when you press
  Ctrl/Cmd + Alt/Option + E. Turn it off with `createXRStore({ emulate: false })`.
  Disable the older Immersive Web Emulator extension when using it, the two
  conflict.
- For other stacks, Meta's **Immersive Web Emulator** browser extension emulates
  a headset and controllers.

See `testing-xr-without-a-headset` for limits of emulation.

## Step 5: Smoke test checklist

- [ ] Scene renders on desktop
- [ ] Enter VR works in the emulator
- [ ] Page opens over a secure URL in the Quest browser and enters VR
- [ ] Controllers or hands are visible and point
- [ ] Frame rate holds in the headset (see `optimizing-xr-performance`)
- [ ] For AR: Enter AR shows passthrough or the camera, and content sits at a
      believable height

## Common failures

| Symptom | Usual cause |
|---|---|
| No Enter VR button or `navigator.xr` undefined | Page not served over HTTPS or localhost, or browser without WebXR |
| Enter AR does nothing on iPhone | Safari on iOS does not support WebXR (caniuse, Dec 2026); use a native or Unity AR Foundation path for iPhone |
| Scene appears at floor level or behind the user | Content placed without considering the reference space origin (floor at y = 0) |
| Jerky in headset, fine on desktop | Too many draw calls, lights or shadows, uncompressed textures; see `optimizing-xr-performance` and `preparing-3d-assets-for-xr` |
| Works locally, blank on the host | Wrong base path for assets, or models loaded over http |

## Browser support (check again before promising)

caniuse, December 2026: Chrome on Android has partial support, Firefox has it
off by default, and Safari on iOS does not support WebXR. The Meta Quest
browser is the main WebXR target (Meta documents WebXR development for it).
Check Apple Vision Pro separately before targeting it.

## References

- W3C, WebXR Device API: https://www.w3.org/TR/webxr/
- caniuse, WebXR Device API: https://caniuse.com/webxr
- pmndrs/xr, XR store (createXRStore, enterVR, emulate): https://pmndrs.github.io/xr/docs/tutorials/store
- pmndrs/xr, Development setup (basic-ssl, --host, emulator): https://pmndrs.github.io/xr/docs/getting-started/development-setup
- Meta, Browser remote debugging (adb reverse, chrome://inspect): https://developers.meta.com/horizon/documentation/web/browser-remote-debugging/
