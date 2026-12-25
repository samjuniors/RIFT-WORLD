# RIFT WORLD — Roadmap

**Status:** Proposed; milestone dates and budgets intentionally unset.

## M0 — Pre-production
- [ ] Market and competitor research.
- [ ] Finalize core gameplay hypothesis and target player.
- [ ] Evaluate Godot vs Unity with a comparable prototype.
- [ ] Evaluate multiplayer backend and authoritative simulation approach.
- [ ] Define Android device/performance test matrix.
- [ ] Establish art direction and asset licensing rules.
- [ ] Create risk register and initial cost model.

**Exit gate:** documented decisions backed by prototype evidence; no full production commitment.

## Proposed — One-fight prototype before M1 (not yet accepted)
**Goal:** find out whether one fight is fun before building anything else.

- [ ] One hero, one boss, one graybox arena, 2-3 minute fight, offline.
- [ ] Movement, camera, dodge, one attack chain and one ability.
- [ ] **Rift Shift (signature mechanic idea):** the player flips the arena between its fantasy and future state. The layout stays the same; hazards, cover, boss weakness and the hero's weapon mode change. One arena and one hero give two ways to fight.
- [ ] Design for touch from day one. Tune the fight in the PC editor; Android stays the release target.
- [ ] Package a blank project to a real Android phone first, then package the fight every week.

**Exit gate:** at least 3 of 5 outside testers replay the fight without being asked. If not, change the combat, not the graphics.

**Order after the gate (proposed):** more solo bosses, then two-player co-op, then real-time team arenas. This tests demand before paying for servers.

**Until the gate:** no further orchestrator, agent-framework or AI-asset-tool work unless it unblocks this fight.

## M1 — Combat prototype
- [ ] Third-person controller and camera.
- [ ] Movement, jump, dodge and basic attack.
- [ ] One ability kit.
- [ ] One graybox arena.
- [ ] Basic enemy AI for solo iteration.
- [ ] Touch controls and settings.
- [ ] Android profiling on representative devices.

**Exit gate:** movement, camera and combat are enjoyable and stable in repeated playtests.

## M2 — Multiplayer proof
- [ ] Two or more real players in a match.
- [ ] Server-authoritative combat and scoring.
- [ ] Network interpolation/prediction as required.
- [ ] Match/session lifecycle.
- [ ] Disconnect and reconnect handling.
- [ ] Latency and abuse tests.

**Exit gate:** repeatable match completion and validated outcomes under realistic network conditions.

## M3 — Vertical slice
- [ ] Polished character and arena.
- [ ] Complete match loop and onboarding.
- [ ] UI, audio, VFX and feedback.
- [ ] Matchmaking and results.
- [ ] Analytics and crash reporting.
- [ ] Performance and device compatibility pass.

**Exit gate:** external testers can understand, complete and want to replay matches.

## M4 — World foundation
- [ ] Social hub prototype.
- [ ] Region streaming/loading prototype.
- [ ] First exploration activities.
- [ ] Cooperative activity prototype.
- [ ] Persistent progression and cosmetic inventory.

**Exit gate:** world activities add retention without compromising core competitive experience.

## M5 — Closed beta and launch readiness
- [ ] Security, privacy and platform compliance review.
- [ ] Load, latency and reliability testing.
- [ ] Monetization and refund testing.
- [ ] Support, moderation and incident procedures.
- [ ] Store assets and launch plan.
- [ ] Cost and live-operations readiness.

**Exit gate:** release criteria met and operational costs understood.

## Scope guardrails
Do not begin full open-world production before M1/M2 evidence. Do not add large character rosters, multiple regions or expensive content pipelines before the vertical slice proves the core loop. All dates and budgets require a separate estimate and approval.
