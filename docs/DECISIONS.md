# RIFT WORLD — Decision Log

Record material product and technical decisions here. Keep this log synchronized with the Notion project hub.

## Accepted direction (initial creative baseline)
- Android-first commercial multiplayer action game.
- Stylized cinematic 3D.
- Unreal Engine 5.9 selected for initial development; Android renderer and minimum device targets remain benchmark-gated.
- Third-person follow camera.
- Fantasy + futuristic universe.
- Weapons, magic and special powers.
- Long-term connected regions plus separate competitive arenas.
- Competitive and cooperative modes.
- No pay-to-win.
- Prototype combat and multiplayer before full open-world production.

## DEC-001 — Unreal Engine 5.9 development baseline
- **Status:** Accepted as the initial development baseline; platform validation remains open.
- **Date:** 2026-12-25
- **Context:** The project requires high-quality PC presentation with scalable Android delivery.
- **Options considered:** Unreal Engine 5.9; earlier Godot/Unity research is historical and no longer the active engine-selection task.
- **Decision:** Use Unreal Engine 5.9, C++ for core runtime systems, Blueprints for orchestration/tuning, and Python only for editor/DCC/pipeline automation.
- **Evidence:** Founder has Unreal Engine 5.9 available. No comparable Android renderer/device benchmark has passed yet; Mobile Forward vs Mobile Deferred and minimum device tier remain open.
- **Cost assumptions:** No new paid engine, cloud GPU, plugin, asset or hosting commitment is approved by this decision.
- **Consequences and risks:** Higher tooling and asset-pipeline complexity; Android performance and hardware coverage must be proven before scaling production.
- **Rollback / migration:** Revisit if representative device tests fail the agreed performance/coverage gates or licensing/maintenance costs become unacceptable. Preserve source assets and keep gameplay systems modular to reduce migration cost. No migration is currently approved.
- **Review trigger:** Completion of the first repeatable Android benchmark and device matrix.

## Proposed, not yet decided
- Working title RIFT WORLD; no trademark/domain clearance performed.
- Multiplayer/backend choice (Nakama vs alternatives).
- 3v3 as initial competitive format.
- Character archetypes and region names in the GDD.
- Monetization details and launch geography.
- Minimum Android device specifications.

## Decision template
### DEC-XXX — Title
- **Status:** Proposed / Accepted / Rejected / Superseded
- **Date:**
- **Context:**
- **Options considered:**
- **Decision:**
- **Evidence:**
- **Consequences and risks:**
- **Review trigger:**
