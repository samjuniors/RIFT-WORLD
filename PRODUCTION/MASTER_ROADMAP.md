# RIFT WORLD — Master Vertical Slice Roadmap

**Engine:** Unreal Engine 5.9  
**Production strategy:** PC-first, high-fidelity; Android adaptation later.  
**Status:** Production system established; live project audit is the next gate.  
**Rule:** Existing prototype functionality is the baseline and must be inspected and preserved.

## Production sequence

| Slice | Focus | Core deliverable | Exit gate |
|---|---|---|---|
| S0 | Existing project audit | Verified project baseline and gap map | Project, source, assets, plugins, build and existing two-client evidence inspected; current state documented |
| S1 | Character experience | One production-quality playable character | Character, materials, rig, locomotion, camera, animation transitions and responsiveness integrated and visually validated |
| S2 | Combat experience | Complete playable combat loop | Attacks, abilities, hit validation, reactions, effects, audio and combat feedback integrated and tested |
| S3 | World and environment | Representative polished playable environment | Environment, lighting, materials, props, traversal and atmosphere integrated and performance checked |
| S4 | Enemy and game AI | Complete encounter loop | AI navigation, perception, behaviours, attacks, reactions and encounter logic validated |
| S5 | Multiplayer experience | Stable multi-client gameplay loop | Authority, replication, sessions, match flow, disconnect/reconnect and multi-client tests pass |
| S6 | Game systems | Required player-facing game systems | Approved objectives, progression, inventory/rewards, HUD, menus and settings integrated |
| S7 | Presentation and polish | Cohesive production-quality experience | UI, audio, VFX, cinematics as required, accessibility and performance pass |
| S8 | Release readiness | Reproducible release candidate | Build, regression, multiplayer, profiling, packaging, security and release checklist pass |

## Slice execution policy
- S0 is mandatory before implementation work is assigned to later slices.
- Reorder only when dependencies or verified project state justify it; record the reason.
- Each slice must have a clear player-facing outcome, scope, dependencies, acceptance criteria, test plan and evidence.
- Research existing project content, owned libraries, free assets, Fab and built-in Unreal capabilities before creating replacements.
- Asset/plugin selection must include UE 5.9 compatibility, licence, provenance, quality, dependencies, integration effort and performance.
- No purchases, paid services, paid compute or publishing without explicit approval.
- No ComfyUI.
- Do not start a massive open world before the core character, combat and multiplayer experience is proven.
- Do not treat imported assets or a successful compile alone as slice completion.

## Handoff gates
At the end of each slice: update `CURRENT_SLICE.md`, this roadmap, `ASSET_REGISTER.md`, test evidence and Notion. Commit the completed work. Start the next slice automatically when its dependencies and acceptance criteria are clear; stop only for genuine user decisions or blockers.
