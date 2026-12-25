# RIFT GAME ORCHESTRATOR

**Status:** Foundation implementation; local deterministic orchestration core only. No AI provider is connected or invoked.

The orchestrator records scoped work while keeping the human in control of product scope, spending, publishing and other high-impact actions. It is not yet an autonomous multi-agent execution system.

## Initial roles

- Game Director: priorities, decomposition and integration decisions.
- Game Designer: gameplay rules, progression, balance and GDD traceability.
- Gameplay Engineer: Unreal C++, Blueprints, input, camera, combat and performance.
- World & Art: environments, characters, animation, VFX and asset provenance.
- Multiplayer Engineer: authoritative networking, sessions and persistence.
- QA Engineer: test plans, reproducible defects and acceptance evidence.
- Security Engineer: trust boundaries, abuse cases, privacy and secrets.
- Release Engineer: reproducible builds, Android packaging and release evidence.

Roles are assignments, not autonomous agents. Provider adapters must be explicitly configured before any model can be invoked.

## Workflow

1. A human or Game Director creates a task with scope, acceptance criteria and dependencies.
2. The Director assigns a specialist role and records the selected provider.
3. Work happens on an isolated branch/worktree.
4. The specialist records a result summary, branch, changed files and test evidence.
5. QA and security review according to task risk.
6. The Director checks requirements and integration.
7. Human approval is required for scope changes, paid services/assets, publishing, production data changes and release.
8. Merge only after required reviews and CI pass.

## Local quick start

Requires Python 3.11+.

```bash
python -m pip install -e ./orchestrator
rift-orchestrator --help
rift-orchestrator create --title "Prototype third-person controller" --role gameplay_engineer --acceptance "Movement and camera collision work"
rift-orchestrator list
```

Set `RIFT_ORCHESTRATOR_HOME` to choose the state directory. Default: `.rift/` in the current working directory.

### Record evidence before completion

```bash
rift-orchestrator record TASK_ID --summary "Controller implemented" --branch "feat/controller" --file "Source/Rift/Controller.cpp" --test-evidence "Unreal automation: 12 passed"
rift-orchestrator transition TASK_ID ready
rift-orchestrator transition TASK_ID in_progress
rift-orchestrator transition TASK_ID review
rift-orchestrator transition TASK_ID done
```

A task cannot move to `done` without a non-empty result summary and test evidence. Tasks with an approval category also require a recorded human approval before completion. Use `approve TASK_ID --by "game_director"` to record that approval. Approval is an auditable gate; it does not execute the external action.

## Provider strategy

The core is provider-neutral. Initial provider adapters are intentionally stubs:
- Claude Code
- Codex
- Antigravity
- Gemini

The orchestrator may prepare task packets and collect evidence without provider credentials. It must not claim a task was executed by an agent unless a provider adapter returns a verifiable execution record.

## Storage and concurrency

The current JSON store uses unique temporary files, flush/fsync, atomic replacement, process and OS file locks for reads and writes, optimistic task versions, immutable approval scope and result-review fingerprints. It supports concurrent CLI processes on one local machine. It is **not** a multi-user or distributed database; move to a service-backed database before enabling multi-machine writers. Approval actor/timestamp fields are audit metadata, not identity authentication against a malicious local user.

## Safety rules

- Never put API keys or secrets in task files, logs or Git.
- No paid API, cloud, asset or hosting usage without human approval.
- No automatic publishing or production changes.
- Never accept client-authoritative competitive results.
- Keep task evidence and approval metadata; do not silently overwrite completed work.
