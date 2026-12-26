# RIFT WORLD Studio cloud API

**Status:** same-origin UI/API source integrated. Migrations 0001–0002 created the four base application tables. Migrations 0003–0005 add task-template/envelope metadata, worker capability handshakes and audited task cancellation. They are committed but must be applied during the next approved Wrangler deployment; they have not been applied to live D1. Worker deployment and authenticated browser validation are still pending.

## Runtime
Cloudflare Worker rift-world-studio-api with dedicated D1 binding DB. The active Wrangler configuration is cloud/worker/wrangler.toml; the example file is retained as a template. The hostname is protected by the existing Founder-only Cloudflare Access application. Worker code independently checks the verified ctx.access audience and requires an authenticated identity. The attached Cloudflare Access policy is the single Founder-email allowlist; no personal login address is embedded in the repository.

## Routes
- GET /: serves the dashboard with restrictive security headers.
- GET /api/health: non-sensitive service health.
- GET /api/task-templates: Founder-authenticated versioned template catalog.
- GET and POST /api/tasks: Founder-authenticated task list and task creation. POST accepts a `template_id` to create a catalog-defined work order; it snapshots the v1 envelope and rejects creation until template dependencies are approved as `done`.
- POST /api/tasks/review: Founder-only approve/reject for tasks in review.
- POST /api/tasks/cancel: Founder-only cancellation of queued, in-progress or blocked tasks. The task lease is cleared and the cancellation event is written in the same D1 batch; late worker completion is rejected by the status/lease predicate.
- GET /api/audit: Founder-only recent task and global audit events.
- GET /api/workers: Founder-only worker inventory.
- POST /api/workers/enroll: one-time random worker token issuance; only SHA-256 hash is stored.
- POST /api/workers/revoke: Founder-only credential revocation.
- POST /api/workers/heartbeat: worker-authenticated heartbeat.
- POST /api/workers/claim: worker-authenticated atomic task claim with expiring lease and priority ordering.
- POST /api/workers/complete: worker submits bounded evidence; task moves to review, never directly to done.
- POST /api/workers/fail: worker releases a valid lease and returns it to queued.

## Security boundaries
- Access identity comes from Cloudflare's verified Worker Access context, not a client-supplied email header.
- Worker credentials are separate, hashed, one-time shown and revocable.
- Same-origin UI/API; no browser-stored admin token.
- Worker output is evidence for human review, not authority to approve or publish.
- API never accepts provider credentials, executes shell commands, merges branches, deploys builds, or publishes releases.
- No public workers.dev endpoint is configured.
- Observability logs and traces are enabled.

## Validation
Python contract tests execute the SQL migrations against SQLite and exercise atomic claim/reclaim, lease-owner completion, task-envelope persistence and template dependency gates. GitHub Actions validates the API and dashboard contract. The migration SQL was smoke-tested locally against SQLite. A passing CI run does not replace applying migration 0003, authenticated browser tests against the deployed Worker and D1, or real worker/provider execution.

## Deployment gate
Use only the dedicated rift-world-studio D1 database and hostname. Never substitute or modify any Aro resource. No paid services, provider subscriptions, purchases, main-branch merge or production release are authorized by this configuration.


## Provider registry — catalog only

- `GET /api/providers` — Founder-authenticated, read-only provider catalog. Returns the `rift.provider.adapter.v1` catalog, provider IDs, host integration kinds, capabilities, execution zones and connection states.
- Claude Code, Codex and Antigravity are listed as host-side integrations awaiting a paired local worker handshake.
- `dispatch_enabled` is false. This endpoint does not start provider jobs, access provider credentials or imply that any provider is installed/authenticated.
- Provider credentials remain in host-managed authentication stores. Actual dispatch requires the separately validated local worker bridge described in `docs/STUDIO-PROVIDER-EXECUTION.md`.


## Worker handshake and capability-scoped claims

- `POST /api/workers/handshake` — worker-token-authenticated. Requires `rift.worker.v1`, an allowlisted provider ID list, execution zones and fixed capability list. Unknown or duplicate values are rejected.
- `GET /api/workers` now includes the last accepted worker protocol, provider IDs, execution zones, capabilities and handshake timestamp (never the token hash).
- `POST /api/workers/claim` now returns 409 until a valid handshake exists and only claims a task whose `execution_zone` appears in the worker's accepted manifest and whose full `required_capabilities` set is present in the worker's accepted capability manifest. Existing priority ordering, lease ownership and expiry/reclaim checks remain.
- D1 migration `0004_worker_handshake.sql` adds the worker manifest fields. It is committed but not applied to live D1.
- A manifest is a declaration, not proof of a provider, Unreal Editor or Android device being installed/healthy. Host-side health verification and real execution remain separate gates.

 
## Request bounds and cancellation

- JSON request bodies are limited to 32 KiB. The Worker rejects a declared oversized body before parsing and enforces the same cap while streaming chunks, so a false or missing Content-Length cannot bypass the limit.
- Invalid content types, malformed JSON, arrays and oversized bodies are rejected as invalid input.
- Founder cancellation is limited to queued, in-progress and blocked tasks. It atomically clears the lease, marks the task cancelled, stores a bounded reason and appends a task event. Tasks in review require the normal Founder approve/reject decision instead. A late completion cannot pass the worker's `status='in_progress'` and lease-owner predicate.
- Migration 0005 adds cancellation metadata. It is not live until the approved migration/deployment step.
