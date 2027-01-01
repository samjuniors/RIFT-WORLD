# RIFT WORLD

**Working title · PC-first vertical slice · Unreal Engine 5.9**

RIFT WORLD is a proposed stylized, cinematic third-person multiplayer fantasy-action game combining exploration, magical combat, futuristic technology, cooperative activities and competitive arena battles.

> Easy to understand. Difficult to master. Beautiful to explore. Exciting to compete.

## Current direction
- **PC-first development** using Unreal Engine 5.9 as the high-fidelity quality benchmark.
- Build a polished, playable vertical slice before expanding production scope.
- Stylized cinematic 3D, third-person camera and fantasy + futuristic setting.
- Weapons, magic and special abilities, with competitive/cooperative multiplayer as the longer-term direction.
- Android remains a later adaptation target; do not divert current work into Android SDK/device setup until the PC vertical slice is validated and the founder reopens that milestone.
- Skill-based progression; no pay-to-win.

## Build strategy
Do not begin with a massive open world. First inspect and preserve the existing project and reported two-client prototype. Complete the S0 baseline audit, then build and validate a focused PC vertical slice covering character presentation, locomotion, camera, combat and a representative encounter. Expand world scale and multiplayer scope only after the core experience is fun, technically sound and supported by test evidence.

## Project documents
- [Game Design Document](docs/GDD.md)
- [Technical Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Decision Log](docs/DECISIONS.md)

## Status
The production direction is Unreal Engine 5.9, PC-first vertical slice. The repository is currently establishing the production workflow. The authoritative local project, existing playable systems, two-client test state and baseline build must be verified during S0 before new gameplay work is scoped. Android adaptation, networking backend/hosting, final match format and final brand name remain future decisions where not yet evidenced.

## Source of truth
Notion is the product/design/decision/roadmap source of truth. This repository is the implementation and technical source of truth. Link implementation changes to documented requirements and record test/build evidence.

## Guardrails
- Server-authoritative competitive outcomes.
- Never trust clients for damage, score or match results.
- No pay-to-win.
- Profile performance on real Android devices early.
- No paid infrastructure, asset purchases or publishing without explicit approval.
- Validate licenses and provenance for all third-party and generated assets.
