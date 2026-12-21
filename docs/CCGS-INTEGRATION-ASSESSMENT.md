# Claude Code Game Studios — RIFT Integration Assessment

**Status:** Proposed integration; no framework code has been copied or installed yet.  
**Date:** 2026-12-21  
**Upstream:** https://github.com/Donchitos/Claude-Code-Game-Studios  
**Target:** https://github.com/samjuniors/RIFT-WORLD

## Executive decision

Adopt Claude Code Game Studios (CCGS) as the **Claude-native specialist studio layer**, selectively and after a local compatibility/security audit. Do not replace RIFT's product documentation or its provider-neutral orchestration direction, and do not blindly copy the entire upstream repository.

Recommended division of responsibility:

- **Notion:** product vision, GDD, decisions, roadmap and approvals.
- **RIFT-WORLD Git repository:** game implementation, asset provenance, technical docs and test evidence.
- **CCGS-derived layer:** Claude Code agents, skills, hooks, workflows and engine-specific guidance.
- **RIFT orchestrator:** provider-neutral task ledger, dependencies, approvals, evidence, cross-agent handoffs and future Claude/Antigravity/Codex adapters.
- **GPT:** studio-level planning, review and coordination in the ChatGPT workflow; it is not assumed to be a live in-repo agent until a supported integration exists.
- **Antigravity:** separate implementation/review provider, connected through explicit task packets and Git branches/PRs rather than assumed native CCGS support.
- **Godot:** current recommended prototype candidate, not yet a locked engine decision.

## Upstream repository audit

Repository metadata checked on 2026-12-21:

- Public repository: Donchitos/Claude-Code-Game-Studios.
- Default branch: `main`.
- Declared license: MIT; the checked-in LICENSE grants broad reuse/modification/distribution rights subject to retaining the copyright and license notice. It is provided without warranty.
- Repository description advertises 49 coordinated agents, 75 workflow skills and a studio coordination system.
- The checked-in `CLAUDE.md` describes a 49-subagent studio and includes Godot specialist roles for general Godot, GDScript, C#, GDExtension and shaders.
- The root contains agent, skill, hook, engine, production, design, configuration and test areas.
- `project.yaml` is the framework configuration source; Python 3 is required for configuration resolution.
- The README's Windows prerequisites include Bash via Git for Windows. It warns that hooks skip themselves when Bash is unavailable.
- The README describes the framework as user-driven collaboration with explicit write approvals. This is safer by default but must be reconciled with RIFT's desired high-autonomy workflow through explicit risk tiers and approval gates.
- The README says the engine routes (Godot, Unity, Unreal) are implemented and pass framework checks, but explicitly says they have not received the same practical validation as the browser-game workflow. Godot suitability for RIFT must therefore be proven in our own prototype.
- The README's demonstrated end-to-end path is a browser-game prototype. It does not establish that the framework can generate production-ready 3D characters, textures, rigging, terrain, music or voice assets by itself.

**Important:** MIT licensing applies to the upstream framework code. It does not grant rights to third-party assets, models, packages, APIs or generated content used by workflows. Audit each dependency and asset separately.

## Fit for RIFT WORLD

| Area | Fit | Proposed treatment |
|---|---|---|
| Game design, creative direction, production and QA agents | High | Adopt selected roles and tailor their instructions to RIFT's GDD and mobile-first scope. |
| Godot specialists | High potential | Adopt after validating current Godot version, GDScript conventions, headless import/parse checks and Android export. |
| Art direction, technical art, level design, asset audit/spec | High | Adopt as workflow/quality roles; these agents specify and validate assets but do not replace actual 3D creation tools. |
| Audio director and sound designer | Medium-high | Adopt briefs, implementation guidance and review checklists; connect separate licensed audio-generation/editing tools only after evaluation. |
| Multiplayer/network programming | High | Adapt around server-authoritative combat, latency, reconnect and security requirements in RIFT architecture. |
| Hooks and permissions | Medium | Review every hook and command before enabling; retain least privilege and human approval for destructive, external, paid or release actions. |
| Engine setup and templates | Medium | Use the Godot route as a candidate, not as proof of production readiness. Benchmark on the connected PC. |
| Browser-game prototype workflow | Low for final target | Do not let the browser route redirect the project away from the intended 3D Android game. It may still be useful for throwaway UI/gameplay experiments. |

## Architecture: avoid competing orchestrators

CCGS and the existing RIFT orchestrator overlap in task coordination. We should not run two independent task databases or approval systems.

Keep the RIFT orchestrator as the cross-provider authority for:
- task IDs, ownership, dependencies and status;
- approval requirements and approval records;
- evidence links, test results and completion criteria;
- branch/worktree/PR references;
- handoff packets between GPT, Claude Code and Antigravity;
- Notion synchronization.

Use the CCGS-derived layer for:
- Claude Code specialist agent definitions;
- domain skills and workflow instructions;
- Claude-specific hooks and context rules;
- Godot-specific implementation playbooks;
- creative, asset, audio and QA checklists.

