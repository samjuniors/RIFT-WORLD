# RIFT GAME ORCHESTRATOR — Foundation Plan

**Implementation status:** v0.1 foundation scaffold committed on an isolated feature branch. It is not yet connected to Claude Code, Codex, Antigravity or Gemini.

## Purpose
A provider-neutral Game Director system that decomposes approved game work, assigns specialist roles, tracks dependencies, requires evidence and gates sensitive actions behind explicit human approval.

## Current implementation
- Typed task model with role/provider/status validation.
- Local JSON task store with atomic replacement.
- Dependency-aware task readiness.
- Explicit task state transitions.
- Human approval flags for scope changes, spending, asset purchases, publishing, production changes and releases.
- Provider adapter protocol and a safe manual adapter that does not pretend an AI agent ran.
- CLI and unit tests for core workflow.

## Not implemented yet
- Live provider invocation or agent-to-agent messaging.
- Git branch/worktree automation and PR creation.
- CI result ingestion.
- Notion synchronization.
- Shared multi-user database, locking or remote task service.
- Godot editor integration or automatic game builds.

## Next implementation milestones
1. Run tests and static checks on a local machine; fix issues before merge.
2. Add task packet export/import with acceptance criteria and evidence.
3. Add GitHub integration for branch, PR and CI status (read-only first).
4. Add explicit provider adapters one at a time; require user authorization for execution.
5. Add Notion sync for roadmap, decisions and handoff records.
6. Add Godot project scaffolding and the M1 third-person controller prototype.

## Operating model
Notion remains the product/design/decision/roadmap source of truth. GitHub remains implementation source of truth. The orchestrator keeps task state and evidence linked to both. A task is not complete merely because an agent says it is complete; acceptance criteria and test evidence are required.
