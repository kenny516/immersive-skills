# Changelog

All notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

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
