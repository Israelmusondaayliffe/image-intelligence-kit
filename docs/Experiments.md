# Four experiment designs

These four designs are untested plans. None has been run and no result is reported. Use approved assets only. Nothing here asks for a tool submission.

## Shared controls

Predeclare the model, version, surface, format, resolution, source files, reference order, prompt, budget and stopping rule. Save every attempt, including failures. Randomize display order for review and keep condition labels separate. Match settings where supported. Repeats on the same person are not independent subjects. Report subject-level paired differences, failures and disagreement. Use one score sheet with a row per output and the columns each design names. Do not substitute a total for a failed protected requirement.

## Character drift · character-drift-auditor and image-preservation-auditor

Two characters × two workflows × three stages = 12 edits. A uses the preceding edit. B starts from the original each time with cumulative instructions. Match the intended state at each stage. Change clothing color, add a necklace, then edit a background object. Compare the same stages for facial geometry, skin, anatomy, untouched content and requested completion. Prefer the master approach only if preservation improves without losing an approved change. This also changes instruction length. Teach how a visually attractive edit can still be wrong.

Example prompt for the last master-based stage

```text
Starting from the original portrait, change the shirt to navy, add a fine silver necklace and turn the vase behind the subject pale green. Preserve the original facial geometry, expression, hair, pose, skin texture, lighting, framing and all other objects.
```

## Global and local texture · natural-skin-and-facial-texture-specialist and ai-image-experiment-designer

Three portraits × two conditions × two attempts = 12 edits. A receives the target and a whole, higher-quality same-character reference. B adds cheek, forehead and eye-area crops from that reference. Compare at full frame and native scale. Rate identity, pore variation, continuous shading, gloss control and unaffected areas. Look for better texture on at least two subjects with no loss of identity or preservation. More files and more detail change together. Teach the difference between plausible texture and aggressive sharpening.

```text
Edit the first image to restore natural photographic facial texture while preserving the exact identity and facial structure of the subject. The additional images are references for the same character, not instructions to alter the composition.

Correct excessive skin smoothing, artificial surface gloss, waxy tonal transitions and unnaturally uniform texture. Restore subtle variation in pore visibility, fine facial hairs, natural creases and localized skin coloration appropriate to the existing lighting and camera distance.

Preserve the original facial proportions, eye shape, nose, lips, jawline, age, skin tone, expression, hairstyle, body proportions, clothing, pose, camera perspective, lighting direction, background and framing.

Do not beautify, reshape, sharpen aggressively, exaggerate freckles, introduce uniformly distributed pores or apply artificial grain as a substitute for skin texture.
```

## Preservation boundary · precision-image-edit-architect and image-preservation-auditor

Three portraits × two generative approaches × two attempts = 12 generated edits. A uses the prompt alone. B adds a bounded mask. Derive six C composites from B and the original without new generations. Record the boundary and permitted light spill before review. Evaluate color, folds, identity, texture, background and seams. Favor better preservation only when color completion holds. Require exterior pixel equality for lossless C outside the approved region. C depends on B. Teach when a conventional composite is preferable.

```text
Change only the color of the subject's existing garment to a muted forest green.

Preserve its exact material, weave, stitching, folds, seams, fit, thickness, silhouette and interaction with the subject's body. Retain the original illumination, fabric shading, highlights and contact shadows.

The subject's face, identity, facial proportions, skin texture, natural asymmetry, body proportions, hairstyle, expression, pose, hands, accessories, background, camera perspective, framing and photographic characteristics must remain unchanged.

Do not regenerate, retouch, beautify, sharpen, smooth or reinterpret any unrelated area. Preserve the original photograph outside the garment and any immediately adjacent region where the requested color change necessarily affects reflected light.
```

## Reference saturation · reference-optimizer and ai-image-experiment-designer

Two characters × three input sets × two attempts = 12 generations. A uses one master. B adds an alternate facial angle and a full-body view. C uses all six valid references. Only run when the chosen surface supports all sets. Rate identity, anatomy, texture, photographic authenticity, framing and leakage. Favor the smallest set that matches or beats the larger sets for each character, with no identity or leakage failure. Diversity changes along with count. A follow-up should vary one reference at a time. Teach why coverage matters.

```text
Create a candid, photorealistic environmental portrait of the character established by the supplied reference imagery, photographed while standing beside a large street-facing café window on an overcast afternoon.

Use an eye-level camera position, natural perspective equivalent to a 50mm full-frame lens, and a vertical 3:4 composition framed from the waist upward. The character wears a simple charcoal cotton shirt, with one hand resting naturally against the window frame and the other relaxed at their side. Their expression is quietly attentive, as though someone standing beside the camera has just spoken to them.

Preserve the character's established identity, facial geometry, natural asymmetry, age, skin tone, distinguishing facial features, body proportions and hair characteristics.

Maintain realistic skin texture appropriate to the camera distance, subtle regional variations in coloration, natural tonal transitions and physically coherent illumination. Avoid cosmetic beautification, artificial skin gloss, excessive sharpening, uniform pore patterns and exaggerated background blur.

The supplied references establish character identity and physical appearance. Do not reproduce their original clothing, backgrounds, camera angles, expressions or lighting unless explicitly required by this description.

The resulting image should depict the same recognizable person in a genuinely new photographic situation.
```

Combined planned budget is 48 generated outputs plus six derived composites. No budget is authorized by this plan. A pilot supports a local choice, not a universal model ranking.
