# RIFT Studio local worker bootstrap

This is the Windows host bootstrap for protocol `rift.worker.v1`.

## Current safety mode

- Performs a worker-token handshake and periodic heartbeat only.
- Does **not** claim tasks, execute provider prompts, launch arbitrary processes, edit repositories, build Unreal projects, package Android, merge, publish, or release.
- Does not store credentials on disk or print them.
- Advertises only Claude Code, Codex, repo-read, test-runner and Unreal Editor 5.9 capabilities verified on the current development PC.
- Does not advertise Android-device or asset-pipeline capability.
- Claude Code and Codex credentials remain in their own host-managed stores.
- Antigravity is not registered because no supported CLI/IDE bridge was verified.

## Prerequisites

- Windows development PC with Node.js 22+.
- RIFT Studio worker enrollment completed in the authenticated Studio dashboard.
- A Cloudflare Access Service Auth policy/token scoped to the Studio application. The Access service token is separate from the RIFT worker enrollment token.

The Studio hostname is protected by Cloudflare Access. A worker token alone is not enough to reach the API. Do not disable Access or expose the worker endpoints publicly to work around this.

## Start

1. In Studio, choose **Departments → Enroll worker**.
2. Name it `RIFT-DEV-PC`, platform `windows-x64`. Save the one-time worker ID and enrollment token securely.
3. Create/approve a Cloudflare Access Service Auth policy for this Studio application and create a service token. Do not change the Founder-only dashboard policy.
4. From the repository root, run:

   ```powershell
   node worker/local/worker.mjs --worker-id <worker-id>
   ```

5. When prompted by the secure launcher, provide a single-line JSON credential bundle on stdin:

   ```json
   {"worker_token":"<one-time-enrollment-token>","access_client_id":"<service-token-id>","access_client_secret":"<service-token-secret>"}
   ```

   Do not paste this JSON into ChatGPT, Git, Notion, task descriptions or logs. Prefer the RemoteArc secure-secret input path.

## Verification

A successful start prints the worker ID, protocol and heartbeat status only. Credentials are held in process memory for the session and are not persisted. Stop with Ctrl+C. Revoke the worker from Studio if the PC is retired or the enrollment token is suspected to be exposed.

## Dispatch gate

Task claiming and execution are deliberately disabled in this bootstrap. They remain disabled until the provider-specific adapters, strict task-envelope validation, repository/worktree allowlists, cancellation, lease recovery, evidence validation and end-to-end tests are implemented and reviewed. A successful handshake is not proof that a provider task has run.
