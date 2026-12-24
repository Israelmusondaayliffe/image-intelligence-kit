# Image Intelligence Kit

Image Intelligence Kit gives your AI assistant 18 skills for working with AI images. They read references, keep characters consistent, plan and check edits, find defects and work out why a result missed, in Claude Code, Codex and Antigravity. The kit writes plans, prompts and findings. Your own image tool makes the images.

## Best use cases

Each skill works alone. These are common jobs and the skills that fit them, in a sensible order. The orders are suggestions and were not tested as chains.

- **Fix a portrait that looks fake.** Start with [ai-image-artifact-detector](#ai-image-artifact-detector) to list what is wrong. Then use [photorealism-restoration-specialist](#photorealism-restoration-specialist) to plan the repairs in order. If only the skin is wrong, go straight to [natural-skin-and-facial-texture-specialist](#natural-skin-and-facial-texture-specialist).
- **Change one thing and prove nothing else moved.** Use [precision-image-edit-architect](#precision-image-edit-architect) to write the edit. Run the edit in your image tool. Then give the original and the result to [image-preservation-auditor](#image-preservation-auditor). For exact proof, add [the optional pixel tool](#the-optional-pixel-tool).
- **Keep one character the same across many images.** Use [character-dna-architect](#character-dna-architect) to write the character sheet. After you have images, use [character-drift-auditor](#character-drift-auditor) to find where the look changed. For two or more characters in one scene, use [multi-character-continuity-director](#multi-character-continuity-director).
- **Combine several reference images.** If you have too many, use [reference-optimizer](#reference-optimizer) to cut the set down. Then use [multi-reference-composer](#multi-reference-composer) to give each image one job and get one prompt. If you want only one change from a before and after pair, use [selective-visual-transfer](#selective-visual-transfer).
- **Do a big edit with several parts.** Use [complex-edit-planner](#complex-edit-planner) to put the changes in order with a check after each step. Add [visual-instruction-architect](#visual-instruction-architect) when a location is hard to describe in words, and [physical-realism-and-causality-inspector](#physical-realism-and-causality-inspector) when a change affects shadows or reflections.
- **Find out why a generation failed.** Use [image-generation-failure-analyst](#image-generation-failure-analyst) to rank the likely causes and get one small retry. If you want to know whether a trick really helps, use [ai-image-experiment-designer](#ai-image-experiment-designer) to set up a fair comparison.
- **Match the look of an image you like.** Use [reference-image-analyzer](#reference-image-analyzer) to break the image down. Use [photographic-look-developer](#photographic-look-developer) to turn its color and tone into grading steps or prompt wording.

## Install

Claude Code 2.1.275 or later, typed in the chat box:

```
/plugin install image-intelligence-kit --marketplace Israelmusondaayliffe/image-intelligence-kit
```

Older Claude Code versions use two lines:

```
/plugin marketplace add Israelmusondaayliffe/image-intelligence-kit
/plugin install image-intelligence-kit@image-intelligence-kit
```

Codex: paste these two commands into Codex and let it run them.

```
codex plugin marketplace add Israelmusondaayliffe/image-intelligence-kit
codex plugin add image-intelligence-kit@image-intelligence-kit
```

Antigravity: clone this repo, then run `agy plugin install <repo folder>`.

## How to use it

1. Attach your images, if you have them. Say which is which, for example original, edit or reference.
2. Ask in plain words. A skill starts when your request fits it.
3. Or name the skill you want.

How to name a skill in each app:

| App | How to name a skill | Example |
| :-- | :-- | :-- |
| Claude Code | `/image-intelligence-kit:<skill>` | `/image-intelligence-kit:image-preservation-auditor` |
| Codex | `$<skill>` | `$image-preservation-auditor` |
| Antigravity | Say its name in your request | `Use image-preservation-auditor on these two images.` |

Codex CLI 0.176 and later matches skills by name by default. In Codex, naming the skill is the most reliable way to start it, for example `$image-preservation-auditor`.

A good request includes:

- What you want, and whether you want findings only, a plan or a prompt.
- What must not change.
- For a failed result, the prompt and settings you used.
- Your image tool and how many generations you can spend, if that matters.
- The size the final image will be seen at, for quality checks.

You can also describe an image in words. The skill then works from your description and marks what it could not see.

For example, attach the original image and the edited one, then ask:

```text
I asked to change only the coat color. Compare the two images. Did the edit work, and what else changed? Mark anything you cannot see clearly.
```

The image-preservation-auditor skill answers with two verdicts. One says whether the coat color changed as asked. The other says what else changed, such as a shifted door latch or a blurred logo. It ends with one decision: accept, repair or revert.

## The skills

| Job | Skill | Use it to |
| :-- | :-- | :-- |
| References | [reference-image-analyzer](#reference-image-analyzer) | Break one reference image into a brief you can reuse to recreate its look. |
| References | [multi-reference-composer](#multi-reference-composer) | Give each reference image one job and write a single prompt that combines them. |
| References | [reference-optimizer](#reference-optimizer) | Cut a reference set down to the images that help, and plan a test of whether more would help. |
| References | [selective-visual-transfer](#selective-visual-transfer) | Take only the changes you choose from a before and after pair, or a style source, and apply them to a new image. |
| Characters | [character-dna-architect](#character-dna-architect) | Write a reusable guide that keeps one character the same across images. |
| Characters | [character-drift-auditor](#character-drift-auditor) | Find where a character changed between versions, and decide whether to repair or restart. |
| Characters | [multi-character-continuity-director](#multi-character-continuity-director) | Keep each character, outfit and interaction steady across a group scene or a sequence. |
| Defects and repair | [ai-image-artifact-detector](#ai-image-artifact-detector) | List the visible defects in one image and say why each matters. |
| Defects and repair | [photorealism-restoration-specialist](#photorealism-restoration-specialist) | Plan careful repairs for a photo that looks synthetic, without losing what already works. |
| Defects and repair | [natural-skin-and-facial-texture-specialist](#natural-skin-and-facial-texture-specialist) | Check skin and facial texture in a portrait and plan local fixes. |
| Edits | [precision-image-edit-architect](#precision-image-edit-architect) | Write one controlled edit and name everything it must not touch. |
| Edits | [image-preservation-auditor](#image-preservation-auditor) | Compare an original and its edit, and report what changed beyond what you asked for. |
| Edits | [physical-realism-and-causality-inspector](#physical-realism-and-causality-inspector) | Work out what else must change when one thing changes, such as shadows and reflections. |
| Edits | [complex-edit-planner](#complex-edit-planner) | Split a big edit into ordered steps with a check and a way back after each. |
| Look and marking | [photographic-look-developer](#photographic-look-developer) | Turn a photographic look into grading steps or prompt wording. |
| Look and marking | [visual-instruction-architect](#visual-instruction-architect) | Design marks on an image that show where to edit, and check they are gone afterward. |
| Tests and failures | [ai-image-experiment-designer](#ai-image-experiment-designer) | Design a fair comparison of prompts, models or settings on a fixed budget. |
| Tests and failures | [image-generation-failure-analyst](#image-generation-failure-analyst) | Rank the likely reasons a result missed your goal and plan one small retry. |

Each entry below has the same parts. The example requests are the ones used in the live tests. Four were reworded to say "attached image" where the test used a file name.

### References

#### reference-image-analyzer

Reads one reference image and writes down its framing, light, palette, texture and type, so you can describe it or recreate it.

- **When to use it.** You ask what makes an image work, or you want a style breakdown or a recreation prompt from a single picture.
- **What to give it.** The image and what you plan to use it for. From a description alone you get a provisional brief with the unchecked parts marked.
- **What you get back.** A brief you can reuse, a list of what is visible and what is a guess, and one recreation prompt if you want it. It does not name an exact camera or lens from looks alone.
- **Instead or next.** For several references in one scene, use [multi-reference-composer](#multi-reference-composer). To put its color grade on another image, use [photographic-look-developer](#photographic-look-developer).

```text
Break down the attached image so I can recreate this look from scratch. What am I actually seeing in the framing, light and colors?
```

#### multi-reference-composer

Decides which reference image controls which feature, then writes one prompt that combines them into a single scene.

- **When to use it.** You want photo A for the face, B for the outfit and C for the background, or your references blend together or get ignored.
- **What to give it.** Your references in upload order, the scene you want, and which image should control what. Short labels such as A, B and C help.
- **What you get back.** A map of which image controls which feature and what each must leave out, any conflicts still open, the upload order, one prompt to copy and one thing to inspect per image.
- **Instead or next.** To cut down a pile of references first, use [reference-optimizer](#reference-optimizer). For several recurring characters, use [multi-character-continuity-director](#multi-character-continuity-director).

```text
I have three photos for one picture. Photo A is my model, B is a checked wool coat on another woman, C is a rainy street. Which photo should control what, and what prompt do I use so B's face doesn't sneak in?
```

#### reference-optimizer

Picks the smallest set of reference images that still covers what matters, and plans a test of whether adding one more helps.

- **When to use it.** You have too many references or near duplicates, or an image you could drop is leaking details you don't want.
- **What to give it.** The candidate images, the features that matter and any image that must stay. Without the files you get a selection worksheet only.
- **What you get back.** Keep, crop, reserve and exclude lists with a reason for each, the gaps that remain, the upload order and a comparison of the small set against one challenger. These are predictions until you run the comparison.
- **Instead or next.** Once the set is chosen, use [multi-reference-composer](#multi-reference-composer) to give each image its job. Use it too when a reference that must stay bleeds into the wrong feature.

```text
I'm uploading six reference photos of one character and results keep getting muddled. A front, B front again slightly blurry, C side view, D nearly the same as A, E in a different uniform, F close-up of the embroidered cuff. Which should I keep?
```

#### selective-visual-transfer

Takes only the changes you choose from a before and after pair, or from a style image, and applies them to a different image.

- **When to use it.** You want an effect, material or treatment on your own picture without the rest of the source coming along.
- **What to give it.** The before image, the after image and your target, and which changes you want and which you don't. With one style image it describes what is visible and does not claim to know what was changed.
- **What you get back.** A list of the differences marked transfer, protect or undecided, a prompt written for your target, the details to protect and a check for each change you rejected.
- **Instead or next.** For a whole-frame color grade or film look, use [photographic-look-developer](#photographic-look-developer).

```text
I have a before and after where the coat went from suede to satin and the light went from noon to dusk. I want only the satin finish on the coat in my own photo, which has to stay at noon. How do I ask for that?
```

### Characters

#### character-dna-architect

Writes a reusable character sheet for one fictional character or a consented portrait, from references or a written design.

- **When to use it.** You want a consistent character, a character bible, or a description to reuse across images.
- **What to give it.** Approved reference views or a written brief, the medium, and what is allowed to change from scene to scene.
- **What you get back.** A short paragraph to reuse in prompts, a list of what is fixed, what changes by scene and what is unknown, a plan for the views still missing and a review checklist. It leaves unseen features unspecified.
- **Instead or next.** After you have images, use [character-drift-auditor](#character-drift-auditor) to check them against the design.

```text
I'm starting a comic. My courier has a notch in the left eyebrow, a narrow triangular fringe and a copper jacket. Write the reference sheet that keeps the character the same in every panel.
```

#### character-drift-auditor

Compares new images of a character with the approved design and finds where the look changed.

- **When to use it.** A face, hair or outfit drifted across versions, or you need to decide between keeping, repairing and restarting.
- **What to give it.** The approved master, at least one new version, the changes you asked for and the order the versions were made, if you know it. Without a master it lists differences and does not say which is right.
- **What you get back.** A version by feature table with location, severity, confidence and the first confirmed change, plus one repair instruction and a call to keep, repair locally or restart from the last approved image. A hidden feature is marked unchecked, not passed.
- **Instead or next.** This skill covers the character only. For scenery and everything else in an edit, use [image-preservation-auditor](#image-preservation-auditor).

```text
Four versions of my comic courier. Master has a notch in the left eyebrow. V1 has it. V2 is a profile, brow hidden. V3 faces front and there's no notch. V4 front, no notch, jacket now blue as I asked. Where did the character start to change and should I restart?
```

#### multi-character-continuity-director

Keeps two or more characters, their clothes, props and positions steady in a group scene or across a sequence of frames.

- **When to use it.** Characters swap features, props change hands, or a cast must stay distinct from shot to shot.
- **What to give it.** Cast references or descriptions, the frame order, what happens in each frame, and what is fixed or allowed to change. For video, give extracted frames if your assistant cannot read video.
- **What you get back.** A card for each character, a map of who stands where, a row per frame tracking who holds what, scene prompts if you ask for them and the corrections to make first.
- **Instead or next.** For one character's design sheet, use [character-dna-architect](#character-dna-architect). For the physical effects of an edit, use [physical-realism-and-causality-inspector](#physical-realism-and-causality-inspector).

```text
Three frames, two cyclists. Ana in cream with gloves hands a red helmet to Ben in green with glasses. Plan the frames so the helmet, gloves and glasses stay with the right person.
```

### Defects and repair

#### ai-image-artifact-detector

Finds the visible defects in one image and explains what each one costs you.

- **When to use it.** You ask what looks off, fake or artificial about a picture, or you want a quality review before delivery.
- **What to give it.** One image, the medium, the size it will be seen at and what you intended. Fine texture needs a full-size file. A thumbnail supports only a composition review.
- **What you get back.** A short verdict and a defect list with location, evidence, severity, another possible explanation such as compression, the smallest fix and what to look at again. It ranks up to three repairs unless you ask for everything, and says so when the image is clean. It never says whether an AI made the image.
- **Instead or next.** To plan the repairs, use [photorealism-restoration-specialist](#photorealism-restoration-specialist). To compare against an original, use [image-preservation-auditor](#image-preservation-auditor).

```text
Something about the attached image feels fake to me. What's wrong with it? Just tell me the problems, don't fix anything.
```

#### photorealism-restoration-specialist

Plans careful repairs for an existing photo that looks synthetic, and keeps the details that already work.

- **When to use it.** You want to keep this exact picture and fix it, with a repair order and edit prompts.
- **What to give it.** The photo, what it is for, what you like and want kept, and any defects you already noticed.
- **What you get back.** A keep list, repairs in order with broken shapes and contact before light, surface and texture, a separate prompt for each needed edit and a point to stop or roll back. Until you share a result, the plan is labeled untested.
- **Instead or next.** For a defect list only, use [ai-image-artifact-detector](#ai-image-artifact-detector). For skin only, use [natural-skin-and-facial-texture-specialist](#natural-skin-and-facial-texture-specialist). To change the prompt for a new generation, use [image-generation-failure-analyst](#image-generation-failure-analyst).

```text
My flash portrait came out looking synthetic. The hoop earring is fused to the jaw, the wall tiles bend and one cheek looks like plastic. I like the harsh flash and crooked framing. Plan the repairs in order.
```

#### natural-skin-and-facial-texture-specialist

Checks how skin and facial texture look in a portrait and writes a small local fix.

- **When to use it.** Skin looks waxy, plastic, airbrushed or over-sharpened, and the rest of the portrait should stay as it is.
- **What to give it.** The whole portrait and the size it will be viewed at. Full-size crops of the same image help. The face must be large enough in the frame to judge.
- **What you get back.** A map of the affected areas, a keep list, one targeted repair prompt and a side by side crop check. It tells you when the file cannot support real detail, and it will not invent freckles, grain or a new face shape.
- **Instead or next.** For repairs beyond the face, use [photorealism-restoration-specialist](#photorealism-restoration-specialist).

```text
In this close-up portrait one cheek looks like wax. Everything else is fine. How do I get real skin back there without changing her makeup or adding freckles? It's a full-size file, face fills the frame.
```

### Edits

#### precision-image-edit-architect

Writes one controlled edit and names everything it must not touch.

- **When to use it.** You want to change only one thing, such as a color, an object or an area, or you want masking advice or a local edit prompt.
- **What to give it.** The image or an exact description of the scene, the change, any exceptions, your editor if you have one and how exact the result must be.
- **What you get back.** The method and why, chosen from prompt only, a selection, a plain tonal adjustment or pasting back from the original. Then selection notes, one edit prompt to copy and two checks, one for the change and one for side damage.
- **Instead or next.** After the edit, use [image-preservation-auditor](#image-preservation-auditor) to check the result. For several edits that depend on each other, use [complex-edit-planner](#complex-edit-planner).

```text
In the attached image I want the coat to be ivory and nothing else to change. Write me the edit prompt.
```

#### image-preservation-auditor

Compares an original with its edited version and reports whether the requested change worked, separately from what else changed.

- **When to use it.** You ask whether anything else changed, or you need proof that protected areas are untouched.
- **What to give it.** The original, the edit, what you asked for and what must not change. Without the request it lists differences only. Without both images it gives no preservation verdict.
- **What you get back.** A list of changes sorted into intended, necessary, unwanted and uncertain, two verdicts, the limits of what it could see and one decision, accept, repair or revert. For exact proof it can use [the optional pixel tool](#the-optional-pixel-tool). It may suggest a control run that costs one generation, and runs it only if you say yes.
- **Instead or next.** For one image with no original, use [ai-image-artifact-detector](#ai-image-artifact-detector). For a character across versions, use [character-drift-auditor](#character-drift-auditor).

```text
I asked an editor to change only the coat color to blue. The first attached image is before, the second is after. Did it work, and did anything else change?
```

#### physical-realism-and-causality-inspector

Works out what else must change when one thing in a scene changes, such as shadows, reflections, contact and weight, in one image or across frames.

- **When to use it.** You are planning a removal, an addition or a move, or an edit looks physically wrong.
- **What to give it.** The scene or a before and after pair, the change, any special rules of your world if it is not realistic, and earlier frames if there are any.
- **What you get back.** The chain of effects in order, a checklist of affected areas, the effects to leave alone, one bounded correction instruction and what one view cannot settle.
- **Instead or next.** To order many unrelated edits, use [complex-edit-planner](#complex-edit-planner).

```text
I'm removing a lit table lamp that stands beside a mirror. There's also a window on the other side. What else in the room has to change so it still looks right?
```

#### complex-edit-planner

Splits a big edit into ordered steps, each with a check and a way back.

- **When to use it.** You want several changes to one image, related or not, or a long edit keeps drifting.
- **What to give it.** The starting image, the result you want, what must stay the same, what your editor can do and how many generations you can spend.
- **What you get back.** An ordered plan with one prompt per stage, a check to pass before moving on, the image to return to if a step fails and the most renders it plans to use. If the budget is too small, it offers the best part of the job that fits.
- **Instead or next.** For one focused change, use [precision-image-edit-architect](#precision-image-edit-architect). To find out why an earlier attempt failed, use [image-generation-failure-analyst](#image-generation-failure-analyst).

```text
I need to move a seated runner from a gym to a park, stand her up, give her a jacket and keep the shirt logo exact. I can pay for four generations. What order do I do it in?
```

### Look and marking

#### photographic-look-developer

Turns a photographic look, such as a film stock feel, a color grade or a print style, into grading steps or prompt wording without changing the scene.

- **When to use it.** You want an image to match a reference in color and tone.
- **What to give it.** The image to grade, a look reference if you have one, the medium and any delivery limits. Name your editing tool if you want steps written for it.
- **What you get back.** A look recipe, a list of what to preserve, steps for your tool if it is known, a generation prompt if you want one, and the spots to check such as skin, neutral objects and shadows. It explains when a look needs a different light, which grading cannot give.
- **Instead or next.** To move materials, wardrobe or other content, use [selective-visual-transfer](#selective-visual-transfer).

```text
I want my daylight cafe portrait to have a muted faded print look. I don't want to regenerate it, just grade it. What do I adjust?
```

#### visual-instruction-architect

Designs the arrows, outlines and other marks you draw on an image to show an editor where a change goes, and the checks that confirm the marks are gone afterward.

- **When to use it.** Words alone leave the location unclear, or your guide marks keep showing up in the result.
- **What to give it.** The clean original or a description of the layout, the change you want, your editor, and your marked copy if you already made one.
- **What you get back.** A legend with one meaning per mark, drawing instructions, which image to send, the same instruction in plain words, an edit prompt and cleanup checks. Marks go on a copy. The clean original stays untouched.
- **Instead or next.** To decide which photo controls which feature, use [multi-reference-composer](#multi-reference-composer).

```text
The editor keeps moving the wrong vase. There are three on the shelf. How should I draw on the picture to show which one to move and where, without the arrows ending up in the final image?
```

### Tests and failures

#### ai-image-experiment-designer

Designs or reads a fair comparison between image methods, prompts or settings, with a fixed budget and a decision rule set before you look at results.

- **When to use it.** You ask which approach works better, or whether a trick really helps.
- **What to give it.** The decision you need to make, the methods to compare, the subjects you have, your generation limit and what counts as better. To read finished results, give every output and its settings, failures included.
- **What you get back.** A run table, the fixed prompt, the budget, a score sheet, the decision rule, what is excluded and the limits of the conclusion. It spends no credits.
- **Instead or next.** For one bad result, use [image-generation-failure-analyst](#image-generation-failure-analyst).

```text
I have twelve generations left. I want to know whether adding cheek close-ups as extra references really gives better skin. How do I set up a fair comparison?
```

#### image-generation-failure-analyst

Explains why a result missed your goal, ranks the likely causes and writes the smallest retry that tells them apart.

- **When to use it.** A generation or an edit missed what you asked for, and you want to know why or what to change for the next run.
- **What to give it.** What you wanted, the prompt you used, the result, your references, the tool and its settings. Without the result, the causes are marked as guesses.
- **What you get back.** The symptom, ranked causes with a confidence for each, the first change to try, what you should see if it worked, what would rule the cause out and the next decision.
- **Instead or next.** To compare many runs properly, use [ai-image-experiment-designer](#ai-image-experiment-designer). For a critique with no stated goal, use [ai-image-artifact-detector](#ai-image-artifact-detector). To repair the existing image, use [photorealism-restoration-specialist](#photorealism-restoration-specialist).

```text
My green bag keeps vanishing whenever I add a second person to the picture. Prompt: 'woman on bench with green bag from image 1, man standing beside her'. Why, and what should I try next?
```

## What it needs

- An assistant that can see images. A text-only assistant can still draft plans and prompts from your description.
- Nothing else for the skills. They are plain instructions.
- Python 3.9 or later for the one optional tool. It uses only the standard library.

## The optional pixel tool

```
python3 skills/image-preservation-auditor/scripts/compare_pixels.py original.png edited.png mask.png
```

It counts the pixels an edit changed outside the area it was allowed to change. The original and the edit must be aligned, opaque, 8-bit RGB PNG files of the same size. The mask is an 8-bit grayscale PNG of that size. White marks pixels the edit may change. Black marks protected pixels.

- Exit 0: nothing changed outside the mask.
- Exit 1: something changed. The output gives the count, the box around the changes and the largest difference.
- Exit 2: the files can't be compared, with the reason.

It reads the three files and writes none. It doesn't align images or judge quality.

## What it does not do

- It generates nothing by itself. It writes plans, prompts and findings. Your image tool makes the images.
- It cannot prove who made an image, or whether an AI made it.
- It is not identity verification. Character checks compare a design across images. They do not confirm who a real person is.
- It does not guarantee pixel preservation. A prompt cannot promise that protected areas stay untouched. Only a measurement, such as the pixel tool, can show it for one pair of files.

## Where the methods come from

The methods draw on 20 papers and projects, listed in [docs/Research.md](docs/Research.md). None of their results were replicated here. Treat each method as a proposal to test on your own images.

## Docs

- [docs/Catalog.md](docs/Catalog.md): the 18 skills in order.
- [docs/Routing.md](docs/Routing.md): which skill fits which request.
- [docs/Walkthrough.md](docs/Walkthrough.md): worked examples.
- [docs/Experiments.md](docs/Experiments.md): test plans you can run on your own images.
- [docs/Research.md](docs/Research.md): the sources and what each one informs.

## Tests

Tested: on 24 December 2026 the released text was tried with 27 plain requests in Claude Code 2.1.346 (Claude Opus 5.5) and in Antigravity (Gemini Neon High). In both apps all 24 image requests started the right skill, at least one for each of the 18, and three unrelated requests started none. Codex 0.180 installed the package and found all 18 skills, but no request was run there. No image model was run.

`python3 tests/run_checks.py` runs the offline tests. CI runs them on every push. The live tests, which need the apps, are described in [TESTING.md](TESTING.md).

## License

MIT
