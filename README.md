# RIFT WORLD

**Working title · Android-first · Pre-production**

RIFT WORLD is a proposed stylized, cinematic third-person multiplayer fantasy-action game combining exploration, magical combat, futuristic technology, cooperative activities and competitive arena battles.

> Easy to understand. Difficult to master. Beautiful to explore. Exciting to compete.

## Current direction
- Android first
- Stylized cinematic 3D
- Third-person follow camera
- Fantasy + futuristic setting
- Weapons, magic and special abilities
- Long-term connected world with separate competitive arenas
- Competitive and cooperative multiplayer
- Skill-based progression; no pay-to-win

## Build strategy
Do not begin with a massive open world. Prove the character controller, camera, combat and multiplayer loop in a small prototype first. Expand to a social hub and streamed regions only after the core experience is fun and technically sound.

## Project documents
- [Game Design Document](docs/GDD.md)
- [Technical Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Decision Log](docs/DECISIONS.md)

## Status
Pre-production. Engine, networking backend, hosting, exact match format, device targets and final brand name are not yet selected.

## Source of truth
Notion is the product/design/decision/roadmap source of truth. This repository is the implementation and technical source of truth. Link implementation changes to documented requirements and record test/build evidence.

## Guardrails
- Server-authoritative competitive outcomes.
- Never trust clients for damage, score or match results.
- No pay-to-win.
- Profile performance on real Android devices early.
- No paid infrastructure, asset purchases or publishing without explicit approval.
- Validate licenses and provenance for all third-party and generated assets.
