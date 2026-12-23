# RIFT WORLD — Unreal Engine Asset & AI Production Pipeline Research

**Status:** Research and proposed production architecture; no generation tool, model, plugin or paid service has been installed or adopted.
**Updated:** 2026-12-23
**Engine:** Unreal Engine 5.9
**Target:** Android-first, from budget/mid-range devices to flagship phones
**Art direction:** Cinematic environments with a premium stylized fantasy identity
**Pipeline constraint:** only the tools and workflows approved in this document are candidates for evaluation.

## Executive recommendation

Build a thin, RIFT-owned asset-production pipeline around **Blender + Unreal Engine 5.9 + controlled automation**, and selectively evaluate image-to-3D, rigging, animation and audio tools. Do not build a replacement modelling package, terrain engine, animation editor or general-purpose asset generator.

The user's desired workflow is creative direction through briefs and approvals; agents and tools should automate concept exploration, blockouts, Blender operations, import, validation, previews and evidence. AI output is not automatically game-ready. Topology, UVs, materials, rigging, animation contacts, collisions, LODs, licences and mobile performance remain quality gates.

### First production target

Do not start with a massive seamless world or a large hero roster. Prove a small scene containing:

- one original playable character;
- locomotion, jump, dodge, one basic attack and one ability;
- one small arena with a few modular props;
- one target enemy/dummy;
- one Niagara effect and basic audio feedback;
- touch HUD and Android packaging.

This scene becomes the shared visual, animation and performance benchmark for every candidate tool.

## Proposed toolchain

| Area | Primary direction | Role and limits |
|---|---|---|
| 3D authoring and automation | Blender + reviewed Python scripts / Blender MCP | Model cleanup, materials, rigging, batch export, scene inspection and repeatable asset operations. MCP is a controlled bridge, not permission for unrestricted machine access. |
| Runtime and content integration | Unreal Engine 5.9 | C++/Blueprint gameplay, materials, animation, Niagara, UMG, audio, asset import and Android builds. |
| AI image/concept | ChatGPT image generation or separately approved image services | Concept sheets, moodboards, silhouettes, prop/biome references and paintovers. Keep outputs as references until reviewed. |
| Image-to-3D experiments | TripoSR, TRELLIS/TRELLIS.2, Stable Fast 3D | Prototype props and reference geometry only; test exact model licence, VRAM, topology, UVs and cleanup cost. |
| Rigging and motion | Blender Rigify/retarget tools, Unreal IK Rig/Retargeter, selected licensed motion libraries | Use reliable base rigs and animation retargeting before experimental text-to-motion. |
| Procedural environment | Blender Geometry Nodes and Unreal-native landscape/foliage/material workflows | Repeatable modular environments and controlled scattering; no new terrain engine needed for the first arena. |
| Materials | Blender nodes and Unreal Material Editor; PBR sources from CC0 libraries | Build a consistent stylized material language; do not ship raw scan assets without art-direction work. |
| VFX | Unreal Niagara and material/shader workflows | Create readable ability/hit effects; profile overdraw, transparency, dynamic lights and particle counts on phones. |
| Audio/music | Unreal audio/MetaSounds plus original/appropriately licensed source material; evaluate ACE-Step 1.5 separately | Generate drafts and variations only after exact checkpoint rights and quality are verified. |
| QA and provenance | RIFT Asset Registry + import validators + Unreal automation + device captures | Track source, licence, versions, technical budgets, acceptance and performance evidence. |

## Candidate repositories and services

Repository licence metadata and licence files were spot-checked on 2026-12-23. These are not legal opinions and do not replace a review of the exact pinned code, dependencies, model weights, checkpoint and output terms. These are candidates, not endorsements or proof of production suitability. Confirm the exact release, code licence, model-weight/checkpoint terms, dependencies and generated-output terms before commercial use.

### Blender and asset automation

**Blender MCP** — https://projects.blender.org/lab/blender_mcp

- Candidate bridge for an AI agent to inspect and operate Blender through controlled tools.
- Use for bounded scene inspection, script execution, material setup, rigging assistance, batch export and render previews.
- Audit its current source, permissions, network exposure and command execution surface before enabling.
- Run in a dedicated project workspace; do not expose unrestricted shell or filesystem access.

**Blender** — https://www.blender.org/

- Main DCC for modelling, sculpt cleanup, UVs, materials, rigging, animation and export.
- Use Blender Python for repeatable import/export and validation.
- Blender's application licence does not automatically determine the licence of assets created with it; track source assets separately.

