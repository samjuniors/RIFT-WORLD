# RIFT WORLD Studio dashboard — MVP foundation

**Status:** UI prototype committed on an isolated feature branch. It is not deployed, authenticated, connected to a database, or wired to live agents.

## Product boundary
The Studio is the Founder-facing control plane. It should show tasks, departments, provider availability, review evidence, approval gates, GitHub/Notion references, and the local Unreal worker's heartbeat. Cloud research/planning can continue while the PC is offline; local Unreal integration and Android packaging require the paired PC.

## Architecture decision (implementation proposal)
- **Frontend:** static responsive web app; current MVP is dependency-free HTML/CSS/JS for fast review and low maintenance.
- **Cloud API:** Cloudflare Worker (TypeScript) after an explicit deployment gate.
- **Persistence:** dedicated Cloudflare D1 database for tasks, task events, approvals, worker registrations and execution leases. Never reuse the existing Aro Cloudflare Worker or its D1 database.
- **Queue:** start with database-backed durable task leases/claiming and idempotent events; add Cloudflare Queues/Workflows only when throughput or retry requirements justify them.
- **Local worker:** outbound HTTPS polling/long-poll with device-scoped revocable credential, heartbeat, capability declaration and signed execution receipts. No inbound port opening or public PC endpoint.
- **Auth:** Founder identity and worker identity are separate. Require authenticated dashboard sessions and role checks; worker credentials must be scoped, revocable, rotated, stored outside repo and never sent to model prompts.
- **Providers:** adapters for Claude Code, Codex and Antigravity are separate executors. Do not imply a provider is connected until a real invocation returns a verifiable execution record.

## Current UI scope
- Overview, task board, approval centre and department views.
- Responsive desktop/mobile navigation.
- Session-only demo task creation and filtering.
- Explicit “demo / no live agents” state; approvals are blocked in this prototype.
- No secrets, external calls, live task writes, provider invocation or deployments.

## Security and approval invariants
1. All task mutations are authenticated and audited.
2. Only the Founder can approve budget, paid services, publishing, release, production-data changes, destructive operations and merges to main.
3. Approved scope is immutable; changed scope requires a new approval.
4. Agents run in isolated worktrees/branches and cannot access secrets.
5. The local worker accepts only scoped tasks, checks out approved refs, emits evidence, and never merges or publishes.
6. Reconnection is idempotent: worker heartbeat and job claims use unique IDs/leases; expired leases can be safely reclaimed.
7. GitHub is implementation truth; Notion is product/design/decision truth; Studio is operational status/evidence index.

## Existing account/resource audit
A Cloudflare account is connected. It already contains an unrelated `aro-cloud-gateway` Worker and `aro-cloud-gateway` D1 database. **Do not modify, reuse, bind, deploy into, or delete either resource for RIFT WORLD.** No RIFT-specific cloud resource has been created. A dedicated isolated RIFT resource and its cost/limits must be reviewed before provisioning.

## Remaining gates
- Independent review and merge sequence for orchestrator PR #1 and stacked PR #6.
- Confirm identity/auth approach and account resource isolation.
- Implement Worker API and D1 migrations; add tests for atomic claim/lease, approval authorization, replay/idempotency and revocation.
- Wire UI to API and replace session-only demo state.
- Implement local worker pairing and secure credential storage.
- Add provider adapters only after explicit connection/permission review.
- Deploy only after a separate explicit approval; no paid service or new subscription without approval.
