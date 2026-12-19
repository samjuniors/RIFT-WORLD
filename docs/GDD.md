# RIFT WORLD — Game Design Document

**Version:** 1.0 · **Status:** Initial design baseline · **Working title:** RIFT WORLD

## 1. Vision
RIFT WORLD is an original multiplayer fantasy-action universe combining open-world exploration, magical combat, futuristic technology, cooperative activities and competitive arena battles.

Players explore a world transformed by mysterious dimensional energy, develop their characters, cooperate in activities and compete in skill-based battles.

**Design pillars**
1. Explore a visually distinctive world and discover secrets.
2. Master responsive third-person movement and combat.
3. Compete in readable, skill-based arena matches.
4. Cooperate in missions and world activities.
5. Progress through fair unlocks and cosmetic customization.

## 2. Platform, audience and business
- Primary platform: Android.
- Future platforms: PC and potentially consoles, subject to feasibility.
- Business goal: commercial game.
- Initial market: not yet decided.
- Monetization hypothesis: free-to-play with optional cosmetics and seasonal cosmetic content.
- Competitive purchases must not grant gameplay power.

## 3. Visual direction and camera
Stylized cinematic 3D, guided by the user-provided reference image: expressive characters, dramatic lighting, colorful energy effects, readable silhouettes and rich but controlled environments. Avoid photorealistic scope in early production.

Third-person follow camera positioned behind and slightly above the player. Requirements: adjustable horizontal and vertical rotation; camera collision and obstruction handling; tunable follow distance and smoothing; optional exploration zoom and combat target lock; sensitivity and accessibility settings; validation on touch controls and small screens.

## 4. Universe and narrative
Provisional premise: ancient energy structures once connected the world. A mysterious fracture created dimensional gateways called Rifts, altering landscapes and awakening forgotten forces. Players are Riftbound, individuals able to interact with Rift energy. The central mystery concerns the cause of the fracture and what exists beyond the Rifts.

Narrative should unfold through exploration, environmental storytelling and memorable characters without interrupting multiplayer flow.

## 5. World design
Long-term vision: a large connected world divided into distinct regions, supported by streaming/loading boundaries rather than requiring one seamless world at launch.

Provisional regions (names and scope not locked): The Origin — introductory settlement and social hub; Emberlands — volcanic landscapes and ancient ruins; Verdant Reach — forests, creatures and hidden settlements; Frostveil — frozen mountains and abandoned technology; Astral Divide — floating islands and unstable Rift energy.

Activities may include exploration, environmental puzzles, collectibles, cooperative challenges, NPC interactions, world events and arena entrances.

## 6. Characters and combat
Provisional archetypes: Vanguard (close-range and defense); Arcanist (ranged magic and area control); Striker (mobility and precision); Warden (protection and team support). Archetypes are hypotheses, not locked classes. Test distinct playstyles and counterplay before expanding the roster.

Core mechanics: movement, running, jumping, dodging, basic and weapon attacks, special abilities, defensive actions, cooldowns and targeting. Abilities must be readable, counterable and balanced. Competitive outcomes must be server validated.

## 7. Multiplayer
Initial competitive hypothesis: small team-based arena battles, with 3v3 as a candidate format. Validate team size, duration, objective and match cadence through prototypes and player tests.

Future modes may include solo competition, cooperative missions, world events, ranked seasons and tournaments.

Requirements: server-authoritative movement/combat decisions appropriate to the chosen netcode; server-validated damage, scoring and results; matchmaking and session lifecycle; reconnection and graceful disconnect handling; latency compensation appropriate to combat design; abuse detection, rate limits and anti-cheat foundations; account and progression synchronization.

## 8. Progression and economy
Candidate progression: character/account experience, cosmetic unlocks, achievements, exploration discoveries and seasonal rewards. Avoid pay-to-win. Avoid monetization patterns that undermine player trust. Final economy requires player research, platform-policy review and cost modelling.

## 9. MVP and vertical slice
**First playable prototype:** one playable character; one test arena/environment; third-person camera and responsive movement; jumping, dodging and basic attacks; a small set of readable abilities; basic enemy AI for offline iteration; Android test build and performance profiling.

**Multiplayer vertical slice:** small team arena match; server-authoritative combat and scoring; session/matchmaking flow; reconnection and latency handling; basic identity and match results.

Do not build the full open world before the combat and multiplayer loop is validated.

## 10. Reference games and differentiation
Honor of Kings is a quality reference only, not the target game format. Study it for responsive mobile controls, combat readability, hero/ability clarity, animation and visual-effects polish, competitive balance, team coordination, HUD clarity, matchmaking and progression.

RIFT WORLD remains an original third-person fantasy–sci-fi action game centered on exploration and action combat, with multiplayer arenas and cooperative activities. It is not being redesigned as a 5v5 MOBA. Do not copy Honor of Kings characters, maps, art, UI, lore, names or other protected creative expression. Build original systems and identity.

## 11. Quality and success measures
Measure crash-free sessions, frame-time stability, input responsiveness, match completion, matchmaking time, latency, reconnect success, repeat play, player satisfaction, progression integrity and cost per active player. Establish numerical targets after selecting devices, backend and test cohort.

## 12. Open questions
Engine; backend; hosting; match format; control layout; device tiers; region scale; narrative details; art/animation pipeline; asset licensing; launch geography; monetization; name clearance; accessibility and privacy requirements.
