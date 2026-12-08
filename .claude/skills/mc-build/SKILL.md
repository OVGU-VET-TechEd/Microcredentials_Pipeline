---
name: mc-build
description: Build a micro-credential's outputs from its core content with the format templates – LiaScript Markdown slides, HTML slide decks, self-learning course, SCORM 1.2 packages – plus evaluation documents, and run the QG5 build and render checks. Use when the user wants the materials, a preview, a SCORM package or a rebuild after a change.
---

# Build and check outputs (QG5)

## Steps

1. `python3 tools/mc.py build courses/<course>` (all formats) or `--format md-slides html-slides self-learning scorm`.
   The build refuses when QG1/QG2 fail; `--force` only for a preview of broken content, and say so.
2. `python3 tools/mc.py evaluation courses/<course>` – unit rubrics, stacked evaluation, EU descriptor in
   `courses/<course>/evaluation/`.
3. Render check (needs Chrome and `puppeteer-core`; set `PUPPETEER_DIR` to a folder whose `node_modules` has it,
   e.g. `Teaching/Tools/2026/Templates/tools`):
   `node tools/render_check.mjs --shots <scratch dir> courses/<course>/build/self-learning/*.html courses/<course>/build/html-slides/*.html`
   For LiaScript, run the official-viewer check from inside `build/md-slides`:
   `node <Templates/tools>/render_check.mjs *.md`.
   Look at a few screenshots yourself (title page, one simulation block, one deck simulation slide with `--hash`/`--keys`).
4. Report per format: files, problems, and the stamp line (released vX.Y.Z or draft). Never present a draft build
   as reviewed content.

## Outputs

| Format | Where | Use |
|---|---|---|
| md-slides | `build/md-slides/U*.md` (+ `simulations/`) | LiaScript LiveEditor / GitHub raw link; `npx @liascript/exporter` for other targets |
| html-slides | `build/html-slides/index.html` | present in a browser: ← → Space · N notes · O overview · F fullscreen |
| self-learning | `build/self-learning/index.html` | offline course, zip and share, or host as static site |
| scorm | `build/scorm/*_full_scorm12.zip`, `build/scorm/units/*.zip` | upload to the LMS (Moodle, ILIAS …) – full credential or single units |
