# Claude Code Game Studios — RIFT Integration Assessment

**Status:** Selective adoption candidate; no upstream framework code has been copied or installed.
**Updated:** 2026-12-23
**Upstream:** https://github.com/Donchitos/Claude-Code-Game-Studios
**Audited snapshot:** `abc0de79d6ceb0b5d7aa693945849b3937afbe6a` (release 1.3.0, 2026-11-09); re-audit before adoption.
**Target:** https://github.com/samjuniors/RIFT-WORLD
**Engine direction:** Unreal Engine 5.9; Android-first.

## Executive decision

Use Claude Code Game Studios (CCGS) as a **Claude-native specialist-agent and skills source**, not as RIFT's product authority or cross-provider orchestrator. Adopt only the parts that survive a local source, permission, dependency and Unreal-workflow audit.

RIFT's engine direction is Unreal Engine 5.9. Earlier Godot recommendations in this assessment are superseded. The Unreal route advertised by upstream is a candidate integration, not proof that CCGS can deliver a production-ready Android game. Validate its actual files, scripts and hooks before enabling it.

### System boundaries

- **Notion:** product vision, GDD, decisions, roadmap, approval policy and durable production status.
- **RIFT-WORLD repository:** Unreal project, source code, assets, provenance, technical docs, test/build evidence and PRs.
- **RIFT orchestrator:** provider-neutral task IDs, dependencies, approvals, evidence, branch/PR references and handoffs.
- **CCGS-derived layer:** Claude Code specialist agents, skills, hooks and workflow prompts, selected and adapted for Unreal Engine 5.9.
- **Claude Code:** primary implementation provider when available; not assumed to be the only provider.
- **Codex:** additional implementation, debugging and independent review provider when available.
- **Antigravity:** visual inspection, editor/gameplay QA and isolated implementation/review tasks when available.
- **ChatGPT:** game/studio direction, architecture, research, task decomposition, review and coordination. It is not assumed to be a live in-repo agent without a verified adapter.

Do not create two independent task databases or approval authorities. CCGS agents consume a RIFT task packet and return evidence to the RIFT orchestrator.

## Upstream repository audit — evidence and limits

The upstream repository was inspected at the pinned snapshot above. The GitHub repository metadata identifies the project licence as MIT, and the snapshot contains the MIT licence file. The snapshot's latest commit is release 1.3.0 (2026-11-09).

- The README now presents a browser-first `/prototype` workflow; studio mode contains the agents, team pipelines and design-document ladder. Do not mistake the browser-first happy path for a ready-made Unreal production pipeline.
- The pinned tree contains an Unreal specialist agent, Unreal-specific agent briefs, Unreal engine-reference documentation, and Unreal specialist test fixtures for Blueprint, GAS, replication and UMG. This establishes that an Unreal-oriented route exists in the repository snapshot, not that it has passed a RIFT UE 5.9 project build.
- The README lists Python 3 and Bash as prerequisites for configuration/hooks. On Windows it expects Bash from Git for Windows; verify the actual Git Bash path and hook behavior on the target PC.
- The README says the engine route is built but has not been tested like the browser prototype workflow. Treat Unreal support as unvalidated until a real UE 5.9 task completes with compile, editor and Android evidence.
- The repository contains a large specialist roster and skills/hooks, but those counts and framework checks are not evidence that generated 3D assets, animations, VFX, audio or complete game levels are production-ready.
- The README describes permission modes and write approvals. RIFT must still inspect each hook, script, permission rule and shell command rather than inherit upstream trust assumptions.

Pinning this snapshot makes the assessment reproducible. Re-check the upstream default branch and compare against this SHA before copying or executing any upstream content. The MIT licence applies only to material actually covered by that repository's licence; it does not grant rights to third-party packages, models, assets, plugins, APIs, generated content or other repositories referenced by CCGS.

**Licence boundary:** the upstream MIT licence covers only material actually covered by that repository's licence. It does not grant rights to third-party packages, models, assets, plugins, APIs, generated content or other repositories referenced by CCGS. Audit each separately.

