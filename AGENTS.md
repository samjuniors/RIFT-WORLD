# RIFT WORLD — Agent Operating Instructions

Read this file before any work. Then read `PROJECT.md` if present, `README.md`, relevant `docs/` design and architecture records, and the current production brief under `PRODUCTION/`.

## Mission
Build the existing RIFT WORLD game into a polished commercial-quality Unreal Engine 5.9 experience through complete, validated vertical slices. The existing playable prototype and prior two-client testing are the baseline to inspect and preserve. Never assume they are absent; never rebuild working systems without evidence and an explicit technical reason.

## Authority and sources of truth
- User: Game Director; owns creative direction and approvals.
- Notion: product vision, design decisions, research, roadmap and studio handoffs.
- GitHub: implementation, source history, branches, PRs, tests and build evidence.
- Local Unreal project: actual runtime/editor state and content; inspect before editing.
- Read the current slice brief and decision log before implementation. If sources conflict, do not silently resolve a material product decision; record the conflict and ask only if it blocks safe work.

## Current production constraints
- Unreal Engine 5.9.
- PC-first high-fidelity production. Android is a later adaptation target; do not prioritize Android SDK setup or Android builds until the user explicitly asks to return to Android.
- Claude Code and Antigravity are the currently intended agents, using Unreal MCP inside Unreal Editor.
- No ComfyUI.
- No paid assets, plugins, subscriptions, cloud GPU, API spend, purchases or publishing without explicit user approval.
- No speculative MCP servers, repos, plugins or dependencies. Use existing Unreal features and the installed Unreal MCP first.
- Never expose secrets, credentials, signing keys or private tokens.

## Agent roles and safe collaboration
- Claude Code is default implementation/integration owner unless the user assigns a task otherwise.
- Antigravity handles isolated research, visual QA, editor inspection or separately scoped implementation.
- One owner per file/worktree at a time. Never let agents concurrently edit the same Unreal assets, project configuration or source files.
- Use isolated branches/worktrees for parallel work. The integration owner reconciles changes, resolves conflicts and runs final validation.
- A reviewer reports findings; it does not silently rewrite the reviewed implementation.
- Before every session and provider handoff, inspect live branch, commit, working tree, open PRs, CI and worktrees. Never trust chat history as repository state.

## Required workflow for every slice
1. Read the current slice brief, GDD, technical architecture and relevant decisions.
2. Inspect the real project and identify reusable systems/assets before changing anything.
3. Research the resource landscape before creating or buying:
   - Existing project assets and plugins.
   - User-owned asset libraries and Fab library, when accessible.
   - Free and licence-compatible marketplace resources.
   - Built-in Unreal Engine systems and plugins.
4. Evaluate exact UE version compatibility, licence/provenance, quality, maintenance, dependencies, integration cost and runtime performance.
5. Prefer reuse or adaptation when suitable; create new assets only for demonstrated gaps.
6. Record every adopted asset/plugin in `PRODUCTION/ASSET_REGISTER.md`.
7. Implement the complete slice in the actual game, not a disconnected demonstration.
8. Compile/build and run relevant tests. Inspect gameplay and visuals in Unreal.
9. Fix regressions; record evidence and known limitations.
10. Commit changes, update current slice/roadmap, and continue to the next slice when acceptance criteria pass.

## Autonomy and approval boundaries
Proceed without interrupting the user for ordinary implementation choices. Make reversible, evidence-based decisions and document assumptions. Ask the user only for:
- A reference or creative decision that cannot reasonably be inferred from approved direction.
- Paid purchases, subscriptions, paid compute or other spending.
- Destructive/irreversible operations, publishing or release.
- Major unresolved game-design decisions.
- Security, access or licensing ambiguity that blocks safe use.

When blocked, record the exact blocker, its impact and the smallest decision needed. Continue independent safe work.

## Definition of done
A slice is complete only when its acceptance criteria are met, implementation is integrated, the project builds, relevant tests pass, in-editor gameplay/visual inspection is recorded, no critical regression remains, asset licences are recorded, and documentation plus Git evidence are updated. Do not mark a slice complete based only on code being written or assets being imported.

## Required handoff
Record exact repository/path, branch, commit, worktree, changed files/assets, build/test commands and results, visual evidence, asset/plugin sources and licences, blockers, decisions needed and next action. Update Notion when accessible.

## Reference policy
User-supplied references are stored under `REFERENCES/` and indexed in `REFERENCES/README.md`. Distinguish approved requirements from inspiration. Do not copy third-party characters, worlds, maps, UI, logos or other protected expression.

## Scope protection
Preserve existing gameplay, multiplayer and assets. Avoid unrelated refactors. Do not add a tool or dependency merely because it is popular. Keep the current production stack lean: Unreal 5.9, Unreal MCP, Claude Code, Antigravity, GitHub and Notion; Blender or other tools only when a real asset task requires them.
