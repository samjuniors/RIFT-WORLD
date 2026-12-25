# RIFT WORLD Studio worker handshake v1

**Protocol:** `rift.worker.v1`  
**Status:** cloud-side handshake and capability-gated claim implementation; local host validation is pending.

## Handshake

A Founder enrolls a worker in the Studio and receives a one-time random token. The token is stored server-side only as a SHA-256 hash. The local worker sends the token as a Bearer credential to `POST /api/workers/handshake` with:

- `protocol_version`: exactly `rift.worker.v1`
- `providers`: zero or more IDs from the provider registry (`claude_code`, `codex`, `antigravity`)
- `execution_zones`: one or more of `cloud`, `cloud_then_pc`, `pc_required`, `pc_and_android_device_required`
- `capabilities`: one or more fixed capabilities (`repo_read`, `git_patch`, `test_runner`, `unreal_editor`, `android_device`, `asset_pipeline`)

Unknown IDs, capabilities, zones, duplicate provider IDs, unsupported protocol versions and malformed arrays are rejected. The server records only the manifest, protocol version and handshake timestamp. It never receives provider credentials or arbitrary command definitions.

## Capability-scoped claim

A worker cannot claim tasks until it has completed a valid handshake. The claim query is constrained to task execution zones explicitly advertised by that worker and to every capability listed in the task envelope's `required_capabilities`. The worker must possess all required capabilities; matching only the execution zone is insufficient. The lease owner and expiry checks remain in force. A worker without the Unreal or Android capability must not advertise those capabilities; the host adapter must independently verify the installed engine/device before making that claim.

The manifest is a declaration, not proof that a tool is installed or healthy. A future health attestation must verify real provider/engine/device availability before enabling execution. Cloud-side claims do not prove a local Unreal or Android run.

## Security

- Worker tokens authenticate workers only; they never grant Founder access.
- Provider credentials remain in the provider's host-managed store.
- The Worker never launches a process or accepts arbitrary shell text.
- Capabilities are selected from a server-side allowlist; task payloads cannot widen them.
- A task can only be claimed if its execution zone is in the worker's last accepted manifest.
- Revoked workers cannot handshake, heartbeat, claim or submit.
- Worker submissions enter Founder review and cannot self-approve.
- No paid services, ComfyUI, Aro resources, merges, releases or publishing are enabled.

## Validation boundary

The migration and API contract are covered by SQLite-backed tests. Live D1 migration, Wrangler build, Worker deployment, authenticated handshake and Windows host behavior remain unverified until the PC is online and deployment is separately approved.