## Fit for RIFT WORLD

| Capability | Fit | RIFT treatment |
|---|---|---|
| Game director, designer, producer and QA roles | High | Adapt role briefs to RIFT GDD, Android constraints and current milestone. |
| Unreal Engine specialist guidance | Potentially high | Inspect actual upstream Unreal route; pin and test against UE 5.9 before adoption. |
| C++ gameplay engineering | High | Use for isolated Unreal modules and tests; require compile/build evidence. |
| Blueprint and editor workflows | High | Keep designer-facing logic in Blueprints; use editor automation only through reviewed scripts. |
| Blender/technical art and asset QA | High | Adopt workflow/checklist patterns; use Blender and dedicated asset tools for actual creation. |
| Multiplayer engineering | High | Adapt to authoritative server design, replication, latency, reconnect and exploit resistance. |
| Hooks and permissions | Conditional | Audit every hook, shell command, file-write path and network operation before enabling. |
| Browser-game workflows | Low | Do not allow browser-game templates to redirect the Android 3D production target. |

## Unreal Engine 5.9 integration boundaries

### Core implementation standards

- **C++:** movement, camera, combat/damage, replication, ability framework, performance-sensitive systems and stable module interfaces.
- **Blueprints:** encounter setup, interactions, configuration, designer iteration, UI event wiring and content assembly. Avoid duplicating authoritative combat/network rules in multiple places.
- **Python:** editor-only automation, Blender scripts, import validation, batch asset processing and build/pipeline helpers. Python is not packaged gameplay code.
- **Animation:** Animation Blueprints, Control Rig, IK Rig/Retargeter and reviewed animation assets.
- **VFX:** Niagara systems with explicit mobile budgets and readability requirements.
- **UI/audio:** UMG and Unreal audio/MetaSounds workflows; validate on target Android devices.
- **Mobile rendering:** benchmark Mobile Forward and Mobile Deferred using the same representative RIFT scene. Do not assume Lumen/Nanite desktop rendering or the Android Desktop Renderer is the shipping baseline.

Suggested module boundaries are provisional: RIFTCore, RIFTCharacters, RIFTCombat, RIFTAbilities, RIFTOnline, RIFTWorld, RIFTUI and RIFTTools. Create modules only when implementation needs justify them.

### CCGS agent specialisation

Adapt role instructions rather than blindly copying the upstream roster:

1. **Game Director / Producer:** protects approved scope, milestone and decision register.
2. **Gameplay Designer:** produces mechanics, encounter and progression briefs with acceptance criteria.
3. **Unreal C++ Engineer:** owns scoped C++ changes and automation tests.
4. **Blueprint Engineer:** owns designer-facing logic and content wiring.
5. **Technical Artist:** owns asset budgets, import standards, materials, LODs and visual consistency.
6. **Character/Animation Specialist:** owns rig, retarget, locomotion and combat animation review.
7. **Environment Artist / Level Designer:** owns traversal, modular environment recipes, sightlines and mobile budgets.
8. **VFX Artist:** owns Niagara effect prototypes, readability and overdraw budgets.
9. **Audio Designer:** owns licensed/original sound and music briefs, mix and loop validation.
10. **Multiplayer Engineer:** owns authority, replication, sessions, reconnect and latency tests.
11. **QA / Performance Engineer:** owns device matrix, frame-time, memory, thermal and regression evidence.
12. **Security / Release Engineer:** owns dependency/provenance review, packaging and release gates.

Provider assignments are dynamic. A task may be executed by Claude Code, Codex, Antigravity or a human depending on availability and task fit.

## Provider-neutral task contract

Every task packet should include:

- repository and canonical path;
- base commit and dedicated branch/worktree;
- RIFT task ID, owner/provider and dependencies;
- approved scope and explicit out-of-scope work;
- allowed file paths and commands;
- acceptance criteria and required test/build evidence;
- asset/licence/provenance requirements where relevant;
- approval category for spending, publishing, destructive or scope-changing actions;
- required handoff fields: commit, changed files, test/build evidence, blockers, risks and next action.