**Blender Agent** — https://projects.blender.org/Rich-Siomporas/blender-agent

- Third-party agent/harness built around Blender MCP.
- Evaluate only after the upstream MCP interface is understood.
- Review execution permissions, dependencies, licence and maintenance before adoption.

### Image-to-3D candidates

**TripoSR** — https://github.com/VAST-AI-Research/TripoSR

- Single-image-to-3D reconstruction; useful for quick prop blockouts and visual experiments.
- GitHub reports the repository code licence as MIT. This does not establish the model-weight/checkpoint licence; verify the exact downloaded weights and dependencies separately.
- Output is not automatically clean topology, production UVs, rigged geometry or a mobile-optimised mesh.
- Best fit: non-critical static prop prototypes that can be retopologised and retextured.

**TRELLIS / TRELLIS.2** — https://github.com/microsoft/TRELLIS and https://github.com/microsoft/TRELLIS.2

- Research candidates for image-to-3D generation and textured geometry.
- GitHub identifies both repository code licences as MIT at the time of this review. Model weights/checkpoints are separate: check the exact model card and download terms at the pinned version before any commercial use.
- Common configurations have high VRAM needs (approximately 16 GB for TRELLIS 1 and 24 GB+ for TRELLIS.2); this PC's RTX 3060 has 4 GB VRAM, so local inference is not a practical default.
- Consider only a small approved cloud experiment if the user explicitly approves the spend and the terms permit commercial use.

**Stable Fast 3D** — https://github.com/Stability-AI/stable-fast-3d

- Single-image-to-textured/UV-unwrapped GLB candidate.
- GitHub currently reports no SPDX licence for the repository. Model access and commercial rights are governed by model-specific terms; verify exact checkpoint eligibility and code terms before use.
- Test on a simple static prop before evaluating broader use.

**Hunyuan3D-2.1** — https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1

- Shape and texture generation candidate.
- The repository uses a custom Hunyuan 3D 2.1 Community Licence rather than an SPDX licence. The published terms exclude the EU, UK and South Korea, and require a separate licence request if the licensee's products/services exceed 1 million monthly active users (per the licence's stated release-date test). Review the full current terms for the actual use, territory and release plan before any commercial use; do not treat this as a generally unrestricted commercial licence.

### Rigging and animation

**JustRigIt** — https://github.com/SuddleMercury/justrigit

- Candidate local auto-rigging and video motion-capture workflow.
- GitHub identifies the repository licence as AGPL-3.0; review obligations before modifying, distributing or offering it as a network service.
- Test on a non-critical humanoid first. Validate bone orientation, skin weights, deformation, retargeting, foot contact, root motion and weapon interaction.
- Do not assume its Godot-oriented export paths are directly suitable for Unreal; validate FBX/glTF handoff and skeleton mapping.

**Animato** — https://github.com/otdnnc/Animato

- Experimental text-to-animation approach using generated Blender scripts and baked animation.
- GitHub currently exposes no repository SPDX licence metadata for this project. Treat code and any model/checkpoint terms as unverified until the exact licence files and weights are inspected; do not adopt for commercial production yet.
- Inspect current maintenance, code/model terms and script execution safety.
- Test simple idle or emote loops only. Do not rely on it for combat timing, foot contact, hit reactions or weapon contact until validated.

**Unreal animation systems**

- Animation Blueprints for locomotion/state logic.
- IK Rig and IK Retargeter for skeleton mapping and retargeting.
- Control Rig for targeted procedural adjustments.
- Motion matching or advanced animation systems only if the first character's movement quality justifies the complexity.
- Use licensed animation libraries as temporary or final source only when the exact asset terms permit the intended commercial game use.

### Materials, environments and source assets

**Poly Haven** — https://polyhaven.com/ and https://github.com/Poly-Haven/Public-API

- CC0 asset library for selected HDRIs, textures and models.
- Retain provenance even when attribution is not required.
- Avoid letting realistic scans dictate the final stylized art direction.

**ambientCG** — https://ambientcg.com/

- CC0 PBR materials, textures and HDRIs.
- Verify the licence and source page for every downloaded asset and preserve a local provenance record.

**Quaternius** — https://quaternius.com/

- Useful prototype and modular asset packs.
- Check the licence for the exact pack; do not assume every asset or third-party animation has identical terms.
- Use for greyboxing and early gameplay validation before committing to final art.

