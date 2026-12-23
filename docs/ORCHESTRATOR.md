# RIFT GAME ORCHESTRATOR — Foundation Plan

**Implementation status:** v0.1 local orchestration foundation on an isolated feature branch. No live Claude Code, Codex, Antigravity or Gemini provider is connected.

## Purpose

A provider-neutral Game Director system that decomposes approved game work, assigns specialist roles, tracks dependencies, records results and evidence, and gates sensitive actions behind explicit human approval.

## Current implementation in this branch

- Typed task model with role/provider/status validation.
- Local JSON task store with unique temporary files, atomic replacement and OS-level file locking.
- Thread and multi-process serialization for concurrent local CLI commands.
- Dependency-aware task readiness and explicit task state transitions.
- Human approval metadata with actor and timestamp.
- Result recording for branch, summary, changed files and test evidence.
- Completion gate requiring a non-empty result summary, non-empty test evidence and recorded human approval for gated tasks.
- Provider adapter protocol and a safe manual adapter that does not pretend an AI agent ran.
- CLI and unit tests for the core workflow.

## Explicit storage limitation

The JSON store coordinates threads and independent CLI processes on one local machine using an OS lock file. It is not safe for network-shared directories, multi-user remote writers or multiple machines. Use SQLite transactions or a service before enabling those deployment modes. Do not describe this foundation as a distributed task database.

## Not implemented yet

- Live provider invocation or agent-to-agent messaging.
- Git branch/worktree automation and PR creation.
- CI result ingestion.
- Notion synchronization.
- Shared multi-user database or remote task service.
- Unreal Editor integration, C++ project scaffolding or automatic Android builds.

## Next implementation milestones

1. Pass CI on Python 3.11–3.13 and review the implementation before merge.
2. Add task packet export/import with acceptance criteria and evidence.
3. Add read-only GitHub integration for branch, PR and CI status.
4. Add explicit provider adapters one at a time; require user authorization for execution.
5. Add Notion sync for roadmap, decisions and handoff records.
6. Create the Unreal Engine 5.9 project and prove a blank Android package before gameplay implementation.
7. Build the first third-person controller/combat prototype and benchmark Android renderers.

## Operating model

Notion remains the product/design/decision/roadmap source of truth. GitHub remains implementation source of truth. The orchestrator keeps task state and evidence linked to both. A task is not complete merely because an agent says it is complete; acceptance criteria and test evidence are required.
