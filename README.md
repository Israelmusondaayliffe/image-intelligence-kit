# Image Intelligence Kit

Image Intelligence Kit gives your AI assistant 18 skills for working with AI images. They read references, keep characters consistent, plan and check edits, find defects and work out why a result missed, in Claude Code, Codex and Antigravity.

## Skills

| Job | Skill | Use it to |
| :-- | :-- | :-- |
| References | reference-image-analyzer | Break one reference image into a brief you can reuse to recreate its look. |
| References | multi-reference-composer | Give each reference image one job and write a single prompt that combines them. |
| References | reference-optimizer | Cut a reference set down to the images that help, and plan a test of whether more would help. |
| References | selective-visual-transfer | Take only the changes you choose from a before and after pair, or a style source, and apply them to a new image. |
| Characters | character-dna-architect | Write a reusable guide that keeps one character the same across images. |
| Characters | character-drift-auditor | Find where a character changed between versions, and decide whether to repair or restart. |
| Characters | multi-character-continuity-director | Keep each character, outfit and interaction steady across a group scene or a sequence. |
| Defects and repair | ai-image-artifact-detector | List the visible defects in one image and say why each matters. |
| Defects and repair | photorealism-restoration-specialist | Plan careful repairs for a photo that looks synthetic, without losing what already works. |
| Defects and repair | natural-skin-and-facial-texture-specialist | Check skin and facial texture in a portrait and plan local fixes. |
| Edits | precision-image-edit-architect | Write one controlled edit and name everything it must not touch. |
| Edits | image-preservation-auditor | Compare an original and its edit, and report what changed beyond what you asked for. |
| Edits | physical-realism-and-causality-inspector | Work out what else must change when one thing changes, such as shadows and reflections. |
| Edits | complex-edit-planner | Split a big edit into ordered steps with a check and a way back after each. |
| Look and marking | photographic-look-developer | Turn a photographic look into grading steps or prompt wording. |
| Look and marking | visual-instruction-architect | Design marks on an image that show where to edit, and check they are gone afterward. |
| Tests and failures | ai-image-experiment-designer | Design a fair comparison of prompts, models or settings on a fixed budget. |
| Tests and failures | image-generation-failure-analyst | Rank the likely reasons a result missed your goal and plan one small retry. |

Each skill works alone. A skill starts when your request fits it. You can also name it.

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

Codex CLI 0.176 and later matches skills by name by default. In Codex, naming the skill is the most reliable way to start it, for example `$image-preservation-auditor`.

## A first example

Attach the original image and the edited one, then ask:

```text
I asked to change only the coat color. Compare the two images. Did the edit work, and what else changed? Mark anything you cannot see clearly.
```

The image-preservation-auditor skill answers with two verdicts. One says whether the coat color changed as asked. The other says what else changed, such as a shifted door latch or a blurred logo. It ends with one decision: accept, repair or revert.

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
