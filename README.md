# Micro-credential Pipeline

Build micro-credentials that follow the **European approach to micro-credentials** from **liquid core content**:
written once, kept true through versioned and reviewed updates, and rendered into

- **Markdown presentations** (LiaScript, one per unit)
- **HTML presentations** (standalone decks)
- **self-learning courses** (offline HTML with progress, journal and portfolio export)
- **SCORM 1.2 packages** (full credential + one package per unit)

```
microcredential.yaml ──QG1──┐                       ┌─► md-slides (LiaScript)
                             ├─► core/*.md ──QG2──► build ─QG5─┼─► html-slides
slots/ (framework, matrix,   │   liquid content     │           ├─► self-learning
 patterns, simulations …) ───┘        │             │           └─► scorm (full + per unit)
                                      └─QG3 change gate─QG4 human review─► release vX.Y.Z (archive, changelog, QA record)
```

## Quick start

```bash
pip install -r requirements.txt            # PyYAML, Markdown (Python ≥ 3.10)

python3 tools/mc.py status                 # all courses
python3 tools/mc.py validate courses/how-ai-works
python3 tools/mc.py build courses/how-ai-works            # all four formats
python3 tools/mc.py evaluation courses/how-ai-works       # rubrics, stacked evaluation, EU descriptor
open courses/how-ai-works/build/self-learning/index.html
```

New credential: `python3 tools/mc.py new courses/<folder> --id MC-X --title "…"`, or in Claude Code `/mc-design`.

## The model

- A credential has **X hours** in total, split into **units of any size**.
- Every unit has the **same frame**: outcomes → core blocks → evidence task → criteria on a **common evaluation
  matrix** – so each unit can be evaluated and recorded on its own, and unit evaluations **stack** to the credential.
- Competencies are free in number, but each must be **defined, developed and evaluated**.
- Frameworks, matrices, didactic patterns, evaluation examples, simulations and resources plug into **`slots/`** –
  the pipeline itself is framework-agnostic.

## Updating the liquid content

```bash
python3 tools/mc.py feedback courses/<c> --source learner --summary "…"     # log feedback (blocks release until decided)
# edit core/*.md  (or /mc-update in Claude Code)
python3 tools/mc.py validate courses/<c>
python3 tools/mc.py diff courses/<c> --patch
python3 tools/mc.py review courses/<c>       # → qa/review-pending.md, completed by a human reviewer
python3 tools/mc.py release courses/<c> --bump minor --rationale "why"
```

`release` refuses on validation errors, open feedback, lost coverage, a missing rationale or an incomplete review.
It archives the full state, writes a manifest and a QA record, and updates the changelog. Every build is stamped
*released vX.Y.Z* or *draft*.

## Contents

| Path | |
|---|---|
| [`standards/eu-microcredentials.md`](standards/eu-microcredentials.md) | EU elements and 10 principles → pipeline mapping |
| [`docs/architecture.md`](docs/architecture.md) | architecture, agent roles, ideas taken from the reference repositories |
| [`docs/core-content-spec.md`](docs/core-content-spec.md) | block syntax of the liquid core content |
| [`docs/format-templates.md`](docs/format-templates.md) | format templates, template language, adding a format |
| [`docs/quality-protocol.md`](docs/quality-protocol.md) | gates QG1–QG5 and the feedback loop |
| [`templates/`](templates/) | course scaffold, format templates, UI strings (en, de) |
| [`slots/`](slots/) | pluggable frameworks, matrices, patterns, examples, simulations (+ kit), resources |
| [`tools/`](tools/) | `mc.py`, `mclib/`, `render_check.mjs`, optional Claude Code hooks |
| [`.claude/skills/`](.claude/skills/) | `/mc-design` `/mc-core` `/mc-update` `/mc-build` `/mc-review` `/mc-simulation` |
| [`courses/how-ai-works/`](courses/how-ai-works/) | pilot MC-AIW-01 (from `Grundlagen_Beschreibung.md`) |

## Render checks (optional)

Need Chrome and `puppeteer-core` (`cd tools && npm install puppeteer-core`, or point `PUPPETEER_DIR` at a folder
that has it, e.g. `Teaching/Tools/2026/Templates/tools`):

```bash
node tools/render_check.mjs --shots /tmp/shots courses/how-ai-works/build/self-learning/*.html
```

## Licence

As in the slide-template repository:

- **Content** (course content, templates, slots, documentation, standards): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see [`LICENSE-CONTENT`](LICENSE-CONTENT).
- **Code** (scripts and tools, `*.py`, `*.mjs`, `*.js`): MIT, see [`LICENSE`](LICENSE).
- **Third-party material** keeps its own licence, e.g. `micro-credentials brochure updated.pdf` (European Commission).
