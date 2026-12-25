# RIFT WORLD — Technical Architecture (Pre-production)

**Status:** Pre-production architecture. Unreal Engine 5.9 is the selected initial engine; renderer and device support remain benchmark-gated.

## Principles
- Android performance and touch controls are first-class requirements.
- Keep gameplay systems modular and testable.
- Competitive state and outcomes must be server-authoritative.
- Separate client presentation from trusted game rules.
- Build observability, crash reporting and profiling into prototypes.
- Prefer proven tools and small operational footprint.
- No paid infrastructure or asset purchases without explicit approval.

## Unreal Engine 5.9 validation gates
Unreal Engine 5.9 is the selected development baseline, not a claim that Android compatibility or performance has been proven. Before production-scale investment, benchmark Mobile Forward and Mobile Deferred with the same representative scene and target devices. Record build size, frame time, memory, sustained thermal behaviour, touch input, animation/VFX cost, multiplayer integration, toolchain requirements and development cost.

No renderer or minimum Android device tier is locked until physical-device evidence exists. Revisit the engine choice if the benchmark shows unacceptable device coverage, performance, licensing or maintenance cost. Preserve source assets and modular gameplay boundaries to reduce migration cost; no engine migration is currently planned.

## Candidate multiplayer/backend evaluation
Evaluate Nakama and alternatives against authoritative match execution or integration with a dedicated game server; matchmaking and session lifecycle; reconnection and presence; persistence and account integration; regional hosting and latency; operational complexity, scaling and cost; abuse prevention, telemetry and moderation support.

A backend service is not automatically an authoritative real-time game simulation. Confirm exactly where movement, hit validation, abilities and scoring execute.

## Logical components
### Android game client
Input and accessibility; camera and character presentation; animation, VFX, audio and UI; local prediction/interpolation as appropriate; network client; non-authoritative cosmetic and presentation state.

### Trusted match runtime
Match rules and state; movement/combat validation; ability cooldown and resource validation; objective and score calculation; match completion and result signing/persistence.

### Platform services
Identity and authentication; matchmaking/session allocation; player profile and progression; rankings and leaderboards; telemetry and crash analytics; content/configuration delivery.

## Security model
Never trust client-supplied damage, currency, inventory ownership, cooldown completion, score or match outcome. Validate requests, rate-limit sensitive operations, protect credentials, minimize personal data and plan for abuse reporting and moderation before public launch.

## Delivery pipeline
GitHub source control and pull requests; automated formatting/static checks where applicable; unit and integration tests for deterministic game rules; headless/server tests where supported; Android debug builds on relevant changes; device matrix testing before release; build artifacts and test evidence attached to releases; secrets stored only in approved secret management and never committed.

## Architecture decision records
Record decisions in docs/DECISIONS.md and keep Notion aligned. Any engine/backend selection must include benchmark evidence, cost assumptions and rollback/migration implications.