Agents must not share a mutable worktree or concurrently edit the same files. One integration owner reconciles branches, resolves conflicts and runs the final build/tests. An independent reviewer reports findings and does not silently rewrite the implementation.

## Permissions and safety

Use explicit risk tiers:

- **Read-only:** inspect files, logs, docs and source; no approval needed.
- **Scoped local edits:** permitted only inside the task worktree and allowed paths.
- **Build/test:** allowed when commands and resource use are bounded; no publishing.
- **External/network changes:** require task-specific permission when they create or modify external resources.
- **Paid actions:** subscriptions, paid APIs, cloud GPUs, marketplace purchases and metered services require explicit approval.
- **Destructive actions:** deleting files/branches, resetting databases, force-pushing, changing shared settings or removing resources require explicit approval.
- **Release/publishing:** requires a human approval record and verified release evidence.

Review CCGS hooks and deny rules before enabling. Never assume a third-party agent framework inherits RIFT's approval policy automatically.

## Adoption plan

### Phase 0 — audit only

1. Pin an upstream CCGS commit and retain its licence and provenance.
2. Inspect install/setup scripts, hook registration, permissions, deny rules, shell commands, network access, update checks and write behavior.
3. Verify Python, Git Bash and Claude Code compatibility on the connected Windows PC.
4. Run upstream tests in an isolated clone/worktree.
5. Inspect the Unreal-specific route for actual UE 5.9 commands, file templates, module conventions and Android assumptions.
6. Produce a file-by-file adoption list; do not copy the full repository.

### Phase 1 — minimal specialist layer

1. Bring across only the approved generic agents and skills.
2. Replace Godot-specific instructions with UE 5.9 C++/Blueprint/Python standards.
3. Add RIFT-specific GDD, art bible, Android constraints and task contract.
4. Route task status and approvals through RIFT's orchestrator.
5. Keep external actions and paid tools disabled by default.

### Phase 2 — prove on a small prototype

Validate the workflow on one small task: a third-person character movement/camera change in an Unreal test project. Require a clean branch, compile/test evidence, editor screenshot or capture, reviewer findings and handoff. Only then expand to combat, assets and multiplayer.

## Acceptance gates

CCGS-derived integration is not considered adopted until:

- upstream commit and licence are recorded;
- install scripts and hooks have been reviewed;
- Windows prerequisites are verified;
- CCGS tests pass in isolation;
- no Godot assumptions remain in the active Unreal task templates;
- agents can create a scoped branch/worktree and return a complete handoff;
- approvals cannot be bypassed by agent prompts or hooks;
- one Unreal 5.9 task completes with compile/test and visual evidence;
- no paid or external side effects occur without approval.

## Open risks

- The actual CCGS Unreal route may need significant adaptation; advertised support is not evidence of UE 5.9 Android readiness.
- A large agent roster can create token/tool overhead without improving output. Start with a small active set and expand only when task throughput improves.
- Hooks and generated shell commands can execute outside intended paths unless constrained and reviewed.
- Third-party skills, MCP servers, plugins, model weights and generated assets have independent licence/security obligations.
- RIFT's orchestrator is currently a local deterministic task/evidence core, not a fully autonomous multi-provider execution system. Provider adapters and safe execution bridges remain future work.

## Source references

- CCGS upstream: https://github.com/Donchitos/Claude-Code-Game-Studios
- Unreal Engine 5.9 release notes: https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes
- Mobile games: https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-creating-mobile-games
- Mobile rendering: https://dev.epicgames.com/documentation/unreal-engine/mobile-rendering-and-shading-modes-for-unreal-engine
- Android device profiles/scalability: https://dev.epicgames.com/documentation/unreal-engine/customizing-device-profiles-and-scalability-in-unreal-engine-projects-for-android
- Unreal editor scripting: https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python
- Unreal Android SDK setup: https://dev.epicgames.com/documentation/unreal-engine/automated-android-sdk-ndk-and-jdk-setup-in-unreal-engine
