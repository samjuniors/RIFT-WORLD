# RIFT WORLD Studio artifact evidence and retention contract v1

**Status:** metadata contract only. No R2 bucket, object store, paid storage or artifact upload endpoint is provisioned.

## Purpose

Every provider or human submission should resolve to an immutable evidence manifest tied to one task attempt and one exact Git revision. The manifest schema is `cloud/worker/schemas/artifact-evidence.v1.schema.json`.

## Required evidence

- Stable artifact ID, task ID and attempt number.
- Producer provider ID, paired worker ID and adapter version; never a provider credential.
- Repository, branch and full commit SHA.
- Each file's relative path, byte size, SHA-256 and media type.
- Provenance and license status, including whether commercial use is allowed.
- Separate validation results for manifest, integrity, interchange, Unreal import and Android profiling.
- Storage reference and explicit retention policy.

## Validation semantics

- `passed` requires attached evidence; missing evidence is `not_run`, and an unavailable required environment is `blocked`.
- A cloud hash check does not imply an Unreal import or Android performance pass.
- Unknown, pending, restricted or unverified commercial rights block commercial acceptance.
- Artifact IDs and task attempts are immutable. A retry creates a new attempt/manifest; it must not overwrite prior evidence.
- Paths are relative to the artifact root. Reject absolute paths, traversal segments, symlinks escaping the root and duplicate normalized paths in the host adapter before packaging.

## Storage and retention policy

- Until an approved storage backend exists, store only the manifest and references in Git/PR evidence; do not claim binary artifacts are durably stored.
- The future storage backend must be private, access-controlled, encrypted in transit and at rest, and return immutable object versions or content-addressed references.
- Retain evidence for active tasks, review decisions, releases and any legal/security hold. Expiry must be explicit; no silent overwrite or auto-delete.
- Deletion requires Founder approval, a recorded audit event and confirmation that no release, review or legal hold references the artifact.
- Never store provider tokens, Access cookies, API keys, local environment dumps or secret-bearing logs in manifests or artifact files.
- No object-store provisioning, paid storage, uploads, deletion or retention job is authorized by this contract.

## Unreal and Android gates

`unreal_import` and `android_profile` remain `not_run` or `blocked` until evidence is produced by the designated Unreal development PC and representative Android device. Cloud-only validation must not mark them passed.
