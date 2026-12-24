# Changelog

## 0.1.0, 2026-12-24

First public release.

- 18 standalone skills for Claude Code, Codex and Antigravity.
- An optional pixel comparison tool, `skills/image-preservation-auditor/scripts/compare_pixels.py`. Python 3.9 or later, standard library only.
- Offline checks in `tests/run_checks.py`, run by CI on Linux and Windows.
- 72 live test cases in `tests/cases.csv`, four for each skill.
- A research register of 20 papers and projects in `docs/Research.md`.

### Known limits

- Live tests checked which skill starts, not the quality of every reply. The 72 cases in `tests/cases.csv` are written, not scored. No request has been run in Codex.
- The methods draw on paper abstracts and project descriptions. No paper result was replicated. Each method is a proposal to test.
- Whether a skill starts by itself depends on the app. Codex CLI 0.176 and later matches skills by name by default, so name the skill there.
- A prompt cannot guarantee that protected areas stay untouched. Only a measurement on the finished files can show it.
- The pixel tool reads aligned, opaque, 8-bit RGB PNG files up to 32 million pixels. It doesn't align images, and it is slow on large ones.
- Character checks compare a design across images. They are not identity verification.
- A critique cannot prove who made an image, or whether an AI made it.
