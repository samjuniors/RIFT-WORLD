# RIFT WORLD Studio asset handoff contract v1

**Status:** cloud-side production specification only. It does not claim assets have been generated, licensed, imported or validated.

## Asset classes
Character (mesh, skeleton, materials, textures, animation clips); environment (modular meshes, collision, materials, textures, LODs and layout); VFX (source, textures, material/shader notes and timing); UI (editable vectors/raster, dimensions and state variants); audio (source WAV, sample rate, channels, duration and loop points); design-only concepts. Design-only output is never described as import-ready.

## Package and manifest
Each delivery uses an immutable package ID and contains a manifest.json, README, original source files, interchange exports, textures, previews and evidence as applicable. Keep source files separate from exports.

The manifest records schema/package revision, asset class/name, file paths/sizes/SHA-256 hashes, authoring and generation/acquisition provenance, reference URLs, license and commercial-use status for every external component, export format/version, units, axis convention, scale, intended Unreal import path, dimensions, polygon/vertex counts where measurable, texture dimensions and color-space intent, material slots, skeleton/animation metadata, dependencies, limitations and validation status.

Unknown licensing blocks commercial inclusion. A visual reference is not a license. No ripped game assets, unlicensed marketplace content or unauthorized character likenesses.

## Interchange guidance
- Static mesh: FBX or glTF 2.0; preserve editable source and document pivots, normals, tangents and collision.
- Skeletal mesh/animation: FBX with hierarchy, bind pose, root-motion intent, custom bones and animation naming table.
- Textures: PNG, TGA or EXR with sRGB versus linear data-map intent.
- UI: SVG plus PNG fallbacks; record font/icon licenses.
- Audio: WAV with sample rate, bit depth, channels, loop points and loudness notes.
- VFX: editable source plus textures/meshes and implementation notes; Unreal material/Niagara behavior remains PC-validated.

Coordinate, scale, axis, pivot and forward/up conventions must be explicit, never inferred. Include known dimensions or a reference object. No package is Unreal-ready until imported and checked in the target project.

## Provisional Android optimization guidance
These are starting principles, not fixed engine limits. Profile on representative devices and revise from measured evidence.
- Prefer modular reusable geometry, material instances and limited material slots.
- Use LODs where screen size/cost warrants; document proposed thresholds for in-editor tuning.
- Avoid excessive translucent layers, overdraw and unbounded particle counts.
- Document texture memory estimates and use atlases when beneficial.
- Prefer simple collision for ordinary props; reserve complex collision for justified cases.
- State mobile lighting/shadow assumptions and a fallback for expensive effects.
- Include proposed low/medium/high quality tiers and identify scalable features.

Do not invent universal polygon, draw-call, texture or particle limits. Establish them from art direction, target devices and profiling.

## Character package extras
Include front/side/back/three-quarter references, gameplay-distance silhouette, skeleton hierarchy, bind/rest pose, root orientation, animation list with duration/frame rate/loop/root-motion flags, retargeting assumptions, simulation dependencies and mobile fallback, material/texture semantics, LOD and collision plan. Combat hit timing is separately reviewed gameplay data.

## Environment package extras
Include modular kit inventory/grid dimensions, blockout/top-down layout, traversal/cover/spawn safety/sightlines, collision/navigation intent, lighting/material assumptions, LOD/occlusion strategy and reusable variants.

## Validation gates
1. Received: manifest and files exist.
2. Provenance checked: commercial-use rights recorded.
3. Integrity checked: hashes and required files validate.
4. Interchange checked: files open in an inspection tool; this is not Unreal validation.
5. Unreal import pending: waiting for paired PC and target project.
6. Unreal import verified: import, materials, skeleton/animation, collision and logs reviewed.
7. Mobile profiled: packaged build and device evidence recorded.

Cloud checks can validate manifest structure, hashes, metadata and provenance. They cannot claim Unreal import, shader compilation, retargeting, Niagara behavior, packaged performance or Android success. Missing evidence is not_run or blocked, never passed.

## Evidence, approval and exclusions
Every submission includes manifest, previews, provenance/license status, hashes, limitations and review checklist, tied to an exact branch/commit or immutable artifact revision. Founder review is required before commercial-project acceptance. Importing into the canonical Unreal project, buying an asset or accepting a paid license requires explicit approval.

No ComfyUI. No unlicensed assets. No paid assets, subscriptions, cloud GPU or marketplace purchases without explicit approval. No automatic import from an untrusted provider. Preserve originals; do not delete or replace them without approval.
