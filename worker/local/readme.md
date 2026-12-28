# RIFT Studio local worker bootstrap

This is the Windows host bootstrap for protocol `rift.worker.v1`.

## Current safety mode

- Performs a worker-token handshake and periodic heartbeat only.
- Does **not** claim tasks, execute provider prompts, launch arbitrary processes, edit repositories, build Unreal projects, package Android, merge, publish, or release.
- The Cloudflare Access service-token credentials are stored as an RSA-OAEP encrypted envelope under `%LOCALAPPDATA%\RiftStudioWorker`. The matching private key stays on the PC with a user-only ACL. Plaintext credentials are decrypted in memory only.
- The one-time RIFT worker enrollment token is supplied to the process on stdin and is never written to disk or printed.
- Does not log credentials.
- Advertises only Claude Code, Codex, repo-read, test-runner and Unreal Editor 5.9 capabilities verified on the current development PC.
- Claude Code and Codex credentials remain in their own host-managed stores.
- Antigravity is not registered because no supported CLI/IDE bridge was verified.

## Prerequisites

- Windows development PC with Node.js 22+.
- RIFT Studio worker enrollment completed in the authenticated Studio dashboard.
- A Cloudflare Access Service Auth policy and service token scoped to the RIFT Studio application. The Founder-only dashboard policy remains unchanged.

## Enroll and start

1. In Studio, open **Departments → Enroll worker**.
2. Name it `RIFT-DEV-PC`, platform `windows-unreal-5.9`. Save the worker ID and one-time token.
3. From the repository root, run:

   ```powershell
   node worker/local/worker.mjs --worker-id <worker-id> --access-envelope "$env:LOCALAPPDATA\RiftStudioWorker\access-credentials.enc.json"
   ```

4. When prompted, provide the one-time worker token on stdin. Do not paste it into ChatGPT, Git, Notion, task descriptions or logs. The process reads it once and does not persist it.

## Verification

A successful start prints the worker ID, protocol and heartbeat status only. Stop with Ctrl+C. Revoke the worker from Studio if the PC is retired or the enrollment token is suspected to be exposed.

## Dispatch gate

Task claiming and execution are deliberately disabled in this bootstrap. They remain disabled until provider-specific adapters, strict task-envelope validation, repository/worktree allowlists, cancellation, lease recovery, evidence validation and end-to-end tests are implemented and reviewed. A successful handshake is not proof that a provider task has run.