**Kenney** — https://kenney.nl/

- Many CC0 game asset packs suitable for blockout and UI placeholders.
- Check the specific pack's licence and record source/version.

**Material Maker** — https://github.com/RodZill4/material-maker

- Procedural material authoring candidate.
- Verify current release, licence and export compatibility. Unreal Material Editor may be sufficient for early production; do not add a separate material tool without a demonstrated benefit.

### Audio and music

**ACE-Step 1.5** — https://github.com/ACE-Step/ACE-Step-1.5

- Candidate for original music sketches, menu themes and variations.
- GitHub currently exposes no repository SPDX licence metadata for ACE-Step 1.5. The code, model card and exact checkpoint/weight terms therefore remain unverified here; do not infer commercial rights from reported claims or a model card for a different checkpoint. Retain the exact terms for any candidate version before evaluation for shipment.
- XL model configurations need substantially more VRAM than this PC provides; use a lightweight approved configuration or an explicitly approved remote service only after cost and rights review.
- Review outputs for originality, similarity, loop points, mix quality and emotional fit.

**AudioCraft / MusicGen / AudioGen** — https://github.com/facebookresearch/audiocraft

- The code is MIT, but commonly distributed model weights are CC-BY-NC 4.0.
- Do not use those non-commercial weights for shipped RIFT assets unless separate commercial permission or a different commercially permitted checkpoint is verified.

For sound effects, start with original recordings, commissioned material or libraries whose exact licence permits commercial games. Track source and terms for every file.

## RIFT Asset Factory — proposed architecture

Build a small orchestration layer that connects approved tools. Keep generation, editing, import and acceptance separate.

1. **Asset Brief:** type, gameplay purpose, silhouette, style, scale, target platform, triangle/texture/LOD budgets, animation requirements and licence requirements.
2. **Concept Stage:** create reference sheets, turnarounds, material references and approved design variants. Keep source prompts and reference provenance.
3. **Generation/Authoring Stage:** route only to approved tools. Each task gets a separate workspace and explicit allowed operations.
4. **Blender Processing Stage:** validate scale/orientation/pivots, clean geometry, create UVs/materials, rig where required, generate LODs and export.
5. **Unreal Intake Stage:** import into a sandbox Content folder, apply naming conventions, configure materials, skeletons, collisions and LODs.
6. **Automated QA Stage:** run static checks and produce preview renders/turntables, animation previews and asset reports.
7. **Visual Review Stage:** compare against the RIFT Art Bible and inspect at actual gameplay camera distance.
8. **Performance Stage:** profile on Android hardware; validate memory, draw calls, overdraw, texture streaming and thermal behavior.
9. **Provenance Stage:** store source, exact versions, licence evidence, prompts, seeds, model/checkpoint hashes, intermediate files and transformation history.
10. **Promotion Stage:** only accepted assets move from generated → validated → approved → production.

The asset factory must never promote generated files directly into production Content without the validation and approval gates.

## Asset budgets — initial targets to benchmark

These are starting budgets for prototypes, not final universal limits. Measure on the actual UE 5.9 renderer and device matrix, then revise.

| Asset category | Initial guidance |
|---|---|
| Hero character | Start with a single skinned mesh and a controlled material count; profile skeletal mesh cost, bones, animation update and shadow cost. Avoid setting a hard triangle limit before measuring the target silhouette and device. |
| Small props | Prefer simple collision and shared materials; use LODs for repeated or distant objects. |
| Environment modules | Reuse modular pieces and material instances; use HLODs/instancing where appropriate for the chosen scene scale. |
| Textures | Use platform-appropriate compression and mipmaps; avoid oversized unique textures. Set per-category resolution budgets after memory profiling. |
| Materials | Minimise expensive translucent layers and unique shader permutations; inspect shader complexity on mobile. |
| Niagara | Limit translucent overdraw, particle counts, dynamic lights and expensive simulation; provide scalable variants. |
| Animation | Validate skeleton/bone count, update rate, animation compression and simultaneous character count. |
| Audio | Compress and stream longer tracks appropriately; avoid loading all music/voice into memory at once. |

## Mobile validation requirements

Every representative asset and scene must be evaluated in the real Android build, not only in the Unreal Editor.

