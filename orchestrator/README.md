# RIFT GAME ORCHESTRATOR

**Status:** Foundation implementation; local orchestration core only. No AI provider is connected yet.

The orchestrator coordinates specialist agents while keeping the human in control of product scope, spending, publishing, and other high-impact actions.

## Initial roles
- Game Director: owns priorities, decomposes approved work, resolves conflicts.
- Game Designer: gameplay rules, progression, balance and GDD traceability.
- Gameplay Engineer: Godot scenes, scripts, input, camera, combat and performance.
- World & Art: environment, characters, animation, VFX and asset provenance.
- Multiplayer Engineer: networking, trusted match rules, sessions and persistence.
- QA Engineer: test plans, reproducible defects and acceptance evidence.
- Security Engineer: trust boundaries, abuse cases, privacy and secrets.
- Release Engineer: reproducible builds, Android packaging and release evidence.

Roles are assignments, not autonomous agents. Provider adapters must be explicitly configured before any model can be invoked.

## Workflow
1. A human or Game Director creates a task with scope, acceptance criteria and dependencies.
2. The Director assigns a specialist role and records the chosen provider.
3. Work happens on an isolated branch/worktree.
4. The specialist submits a result with changed files and test evidence.
5. QA and security review according to task risk.
6. The Director checks requirements and integration.
7. Human approval is required for scope changes, paid services/assets, publishing, production data changes and release.
8. Merge only after required reviews and CI pass.

## Local quick start
Requires Python 3.11+.

```bash
python -m rift_orchestrator --help
python -m rift_orchestrator create --title "Prototype third-person controller" --role gameplay_engineer --acceptance "Move with touch and keyboard; camera collision works"
python -m rift_orchestrator list
```

Set `RIFT_ORCHESTRATOR_HOME` to choose the state directory. Default: `.rift/` in the current working directory.

## Provider strategy
The core is provider-neutral. Initial provider adapters are intentionally stubs:
- Claude Code
- Codex
- Antigravity
- Gemini

The orchestrator may prepare task packets and collect evidence without provider credentials. It must not claim a task was executed by an agent unless a provider adapter returns a verifiable execution record.

## Safety rules
- Never put API keys or secrets in task files, logs or Git.
- No paid API, cloud, asset or hosting usage without human approval.
- No automatic publishing or production changes.
- Never accept client-authoritative competitive results.
- Keep task history and evidence; do not silently overwrite completed work.
