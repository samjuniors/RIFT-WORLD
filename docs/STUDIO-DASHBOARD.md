# RIFT WORLD Studio dashboard

**Status:** dashboard source integrated with the same-origin Worker API. The dedicated D1 schema is applied; Worker deployment and authenticated browser validation are separate release gates.

## Access
- Private hostname: https://rift-studio.samjuniors.com
- Cloudflare Access application: RIFT WORLD Studio
- Founder-only allow policy is configured for the Founder login.
- The Worker independently checks the verified Access identity and exact application audience.
- Do not expose the Worker on an unprotected workers.dev hostname.

## Dashboard capabilities
- Persistent task creation and listing through D1.
- Review queue with Founder approve/reject actions.
- Worker enrollment with a one-time credential, inventory and revocation.
- Recent audit events.
- Same-origin requests; no browser-stored admin API token.
- Worker credentials are separate from Founder Access identity.

## Current execution boundary
The dashboard is a control plane, not an autonomous execution runtime. No Claude Code, Codex, Antigravity or local Unreal worker adapter is connected yet. A worker can enroll, heartbeat, claim tasks, submit evidence and fail/release a task. It cannot approve, merge, publish or deploy. The local Unreal worker remains a later, separately paired milestone.

## Test
1. Sign in through Cloudflare Access using the allowlisted Founder identity.
2. Create a task and confirm it persists after refresh.
3. Enroll a worker and store its one-time token in a secure local secret store.
4. Verify worker inventory and revoke behavior.
5. With a worker client, heartbeat, claim a task, submit evidence and verify it enters Review.
6. Approve or reject the submission and verify the audit event.
7. Verify a non-allowlisted identity is denied by Access.

## Safety
No ComfyUI, paid provider execution, provider secrets, local shell execution, Git merges or release publication are part of this MVP.