A CCGS skill should receive a RIFT task ID and acceptance criteria, then return changed files, evidence and a handoff summary to the RIFT task. CCGS must not independently declare a task approved, release a build or spend money.

## Proposed adoption scope

### Phase 0 — local safety and compatibility audit
1. Clone upstream into a temporary audit directory or a separate worktree; never overwrite the existing RIFT project.
2. Inspect install/setup scripts, hook registration, permission/deny rules, shell commands, network access, update checks and file-write behavior.
3. Confirm Python and Git Bash behavior on the actual Windows PC.
4. Run upstream framework tests in isolation.
5. Check the Godot engine route and all required engine-specific references.
6. Record upstream commit SHA and license notice for the adopted snapshot.

### Phase 1 — curated RIFT studio layer
Adopt only the relevant Godot and cross-discipline roles initially:
- producer / technical director;
- creative director / game designer / systems designer;
- Godot specialist / GDScript specialist / gameplay programmer;
- level designer / technical artist / art director;
- character and animation workflow roles where available;
- audio director / sound designer;
- network programmer / security engineer;
- QA lead / QA tester / performance analyst;
- release manager.

Bring in only skills needed for the first prototype: brief/GDD, architecture, task/story breakdown, asset specification/provenance, Godot implementation, code review, QA, performance and handoff. Expand only when the first slice demonstrates the need.

### Phase 2 — RIFT-specific safety and autonomy
- Keep safe read-only inspection and isolated local edits low-friction.
- Require approval for deletes, broad refactors, external uploads, paid services/assets, account changes, publishing, releases and production infrastructure.
- Require PR review and automated checks before merging.
- Keep secrets out of prompts, logs, assets and Git.
- Make hooks fail visibly: a skipped hook must never be reported as a passed check.
- Ensure agent writes stay inside the repo/worktree and designated asset directories.
- Record provenance, license, source URL, author/tool, generation date and modification history for every external or generated asset.

### Phase 3 — provider-neutral integration
- Add a CCGS/Claude task adapter to the RIFT orchestrator.
- Define a stable task packet: task ID, brief, context links, allowed paths, forbidden actions, acceptance criteria, test commands and approval requirements.
- Define a result packet: summary, changed paths, commit/branch/PR, tests and logs, screenshots/build artifacts, risks and follow-up tasks.
- Add an Antigravity adapter using the same packet contract.
- Preserve provider-specific instructions without allowing provider-specific state to become the source of truth.

### Phase 4 — production pipeline extensions
Only after the Godot prototype is validated, add explicit asset workflows:
- concept/reference sheet → approved art brief;
- model acquisition/generation → topology/scale/material checks;
- rigging/animation → retargeting and in-engine validation;
- terrain/environment generation → collision, navigation, LOD and mobile performance checks;
- audio/music → loop, loudness, format, localization and license checks;
- Godot import → scene validation, dependency scan and Android build check.

CCGS is the agent/workflow layer. Blender, Godot, and any chosen asset-generation or audio tools remain separate production tools. Do not describe the framework as an automatic 3D asset or terrain generator.

## First prototype acceptance gate

The integration is useful only if it helps deliver a playable, testable RIFT slice. The first proof should include:
- one third-person character controller and camera;
- one small test arena/environment;
- movement, jump, dodge and one basic attack;
- one enemy or target dummy;
- one ability with readable VFX and audio placeholder;
- Android debug export and a recorded device/performance test;
- repeatable headless validation where supported;
- a PR with test evidence and a Notion handoff.

## Existing RIFT work and current status

- RIFT repo: `samjuniors/RIFT-WORLD`, default branch `main`.
- Draft PR #1, `Build RIFT Game Orchestrator foundation`, is open and unmerged. Its own description says it is a scaffold: no live Claude/Antigravity/Codex/Gemini adapter is connected and tests/CI validation are pending.
- Do not merge PR #1 solely because CCGS exists. Review and validate it, then either retain its provider-neutral task/evidence/approval core and integrate CCGS as a specialist layer, or revise the PR if it duplicates CCGS responsibilities.
- No local PC installation, CCGS setup, Godot project or playable prototype is confirmed complete as of this assessment.

## Immediate next actions

1. When the Windows development PC is connected, inspect the canonical local RIFT checkout and current branch/PR state before changing files.
2. Clone CCGS into a separate audit location and pin the exact upstream commit.
3. Run security, permissions, hooks, dependency and Windows compatibility review.
4. Run upstream tests and the Godot-specific smoke test; record actual output.
5. Produce a curated adoption diff on a dedicated branch, not a wholesale copy.
6. Review RIFT PR #1 against the resulting architecture and update the Notion hub with evidence.
7. Only then start the first Godot prototype task.

## Guardrails / not authorised by this plan

- No upstream fork or public release under the RIFT name without a separate decision.
- No automatic enabling of all hooks or broad filesystem permissions.
- No purchases, subscriptions, paid APIs, asset packs, cloud hosting or publishing.
- No engine lock-in before the comparative Android prototype benchmark.
- No copying Honor of Kings assets, maps, characters, UI or protected creative expression.
- No claims that agents, asset generation or PC setup are live until locally installed and tested.