- Compare Mobile Forward and Mobile Deferred using the same scene.
- Record frame time, average and percentile FPS, CPU/GPU time, memory, texture streaming, draw calls, shader complexity, overdraw, load time, package size and thermal behavior.
- Test a sustained session (target 30 minutes) for throttling, memory growth, crashes and touch responsiveness.
- Validate quality presets without changing gameplay rules or competitive visibility.
- Use LODs, instancing, baked lighting where appropriate, texture compression and scalable Niagara systems.
- Avoid assuming desktop-only Lumen/Nanite capabilities are available or appropriate for the Android shipping baseline.

## Automation and provenance requirements

Each accepted asset record should include:

- RIFT asset ID and asset type;
- original source and exact source URL;
- creator/provider and creation date;
- code, tool, plugin, model and checkpoint versions;
- code licence, model-weight licence, asset licence and output terms as separate fields;
- prompt, seed and source image/reference where applicable;
- model/checkpoint hash and generated file hashes;
- Blender project and export settings;
- Unreal import settings and target platform;
- texture dimensions, formats, triangle count, skeleton/bone data, animation clips and LOD count;
- validation results, screenshots/preview renders and Android performance evidence;
- approval state and reviewer.

Never infer commercial rights from a repository's source-code licence alone. Preserve the exact licence text or model card used for the decision.

## Hardware and spending policy

The current development PC was previously audited as Intel i7-12700F, 16 GB RAM and RTX 3060 with 4 GB VRAM. This is sufficient to begin conventional Blender and Unreal work carefully, but it is not a practical local platform for the high-VRAM image-to-3D models listed above. Unreal Editor also needs RAM headroom; avoid launching heavy generation alongside the editor.

- Do not download large model weights or datasets until a candidate is approved and disk/hardware requirements are checked.
- No paid API, subscription, marketplace purchase, cloud GPU or external compute is authorized by this research.
- Any remote generation experiment requires explicit spend approval and a commercial-licence check.
- Do not install a large AI stack merely to prove the pipeline; begin with Blender automation and Unreal import validation.

## Implementation sequence

1. **Prototype baseline:** create the blank UE 5.9 project and Android package first.
2. **One character:** concept → approved base mesh → Blender cleanup/rig → Unreal skeleton/retarget → locomotion and combat animation.
3. **One arena:** modular kit, simple landscape/ground, props, lighting and traversal test.
4. **One effect and audio set:** Niagara hit/ability prototype and licensed/original sound.
5. **Asset validator:** naming, file references, scale, pivot, mesh, material, skeleton, animation, collision and LOD checks.
6. **Android benchmark:** compare renderers and scalable asset variants on real phones.
7. **Expand:** only after the first vertical slice passes visual, gameplay and performance gates.

## Decisions and exclusions

- Unreal Engine 5.9 is the selected engine direction; Godot-specific plugins and pipelines in earlier research are historical and not active recommendations.
- Blender is the primary DCC/automation environment.
- Unreal-native systems are the runtime implementation target.
- AI generation is an optional production accelerator, not a requirement for every asset.

- No tool, model, asset pack, plugin or cloud service is approved for commercial production solely because it appears in this research.

## Source references

- Unreal Engine 5.9 release notes: https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes
- Unreal mobile games: https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-creating-mobile-games
- Mobile rendering modes: https://dev.epicgames.com/documentation/unreal-engine/mobile-rendering-and-shading-modes-for-unreal-engine
- Android scalability/device profiles: https://dev.epicgames.com/documentation/unreal-engine/customizing-device-profiles-and-scalability-in-unreal-engine-projects-for-android
- Unreal editor Python scripting: https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python
- Blender MCP: https://projects.blender.org/lab/blender_mcp
- TripoSR: https://github.com/VAST-AI-Research/TripoSR
- TRELLIS: https://github.com/microsoft/TRELLIS
- TRELLIS.2: https://github.com/microsoft/TRELLIS.2
- Stable Fast 3D: https://github.com/Stability-AI/stable-fast-3d
- Hunyuan3D-2.1: https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1
- JustRigIt: https://github.com/SuddleMercury/justrigit
- Animato: https://github.com/otdnnc/Animato
- Poly Haven: https://polyhaven.com/
- ambientCG: https://ambientcg.com/
- Quaternius: https://quaternius.com/
- Kenney: https://kenney.nl/
- Material Maker: https://github.com/RodZill4/material-maker
- ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5
- AudioCraft: https://github.com/facebookresearch/audiocraft
