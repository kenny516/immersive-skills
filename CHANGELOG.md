# Changelog

All notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.2.0] - 2026-12-18

### Added

- `texturing-xr-materials`: PBR value ranges, texel density, channel packing, colour
  space, ASTC and KTX2 choices, filtering, baking and transparency.
- `lighting-xr-scenes`: light modes, lightmaps, light probes and Adaptive Probe Volumes,
  reflection probes, WebXR image-based lighting, AR light estimation and passthrough.
- `sourcing-and-creating-xr-assets`: choosing to model, buy, download, scan or generate,
  licences of common libraries, a modelling pipeline and AI output checks.
- `building-xr-environments`: art direction, style guide, blockout at real scale,
  modular kits, trim sheets, detail placement and comfortable layouts.
- `scripts/build-references.py`, which rebuilds `docs/REFERENCES.md` from the skills.

### Changed

- The router, README and `preparing-3d-assets-for-xr` point to the new skills.
- `docs/REFERENCES.md` lists the new sources and four new open points.

## [0.1.0] - 2026-12-18

### Added

- 15 skills covering the whole XR project: framing, stack choice, Unity VR, Unity AR,
  WebXR, Godot and Unreal, 3D assets, interactions, VR comfort, accessibility,
  performance, testing without a headset, tool integrations and delivery.
- A router skill, `using-immersive-skills`, that points Claude to the right skill.
- A SessionStart hook that recognises Unity XR, WebXR and Godot XR projects and stays
  silent everywhere else.
- `docs/REFERENCES.md` with every source the skills rely on, and the points still open.
- `scripts/check-skills.py` and a GitHub Actions workflow that checks every skill.
