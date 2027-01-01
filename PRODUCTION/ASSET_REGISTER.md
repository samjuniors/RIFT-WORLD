# RIFT WORLD — Asset and Plugin Register

Use this register before creating or adding content. Record every adopted external asset, plugin, model, pack or service. Search existing project content and the user's owned libraries first.

## Selection rules
1. Existing project asset or plugin.
2. User-owned library / Fab library.
3. Suitable free resource with clear licence and provenance.
4. Existing Unreal Engine 5.9 built-in feature/plugin.
5. Adapt an existing resource.
6. Create a new asset only when the gap is demonstrated.

Never buy, subscribe, start paid compute or accept a paid licence without explicit user approval. No ComfyUI. Do not add dependencies without a concrete requirement.

## Register

| ID | Slice | Asset/plugin | Type | Source/library | Licence/provenance | UE 5.9 compatibility | Cost | Dependencies | Decision/status | Validation |
|---|---|---|---|---|---|---|---|---|---|---|
| A-0001 | S0 | Existing project inventory | Baseline | Local project | Project-owned; verify | To verify | None | None | Pending audit | Pending |
| A-0002 | S1 | Humanoit | Browser-based character authoring/editor candidate | https://humanoit.dev/editor.html ; https://github.com/azakhary/humanoit | Mixed licensing. MIT applies to original code/docs/Companion and specified Soft Porcelain texture maps; most character models/data/artwork/media have separate publisher/OpenRigLogic terms. SAFE-Hair photo-generation use is restricted to internal non-commercial research. Review current LICENSES.md and the exact asset terms before any commercial use. | Not yet verified in UE 5.9. GLB/GLTF export is available; test import, skeleton, skinning, materials, hair, clothing and animation/retargeting in an isolated Unreal test project. | No purchase or paid service approved; editor availability does not imply all content/features are free. | Browser editor; optional local Companion/native tools and separate optional MCP integration. Do not add either until needed and approved. | Research candidate only; do not install into the RIFT project or adopt exported content for production yet. | Pending one-character export/import/licence validation on the development PC. |

## Research record template
For each candidate, record:
- Candidate name and exact version.
- Link/source and date checked.
- Whether already owned, free or paid.
- Licence and commercial-use/redistribution terms.
- UE 5.9 compatibility evidence.
- Asset quality and suitability for RIFT WORLD.
- Dependencies and maintenance status.
- Performance/memory implications.
- Integration effort and required modifications.
- Alternatives considered and selection reason.
- Import/integration test and final status.

## S1 character-tool research — Humanoit

**Purpose:** Evaluate Humanoit as an optional character-authoring tool for body/face shaping, hair grooming, garment design, posing and preview. It is a candidate for the S1 character pipeline, not a replacement for Unreal's production rigging, animation, retargeting or gameplay systems.

**Potentially useful exports:** Editable `.humanoit` project, rigged GLB, neutral animation-rig GLB with selected clips, OBJ, measurements CSV, viewport PNG and character-sheet PNG. Export availability does not establish production compatibility or commercial-use rights.

**Licensing gate:** The repository's MIT licence does not cover all bundled character content. Models, rig data, textures and media may be governed by separate publisher/OpenRigLogic terms. SAFE-Hair photo-based generation is restricted to internal non-commercial research. Before using any exported character, clothing, hair, texture or rig in this commercial game, verify the exact asset's licence, attribution, redistribution and commercial-use terms. Do not infer that an export is commercially cleared because the editor is open source.

**Controlled evaluation (not yet started):**
1. On the development PC, review the current official README, editor guide, browser/Companion/MCP guide and LICENSES.md.
2. Check whether the hosted editor alone is sufficient; avoid installing the optional Companion or MCP unless a concrete workflow gap is demonstrated.
3. Create or select one test character using only content with clear permitted terms.
4. Export a rigged GLB and, if available, a neutral rig/animation export.
5. Import into a separate Unreal Engine 5.9 test project/folder—not the live RIFT gameplay content.
6. Validate skeleton hierarchy, skin weights, deformation, materials/textures, hair, garments, scale, animation clips, retargeting and performance.
7. Record exact versions, asset provenance, licence evidence, limitations and test results. Promote to production only if the commercial licence and UE pipeline both pass.

**Official references**
- Editor: https://humanoit.dev/editor.html
- Source and README: https://github.com/azakhary/humanoit
- Editor guide: https://github.com/azakhary/humanoit/blob/main/docs/editor.md
- Licence inventory: https://github.com/azakhary/humanoit/blob/main/LICENSES.md
- Browser, Companion and MCP guide: https://github.com/azakhary/humanoit/blob/main/docs/browser-and-mcp.md

**Current decision:** Keep Humanoit on the S1 research shortlist. No installation, MCP pairing, paid provider, character-content adoption or production integration is authorized by this evaluation entry.
