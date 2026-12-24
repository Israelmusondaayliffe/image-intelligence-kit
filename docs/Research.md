# Evidence ledger

All 20 records were opened and confirmed by 24 December 2026. Paper abstracts and project descriptions inform design decisions. No implementations or paper results were replicated. Treat all translations into prompting practice as testable proposals. R17 is a model report, R20 is project documentation. No publication status is assumed.

## R01 · [SIA: Selective Image Analogy](https://arxiv.org/abs/2611.33894)

A before/after pair can encode multiple edits. SIA studies choosing a subset for a new target.

**Design implication** · List accepted and rejected differences. A prompt cannot guarantee learned selective transfer.

**Applies to** · selective-visual-transfer

## R02 · [Déjà-VAE: Training-Free Consistent Editing with Pseudo-Invertible Encoders and Latent Back-Projection](https://arxiv.org/abs/2611.32501)

Repeated encoding can change content across edits. Déjà-VAE addresses reconstruction and latent drift.

**Design implication** · Compare to the master after every step. Restarting from a master is a workflow hypothesis, not the paper’s encoder.

**Applies to** · character-drift-auditor, complex-edit-planner

## R03 · [PreserveReward: Reliable Consistency Reward Modeling for Image Editing via Dual-Teacher On-Policy Self-Distillation](https://arxiv.org/abs/2611.34446)

PreserveReward studies consistency assessment for changes unrelated to an instruction.

**Design implication** · Separate preservation from task success. A qualitative checklist is not a learned reward score.

**Applies to** · character-drift-auditor, image-preservation-auditor

## R04 · [Borrow the Style, Follow the Prompt: Progressive Reference-Guided Stylization](https://arxiv.org/abs/2611.27360)

ProStyle studies the tradeoff between reference style and unwanted content.

**Design implication** · Identify texture and palette separately from objects. Test leakage rather than promising disentanglement.

**Applies to** · reference-image-analyzer, selective-visual-transfer, photographic-look-developer

## R05 · [Closer from Afar: Tackling Texture Smearing in Realistic Portrait Restoration](https://arxiv.org/abs/2612.04102)

CloserFace combines facial structure with localized detail for restoration.

**Design implication** · Compare whole portraits and matched crops. Added crops in commercial tools remain an experiment.

**Applies to** · character-dna-architect, photorealism-restoration-specialist, natural-skin-and-facial-texture-specialist, ai-image-experiment-designer

## R06 · [PlaySyn: Mining Creative Patterns for Image Editing Data and Evaluation](https://arxiv.org/abs/2611.40655)

PlaySyn turns editing patterns into briefs with creative intent and preservation requirements.

**Design implication** · Define creative success independently of fidelity. Do not generalize its rankings to other models.

**Applies to** · character-dna-architect, complex-edit-planner, ai-image-experiment-designer

## R07 · [DOMINO: A Cause-and-Effect-Aware Graph-based Agent and Real-World Benchmark for Physically Plausible Multi-Turn Image Editing](https://arxiv.org/abs/2611.39488)

DOMINO tracks physical effects and prior state over multiple edits.

**Design implication** · Maintain a cause-and-effect ledger. A visually plausible inference is not a physics simulation.

**Applies to** · multi-character-continuity-director, ai-image-artifact-detector, physical-realism-and-causality-inspector, complex-edit-planner

## R08 · [Local Background Fitting for Reference-Based Localization of Generative Image Edits](https://arxiv.org/abs/2612.02112)

ReferenceContrast uses local background fitting to localize edits despite incidental differences.

**Design implication** · Allow for alignment and compression. A simple pixel count is a different measurement.

**Applies to** · ai-image-artifact-detector, image-preservation-auditor

## R09 · [Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps](https://arxiv.org/abs/2612.11698)

Revelio studies sparse regeneration within an editor.

**Design implication** · Limit the editable region and inspect the boundary. Prompt wording cannot force sparse token updates.

**Applies to** · photorealism-restoration-specialist, precision-image-edit-architect

## R10 · [C³-Edit: Rethinking Complex Instruction-Guided Image Editing across Scenes, Constraints, and Compositions](https://arxiv.org/abs/2612.16893)

C³-Edit separates scene complexity, constraints and composed operations.

**Design implication** · Map dependencies and test stages against one-pass editing. Extra passes can also introduce drift.

**Applies to** · physical-realism-and-causality-inspector, complex-edit-planner, image-generation-failure-analyst

## R11 · [Multi-Reference Steering of Frozen Image Generators via Learned Feedback and Spatial Composition](https://arxiv.org/abs/2612.14843)

