# Routing

A request has one primary deliverable. Exact skill names take precedence. Otherwise use the skill descriptions exposed by the host. This is a guide to which skill fits which job, not an installed background process. The kit has 18 skills. It needs no router skill, hidden model call, hook, automatic storage or paid service. The catalog and this document are aids for people. A skill never assumes they are loaded.

## Decision order

1. Identify requested mode. A critique stops at findings. A prompt request yields prompts. A plan stops before generation. For actual execution verify authorization, available tools, destinations and cost limits.
2. Inventory the images actually accessible. Label each as source, master, alternate, change example, overlay, output or crop. Keep creator labels. Never infer that an attachment was consumed by an external model.
3. Choose the narrowest owner below. Include another only if it changes a deliverable. When a host cannot invoke another skill, use its written procedure if accessible or give an explicit next check. Never report an invocation without evidence.
4. Produce one combined answer with a decision first. Separate observations, interpretations and proposed changes. Preserve aspect ratio, negative constraints, protected copy, source identity and creative intent.
5. Return a checkpoint only if another operation depends on it. No state persists by assumption. Ask before exporting or storing private assets.

## Boundary decisions

- reference-image-analyzer explains one image. reference-optimizer selects a subset. multi-reference-composer assigns roles to the retained set. selective-visual-transfer extracts a change demonstrated by another image.
- character-dna-architect specifies one recurring design. character-drift-auditor compares that design across outputs. multi-character-continuity-director handles group blocking, props and continuity.
- ai-image-artifact-detector lists visible defects. photorealism-restoration-specialist designs a repair across multiple regions. natural-skin-and-facial-texture-specialist isolates facial surface quality. Artistic variation alone is not a defect.
- precision-image-edit-architect plans a single edit. image-preservation-auditor compares a completed edit against its brief. physical-realism-and-causality-inspector reasons about effects. complex-edit-planner orders several changes, dependent or independent.
- photographic-look-developer develops a photographic look. visual-instruction-architect designs spatial marks or regions. ai-image-experiment-designer compares methods. image-generation-failure-analyst diagnoses a mismatch and proposes one retry with a changed prompt or settings. Repairing the existing image belongs to photorealism-restoration-specialist.
- When no skill applies, answer normally. For a general photography history question do not request an upload or start an audit.

## Example checkpoint

```json
{
  "source_ids": ["portrait-A", "coat-B"],
  "approved_base": "portrait-A",
  "goal": "ivory coat",
  "protected": ["face", "wordmark", "crop"],
  "allowed_effects": ["fabric hue", "reduced reflected red below chin"],
  "instructions": ["coat-B controls fabric only"],
  "unknown": ["mask support"],
  "status": "planned",
  "next_check": "Compare seam, jawline, logo and background against portrait-A"
}
```

## Combined jobs

These combinations are untested examples.

- Fashion series. character-dna-architect fixes the design, multi-reference-composer assigns the references, multi-character-continuity-director is needed only for a group. After outputs exist use character-drift-auditor for drift. Avoid a gratuitous portrait retouch.
- Overloaded reference set. reference-optimizer proposes a smaller set, multi-reference-composer assigns roles, ai-image-experiment-designer tests one added source. If no runs exist, label the result predicted.
- Change a reflective sign. physical-realism-and-causality-inspector maps reflection and spill, precision-image-edit-architect defines the edit, image-preservation-auditor checks both real and reflected sign. Exact typography is a hard constraint.
- Failed portrait. image-generation-failure-analyst ranks causes, natural-skin-and-facial-texture-specialist targets a demonstrated skin error, image-preservation-auditor reviews a new result only when supplied. Stop if the first finding is simply insufficient resolution.
- Complex scene. complex-edit-planner sequences the changes. visual-instruction-architect can specify an ambiguous location. physical-realism-and-causality-inspector checks dependent shadows. After approval of the first stage carry forward its constraints.

## Evaluation vocabulary

Completion and preservation each receive pass, fail or unknown. A critical error violates a protected requirement or makes the main task unusable. A major error is visible at delivery size and impairs the intended effect. A minor error is localized and tolerable for the stated use. An uncertain observation must name the missing view or comparison. Never average away a critical error. Use the creator’s tolerance over any suggested scoring default.
