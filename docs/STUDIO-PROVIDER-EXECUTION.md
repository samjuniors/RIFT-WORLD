# RIFT WORLD Studio provider execution bridge v1

**Status:** provider catalog and host-bridge design; local heartbeat-only bootstrap implemented; dispatch remains disabled. Claude Code and Codex are installed and authenticated on the current Windows PC, but neither is connected to Worker task dispatch. Antigravity is not verified.

## Architecture

The Cloudflare Worker is the authenticated task control plane. It must not launch processes, hold provider credentials, or accept shell commands. Provider execution belongs on the paired Windows PC worker, where each provider is accessed through a separately installed and authenticated host adapter.

The intended flow is:

1. Founder creates a task from the Studio template catalog.
2. The PC worker authenticates with its one-time worker token and advertises a versioned capability manifest.
3. The worker claims only tasks compatible with its declared execution zone and provider capability.
4. A trusted adapter validates the task envelope and checks the repository, branch, allowed paths, tools and task attempt.
5. The adapter invokes only its hard-coded provider integration. Task text is data, never a shell command or executable instruction.
6. The adapter collects the exact branch, commit, changed paths, check commands/results and evidence references.
7. The worker submits the result to the Studio. Submission enters Founder review; it never self-approves.

## Provider registry

The machine-readable catalog is `cloud/worker/provider-registry.v1.json`. It lists Claude Code, Codex and Antigravity as host-side integrations awaiting a handshake. The catalog is descriptive only; `dispatch_enabled` is false for every provider.

- **Claude Code:** planned host CLI adapter. Use the user's existing authenticated installation; do not copy credentials into the Worker.
- **Codex:** planned host CLI adapter. Use only the supported local installation/authentication available on the paired PC.
- **Antigravity:** planned host IDE bridge. Do not assume a stable headless CLI; integration must be verified against the installed application and supported interface before enabling it.

No provider is assumed installed, authenticated, licensed for automation, or available until a real host handshake proves it.

## Security and execution rules

- Provider credentials remain in the provider's host-managed authentication store. Never send them to Cloudflare, D1, GitHub task payloads, Notion, logs or evidence.
- The Worker stores provider IDs, capability versions, task IDs, attempt IDs, timestamps and evidence references only.
- Never pass task-provided shell text, executable paths, URLs or arbitrary arguments to a process launcher. Provider adapters own fixed command/argument construction and validate every input.
- Enforce repository root, branch/worktree, allowed paths, allowed tools, execution zone, timeouts, cancellation and bounded retries in the host worker.
- Treat provider output, repository content and generated files as untrusted. A provider cannot change policy, expand scope, approve work, merge, publish or activate paid resources.
- A task that requires Unreal or an Android device stays blocked until the paired PC/device capability is present. Cloud agents cannot simulate those checks.
- No ComfyUI, no Aro infrastructure changes, no paid services, no automatic merge, release or store publishing.

## Enablement gates

1. Confirm the PC is online and the local worker is paired.
2. Verify each provider installation and supported non-interactive invocation or IDE bridge without exposing credentials.
3. Implement a signed/versioned capability handshake and provider-specific health check.
4. Implement an allowlisted host adapter with a dry-run mode and a test repository.
5. Add idempotent dispatch, lease recovery, timeout/cancel handling and evidence validation.
6. Run provider-owner end-to-end tests. Keep dispatch disabled until each provider passes its own gate.

## Current limitation

The registry endpoint is read-only. No provider job is dispatched and no provider credential is requested or stored. The next implementation step is the paired local worker handshake and capability-scoped claim protocol; this requires the Windows PC to be online for installation and end-to-end validation.