Multi-reference steering studies dropped subjects, spatial composition and feedback.

**Design implication** · Give each input a role and test layouts. No access to internal feedback is assumed.

**Applies to** · reference-image-analyzer, multi-reference-composer, reference-optimizer, multi-character-continuity-director, visual-instruction-architect, image-generation-failure-analyst

## R12 · [Distortion-Aware Inversion for Training-Free High-Resolution Editing](https://arxiv.org/abs/2612.08955)

Distortion-aware inversion examines distortion before high-resolution reconstruction. It finds that an editor's own distortion can be approximated by running the same editor with an instruction that changes nothing.

**Design implication** · Check geometry before enlarging and inspect native detail afterward. Upscaling does not prove recovery. A no-op run of the same editor can serve as an optional baseline when auditing an edit.

**Applies to** · photorealism-restoration-specialist, natural-skin-and-facial-texture-specialist, image-preservation-auditor

## R13 · [VPEBench: The Image Plane Is an Instruction Surface for Image Editing](https://arxiv.org/abs/2612.17461v2)

VPEBench evaluates 742 cases across 17 tasks, including instruction marks and their removal. Its README reports that sending two images, a clean source plus a separate marked one, scored 0.144 lower on aggregate, on a 0 to 4 scale over its original 10 models, than one image with the mark burned in. No per-model split of that figure was found.

**Design implication** · Default to one image with the marks drawn on it and keep the clean original for checking and retries. Its README reports that a clean source plus a separate marked image scored 0.144 lower on aggregate (0 to 4 scale, its original 10 models). No per-model split was found, so the best arrangement may still vary by model. Grade the edit and marker cleanup separately.

**Applies to** · reference-optimizer, precision-image-edit-architect, visual-instruction-architect, ai-image-experiment-designer, image-generation-failure-analyst

## R14 · [PointLUT: Point-Conditioned Flow Matching for 3D LUT-Based Photorealistic Style Transfer](https://arxiv.org/abs/2612.21456)

PointLUT explores reference-driven photorealistic color transfer using a three-dimensional lookup table.

**Design implication** · Try a color-only adjustment first. Spatial lighting and grain require separate treatment.

**Applies to** · selective-visual-transfer, photographic-look-developer

## R15 · [When Controls Collide: Conflict-Aware Timestep Scheduling for Multi-Condition Text-to-Image Generation](https://arxiv.org/abs/2612.20884)

ComSched investigates competing control signals during generation.

**Design implication** · Flag contradictory guidance before submission. A skill cannot schedule internal denoising steps.

**Applies to** · multi-reference-composer, reference-optimizer, image-generation-failure-analyst

## R16 · [FaithfulEdit: Faithful, Fast, and Training-free Source-to-Target Image Editing via Schrödinger Bridge Transition](https://arxiv.org/abs/2612.20373)

The abstract calls the method FaithEdit. It studies retaining source information while editing relevant regions.

**Design implication** · Define protected regions and compare outside them. Pixel equality needs independent measurement.

**Applies to** · photorealism-restoration-specialist, precision-image-edit-architect, image-preservation-auditor

## R17 · [Qwen-Image-2.1: A General, Fast, and Strong Open Image Generation Foundation Model](https://arxiv.org/abs/2612.18943)

Qwen-Image-2.1 documents an image model and its training and efficiency design.

**Design implication** · Keep vendor and version records separate. A technical report is not a hosted feature or pricing guarantee.

**Applies to** · No skill. Background on reading model reports.

## R18 · [GIE-Bench: Towards Grounded Evaluation for Text-Guided Image Editing](https://arxiv.org/abs/2505.11493)

GIE-Bench evaluates correctness and preservation separately.

**Design implication** · Use two verdicts. A local rubric has not inherited the benchmark’s validation.

**Applies to** · ai-image-artifact-detector, image-preservation-auditor, ai-image-experiment-designer

## R19 · [MOSAIC: Multi-Subject Personalized Generation via Correspondence-Aware Alignment and Disentanglement](https://arxiv.org/abs/2509.01977)

MOSAIC studies alignment and separation of multiple personalized subjects.

**Design implication** · Track subject-specific traits and swaps. Never infer real-world identity from resemblance.

**Applies to** · multi-reference-composer, character-dna-architect, character-drift-auditor, multi-character-continuity-director

## R20 · [CanvasComposer - Personalized Group Photo Generation via a Multi-Reference Canvas](https://snap-research.github.io/canvascomposer/)

CanvasComposer places subjects on a shared canvas with separate layers.

**Design implication** · Plan blocking and occlusion explicitly. A text brief does not create editable layers.

**Applies to** · multi-character-continuity-director
