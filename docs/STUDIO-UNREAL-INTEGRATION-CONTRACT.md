# RIFT WORLD Studio Unreal integration contract v1

**Target:** Unreal Engine 5.9, Android-first multiplayer vertical slice.
**Status:** cloud-side specification only. No Unreal build, editor session, asset import or Android package is claimed.

## Integration boundary
Cloud Studio may prepare design, source patches, asset packages, dependency records and test plans. The paired Windows worker performs operations requiring the installed Unreal toolchain. It must report repository, branch, commit, project file, engine/tool versions and exact action. Source inspection is not an Unreal compile; editor compile is not an Android package; package creation is not a physical-device test.

## Project discovery and structure
Before changes, inspect the actual .uproject, modules, plugins, naming conventions and Git state. Do not assume a blank project or create duplicate project trees. Keep gameplay modules, content (characters, animation, arenas, VFX, audio, UI), data/config, tests, approved plugins and build configuration logically separated. Pin plugin versions and record license/maintenance status.

## Gameplay and multiplayer guardrails
For the first slice, keep input, camera, movement, abilities and match flow modular. The server owns damage validation, cooldowns, hit results, match state and score outcomes. Treat client-supplied target, damage, cooldown and score values as untrusted. Reconcile client prediction with server-authoritative results. Replicate only necessary state. Define reconnect, late join and disconnect behavior before expanding scope. Exact network topology and replication frequency remain decisions to test, not assumptions.

## Android rendering and input
Use a mobile-compatible rendering path. Verify materials, lighting, post-process and effects on device. Provide scalable quality tiers. Design touch controls for safe areas, thumb reach, readable cooldowns and combat feedback. Test supported aspect ratios, sustained frame pacing, memory, loading, background/resume and thermal behavior. Desktop keyboard success does not imply mobile input correctness. Avoid excessive full-screen overdraw.

The device matrix must record model, SoC/GPU, RAM, OS, ABI, resolution and thermal/power conditions. Include a representative target device and add lower/higher tiers before release decisions.

## Verification stages
| Stage | Required evidence | Meaning |
| --- | --- | --- |
| Source review | branch, commit, changed paths, static checks | Source inspected only |
| Project discovery | .uproject, engine association, modules/plugins | Compatibility assessed |
| Editor open | editor log, blocking errors | Editor startup verified |
| Compile | target/configuration, build log, exit code | Specific target compiled |
| Content import | manifest, import settings, log, preview | Named assets imported |
| Functional test | map, test name, result, logs | Specific behavior verified |
| Android package | config, ABI, package hash, build log | Package produced |
| Device smoke test | device/OS, install/launch, crash logs | Physical device verified |
| Performance test | frame-time, memory, thermal notes, duration | Measured on named device |

A stage cannot be inferred from another stage. Not executed means not_run; unavailable means blocked with prerequisite.

## Local automation safety
Use fixed reviewed command templates and executable allowlists. Never concatenate task content into shell commands. Each run records task ID/attempt, repository root, allowed paths, target/configuration, timeout/cancellation, bounded redacted output, exit code, timestamps, tool versions, artifact hashes and recovery path. No arbitrary remote shell, privilege escalation, automatic plugin install, destructive cleanup or system changes. Software installation, license acceptance and SDK/NDK/JDK changes require explicit approval.

## Vertical-slice acceptance
Define and test spawn/respawn, movement/camera, basic attack and two abilities, cooldown/resource rules, authoritative hit/damage, match state/end condition, latency/jitter, disconnect/reconnect and UI feedback. A single-player test is not multiplayer validation; LAN is not internet-scale validation. Record topology and network profile.

## Android acceptance
A testable development build requires install and launch on a named physical device, working touch/safe areas, no blocking startup/content errors, a playable core loop, crash/ANR review, frame-time/memory/thermal observations, realistic network test and package hash/build config. Store publishing, production credentials and release distribution are separate approval gates.

## Evidence and review
Return protocol/task/attempt, repository/branch/commit, engine version, target platform, stage statuses, checks and exit codes, evidence references, hashes, blockers and next action. Never include credentials, signing keys, private tokens or chain-of-thought. Worker completion enters Founder review; no automatic merge, release or publishing.
