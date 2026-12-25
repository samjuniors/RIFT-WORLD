# RIFT WORLD Studio cloud API — implementation contract

**Status:** source and migration only. Not deployed, no D1 database created, no secrets configured.

## Runtime
Cloudflare Worker with a dedicated D1 binding named DB. Wrangler configuration is a template; its placeholder database ID must not be used for deployment. Provisioning requires separate founder approval. Existing Aro resources are expressly out of scope.

## Routes
- GET /api/health: non-sensitive service health; reports execution is not configured.
- GET and POST /api/tasks: Founder-authenticated task list and task creation.
- POST /api/tasks/review: Founder-only approve/reject decision for a task in review; approval moves it to done, rejection returns it to queued with review notes.
- GET /api/audit: Founder-only recent task and global audit events.
- GET /api/workers: Founder-only worker inventory without credential hashes.
- POST /api/workers/enroll: Founder-authenticated one-time worker token issuance; only SHA-256 token hash is stored.
- POST /api/workers/revoke: Founder-authenticated credential revocation.
- POST /api/workers/heartbeat: worker-authenticated heartbeat.
- POST /api/workers/claim: worker-authenticated atomic task claim with expiring lease and priority ordering.
- POST /api/workers/complete: worker submits bounded evidence; task moves to review, never directly to done.
- POST /api/workers/fail: worker releases a valid lease and returns the task to queued.

## Security boundaries
- Founder identity is read only from Cloudflare's verified Worker Access context (ctx.access.getIdentity()). The Worker checks the Access application audience and exact Founder email. Enable Cloudflare Access on the Worker and configure a restrictive policy for the dashboard/API hostname; do not trust a client-supplied email header.
- Worker credentials are separate from Founder identity. Worker token is random, shown once, stored hashed, and revocable.
- Worker token is random, shown only once, stored hashed, and revocable.
- CORS is exact-origin allow-listed; configure the actual Studio origin before deployment.
- Task claim is a conditional SQL update with RETURNING; completion/failure requires an unexpired lease owned by the caller.
- Worker output is evidence for human review, not authority to approve or publish.
- API never accepts provider credentials, executes shell commands, merges Git branches, deploys builds, or publishes releases.
- Add rate limiting and abuse controls before public production use. Cloudflare Access provides the identity session; the Worker independently verifies the JWT and enforces a single Founder email allowlist.

## Validation
The repository contract test verifies route presence, separate auth paths, lease checks, audit schema and isolation from Aro resources. It does not replace runtime integration tests against a disposable D1 database.

## Deployment gate
Do not run wrangler d1 create, wrangler deploy, or configure paid services without explicit approval. After approval, create a new database named rift-world-studio, copy its generated ID into the template, configure STUDIO_ADMIN_TOKEN as a Worker secret, run migrations, then deploy to a dedicated RIFT subdomain.