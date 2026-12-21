# RIFT WORLD — Game Asset & Production Repository Research

**Research date:** 2026-12-21  
**Scope:** Terrain, foliage, materials/textures, 3D assets, character animation, VFX and audio for an Android-first stylized 3D action game.  
**Status:** Best-effort discovery; candidates are not installed or tested in our project.

## Executive recommendation

Do not build terrain, material authoring, animation retargeting, foliage placement, audio playback or a general 3D editor from scratch. Reuse proven tools and build a RIFT-specific production pipeline around them.

Best initial candidates:
1. Terrain3D for heightmap terrain editing in Godot, subject to an Android benchmark.
2. Material Maker for original procedural PBR material authoring.
3. Poly Haven and ambientCG for CC0 source materials, HDRIs and selected models, with mobile-resolution optimization.
4. Quaternius for prototype characters, props and animation libraries under its current commercial-use asset licence.
5. Godot built-in glTF import and humanoid retargeting as the default character pipeline.
6. Small Godot 4 VFX sample libraries as starting points for combat effects.
7. Godot Sound Manager as an optional audio playback utility.

Use a small curated stack. Do not add all candidates to the project simultaneously.

## Candidate assessment

| Candidate | Purpose and evidence | License / rights | Godot and Android fit | RIFT decision |
|---|---|---|---|---|
| [Terrain3D](https://github.com/TokisanGames/Terrain3D) | Editable heightmap terrain; sculpting, holes, texture painting, up to 32 textures, terrain LOD, foliage instancing and heightmap import. | MIT; preserve notice. | Current v1.1 release supports Godot 4.5–4.8. Mobile support is described as experimental; platform/renderer notes matter. | **TEST FIRST** for a small region and Android device benchmark. |
| [Voxel Tools](https://github.com/Zylann/godot_voxel) | Volumetric terrain with caves, overhangs, tunnels, editable voxel worlds, chunk paging and LOD. | MIT; preserve notice. | Godot 4 C++ module/extension with platform build complexity. Mobile suitability not established for our target. | **DEFER** unless destructible terrain, caves or runtime digging become core gameplay. |
| [Material Maker](https://github.com/RodZill4/material-maker) | Node-graph procedural PBR textures and 3D model painting; exports materials for game engines. | MIT by default unless a file specifies otherwise; inspect bundled community content separately. | Standalone authoring application built with Godot; export maps/materials into our game engine. | **ADOPT AS ART TOOL CANDIDATE** for original stylized stone, metal, fabric, terrain and emissive surfaces. |
| [Foliage3D](https://github.com/caphindsight/Foliage3D) | Procedural trees, bushes, grass, flowers and rocks; terrain-aware placement, chunking, LOD, MultiMesh batching, asynchronous generation. | MIT applies only to its code. Repository explicitly says demo models/meshes/textures/materials and other assets are not licensed for redistribution. | README requires Godot 4.7, GD++ and a C++ toolchain; designed to work with Terrain3D. No Android performance proof found. | **TEST LATER** after Terrain3D; isolate its toolchain and benchmark. Never ship demo assets without separate rights. |
| [Poly Haven](https://polyhaven.com/) and [Public API](https://github.com/Poly-Haven/Public-API) | PBR materials, HDRIs and 3D models; API supports asset discovery and integration. | Assets CC0. API free for commercial use; live API integration requires a small “Powered by Poly Haven” credit and User-Agent identification. | Engine-neutral; download/import through Blender or our asset pipeline. | **ADOPT AS SOURCE LIBRARY**, not a runtime dependency. Downscale high-resolution textures and stylize/adjust to RIFT art direction. |
| [ambientCG](https://ambientcg.com/) | Large library of PBR materials, HDRIs and models. | CC0 1.0; commercial use and inclusion of raw files in games allowed. | Engine-neutral; prepare optimized texture sets for Godot. | **ADOPT AS SECONDARY SOURCE LIBRARY**; record asset IDs and source URLs. |
| [Quaternius](https://quaternius.com/) | Handmade 3D characters, modular environment/prop packs and animation libraries. | Each pack specifies CC0 or Quaternius Asset License (QAL). QAL permits commercial games without attribution but prohibits standalone asset resale/redistribution. | Engine-neutral assets; use glTF/FBX pipeline and validate skeleton/materials. | **ADOPT FOR PROTOTYPE PLACEHOLDERS** and animation coverage; replace/modify hero assets to establish original RIFT identity. Record each pack's exact licence file. |
| [Kenney](https://kenney.nl/) | Broad game asset packs, UI, props, starter kits and prototypes. | Official asset packs commonly CC0; verify each pack page/download. Official Godot starter-kit software has its own repository licence. | Useful for prototype/UI and simple props; many packs have a different visual style from RIFT's target. | **OPTIONAL PROTOTYPE SOURCE**, not a final hero/world art source. Prefer official Kenney pages over unverified mirrors. |
| [Godot Motion Matching](https://github.com/ItsAshn/godot-motion-matching) | Pure GDScript motion-matching locomotion, inertialization, foot/hand IK, jump and landing reactions. | MIT. | README targets Godot 4.7. Requires our own animation library; mobile performance not verified. | **DEFER** until basic locomotion/combat is playable. |
| [GodotAnimGenerator / Kimodo](https://github.com/SifuInTheShell/GodotAnimGenerator) | Prompt-driven humanoid motion generation inside Godot, retargeted into ordinary AnimationLibrary resources. | Multiple licences: plugin/repo code, Kimodo, NVIDIA model weights and Meta Llama-derived text encoder have distinct terms. See its LICENSES.md; legal review required before shipping. | README says active development, Godot 4.7.x; roughly 17 GB VRAM for full GPU setup or about 16 GB system RAM with CPU encoder, around 20 GB disk. Generated motion quality still needs human visual review. | **EXPERIMENTAL / DEFER**. Too heavy and licensing-complex for first production pipeline. |
| [Godot Sound Manager](https://github.com/nathanhoad/godot_sound_manager) | Pooled audio players, music crossfades, UI/local sound routing, GDScript and C# support. | MIT. | Targets Godot 4.6+; simple addon. | **OPTIONAL ADOPT** after engine version is selected; test Android audio focus, memory and voice concurrency. |
| [REEBOO Stylized VFX Free](https://github.com/reeboolabs/reeboo-stylized-vfx-free) | Stylized hit spark, sword slash and pickup sparkle using shaders/GPU particles. | MIT. | Godot 4.4+, tested on Forward+ and Mobile renderer according to project page. | **TEST** for visual baseline and combat prototyping; review/modify to match RIFT art style. |
| [Free Godot 4 VFX](https://github.com/kai777123/godot-4-free-vfx) | Thirteen shader/GDScript effects: fire, explosion, lightning, ice, rain, sword trails, impacts and magic. | MIT according to project page. | Project page reports tests on Godot 4.4.1, 4.7.2 and 4.8 and Forward+, Mobile and Compatibility renderers. | **TEST** as a starter library; profile GPU overdraw and effect counts on Android. |
| [Godot demo projects](https://github.com/godotengine/godot-demo-projects) | Official engine demos/templates, including 3D and TPS examples; useful for learning supported patterns. | Repository demos MIT; individual demo contents should still be checked. | Branches map to Godot versions; use the matching stable branch. | **ADOPT AS REFERENCE**, not as a framework to copy wholesale. |

## Important technical findings

### Terrain choices are not interchangeable
- Terrain3D is a heightmap/mesh terrain editor: a strong fit for mountains, hills, valleys and broad natural surfaces.
- Voxel Tools is for volumetric terrain where tunnels, caves, overhangs or runtime digging/destruction are important.
- RIFT does not currently require Minecraft-style destructible terrain. Start with Terrain3D only if a benchmark shows it performs acceptably on target Android hardware.
- Foliage3D adds vegetation placement and LOD but has a separate GD++/C++ build dependency and its demo art is not licensed for redistribution.

### Materials and asset sources
- Material Maker creates original procedural materials; Poly Haven and ambientCG supply reusable source materials/HDRIs/models.
- Many source assets are high resolution. The production pipeline must generate lower-resolution Android variants, mipmaps, compressed textures and appropriate normal/roughness formats.
- CC0 source assets can still clash visually with our stylized art direction. Use them as raw material, reference or modified props rather than allowing the world to become a mixture of unrelated art styles.

### Character pipeline
- Default exchange format should be **glTF 2.0 / GLB**. Godot recommends glTF; .blend import is also supported by invoking Blender's glTF export, but it requires Blender installed on every workstation importing those files.
- Use Godot's built-in SkeletonProfileHumanoid / BoneMap retargeting before adopting third-party retarget plugins.
- Quaternius animation packs or licensed Mixamo animations may supply prototype movement coverage. Mixamo is a commercial service, not an open-source GitHub project; verify the terms that apply to the exact downloaded assets.
- Motion matching and AI text-to-motion are advanced optional systems, not prerequisites for the first character.

### Audio and VFX
- Sound Manager handles playback orchestration; it does not generate music or sound content.
- Create or license original music, ambience, voice and effects separately. Record per-file licence/provenance.
- Start with small VFX samples and native Godot GPUParticles/shaders. Profile overdraw, transparency and particle counts on physical Android devices.

## Recommended RIFT stack — staged, not all at once

### Stage 0: baseline and proof
- Godot stable version to be selected after engine comparison.
- Blender for modelling, cleanup, rigging and export.
- Use GLB/glTF as the asset handoff format.
- Official Godot demos as implementation references.
- No large-world or asset-store commitments.

### Stage 1: first combat prototype
- One original hero concept and one prototype character model.
- Quaternius or another verified animation pack for temporary locomotion/combat clips.
- Godot built-in humanoid retargeting.
- A small hand-built arena assembled from a consistent modular kit.
- One VFX sample for hit/ability feedback.
- Basic Godot audio buses and placeholder/licensed sound.

### Stage 2: environment/art pipeline
- Material Maker for original PBR materials.
- Poly Haven and ambientCG for selected CC0 surfaces/HDRIs.
- Terrain3D test scene for a small outdoor region; compare mobile renderer and Android device performance.
- Add Foliage3D only if Terrain3D passes and the native build workflow is supportable.
- Quaternius/Kenney as licensed blockout/prop sources, not a substitute for coherent final art direction.

### Stage 3: quality and scale
- Create asset manifest and provenance records (source, exact pack/version, licence, author, date, modifications, resolution).
- Automated GLB import checks, missing-texture checks, scale/orientation/pivot checks, skeleton validation and draw-call/texture budgets.
- Android profiling: frame time, memory, shader compilation, draw calls, overdraw, texture bandwidth and device thermal behavior.
- Evaluate motion matching, AI motion generation, voxel terrain and advanced procedural tools only against a demonstrated need.

## What RIFT should build itself

Build the orchestration and integration layer, not commodity 3D engines:
- RIFT Asset Registry: asset metadata, preview, licence/provenance, versions and approved status.
- RIFT Asset Intake Validator: import, naming, scale, orientation, textures, skeletons, LODs, collisions and mobile budgets.
- RIFT World Recipe system: repeatable biome/region configurations, terrain material palettes, foliage rules, spawn rules and lighting profiles.
- RIFT Art Bible and style validator: approved palettes, silhouette language, material response, VFX readability and consistency.
- RIFT production tasks that ask agents to create, modify, validate and integrate assets through Blender/Godot command-line/editor workflows.

Do not build our own terrain engine, voxel engine, PBR graph editor, general animation retargeter, sound playback manager or 3D modelling application.

## Risks and open questions

- Godot remains a candidate, not a final engine lock. The project hub currently requires a comparable third-person Android benchmark before locking Godot vs Unity.
- Terrain3D mobile support is still described as experimental in its release notes; desktop editor performance is not proof of Android runtime performance.
- Foliage3D has a more involved native build chain; no Android benchmark was found.
- Asset licenses must be checked per pack/file. A repository's MIT licence does not automatically cover its sample models, textures, music or model weights.
- The final art direction is stylized cinematic 3D. Realistic PBR libraries are source material, not the final art style.
- The research is best-effort discovery, not an exhaustive audit of every game-development repository or every asset licence.

## Source references
- Terrain3D: https://github.com/TokisanGames/Terrain3D and https://terrain3d.readthedocs.io/
- Voxel Tools: https://github.com/Zylann/godot_voxel
- Material Maker: https://github.com/RodZill4/material-maker and https://www.materialmaker.org/
- Foliage3D: https://github.com/caphindsight/Foliage3D
- Poly Haven: https://polyhaven.com/ and https://github.com/Poly-Haven/Public-API
- ambientCG: https://ambientcg.com/ and https://docs.ambientcg.com/license/
- Quaternius: https://quaternius.com/ and https://quaternius.com/license
- Kenney: https://kenney.nl/
- Godot Motion Matching: https://github.com/ItsAshn/godot-motion-matching
- GodotAnimGenerator: https://github.com/SifuInTheShell/GodotAnimGenerator
- Godot Sound Manager: https://github.com/nathanhoad/godot_sound_manager
- REEBOO VFX: https://github.com/reeboolabs/reeboo-stylized-vfx-free
- Free Godot VFX: https://github.com/kai777123/godot-4-free-vfx
- Godot demo projects: https://github.com/godotengine/godot-demo-projects
- Godot 3D formats: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html
- Godot skeleton retargeting: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/retargeting_3d_skeletons.html
