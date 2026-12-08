# Quality protocol

Five gates. QG1, QG2 and QG5 are **mechanical** (checked by `mc.py`, no judgement needed). QG3 is mechanical but
guards change. QG4 is **pedagogical** and needs a human reviewer who is not the author of the change. The split
follows the teaching-agent convention: mechanical checks may be looped and auto-fixed; pedagogical ones are always
escalated to a person.

```
            ┌──────────── every pipeline run ────────────┐
 spec ──► QG1 design ──► core ──► QG2 content ──► QG3 change ──► QG4 review ──► release vX.Y.Z
                                       │                                           │
                                       └──► build ──► QG5 outputs ◄────────────────┘
 learners / peers ──► qa/feedback/ (open) ──► decided before next release ──► next cycle
```

## QG1 · Design spec (`mc.py validate`)

| Code | Check |
|---|---|
| S01 | Required fields: id, title, language, total_hours, audience, units, competencies; statements, outcome texts, criterion descriptors |
| S02 | All EU mandatory elements present |
| S03 | Open placeholders `⟨…⟩` (warning – allowed while drafting) |
| S04 | Unit hours + synthesis = total hours; 25–30 h per ECTS (warning) |
| S05 | Unique ids for competencies, units, outcomes, criteria |
| S06 | Every unit has outcomes, competencies, criteria and a pass rule |
| S07 | Every reference to a competency or outcome exists |
| S08 | Every competency is developed in a unit **and** evaluated |
| S09 | Every competency a unit develops is evaluated in that unit |
| S10 | Every outcome is assessed by a criterion |
| S11 | Evaluation matrix: ≥ 2 levels, valid pass level, criterion levels known |
| S12 | Stacking rule present |
| S13 | Framework slot reference exists (or info: no framework mapped) |

## QG2 · Liquid core content (`mc.py validate`)

| Code | Check |
|---|---|
| C01 | Parse errors; text outside blocks (warning) |
| C02 | Known block types; ids present, unique, prefixed with the unit id |
| C03 | Required attributes, fields and body per block type; minutes > 0 |
| C04 | Block minutes add up to the unit hours (± `time_tolerance`) |
| C05 | Every outcome is addressed by a learning block |
| C06 | Every criterion is linked to an evidence block and vice versa |
| C07 | Every citation resolves in `sources.yaml`; sources complete; unused sources (warning) |
| C08 | Resource URLs valid; `accessed` date present; stale links flagged after `resource_review_months` |
| C09 | Simulation exists, has valid `sim-meta`; presets only use declared variables |
| C10 | Course-specific lint rules (`quality.lint`), e.g. anthropomorphic wording, forbidden quiz syntax |
| C11 | Share of interactive time ≥ `quality.min_interactive_share` |
| C12 | Required block types per unit (`quality.required_block_types`) |
| C13 | Open feedback items (warning; error at release) |

## QG3 · Change gate (`mc.py release`)

The core content is *liquid*: it is adapted every time the pipeline runs. Every adaptation passes this gate:

1. QG1 + QG2 pass.
2. No open feedback item in `qa/feedback/` (every item is `accepted`, `declined` or `implemented`, with a decision).
3. **No coverage regression**: no competency, outcome or criterion that was covered in the last release loses all of
   its coverage – unless `--allow-regression "reason"` is given (recorded in the manifest).
4. A rationale (`--rationale`) says why the content changed.
5. QG4 is complete.

On success the pipeline writes, and never overwrites:

- `core/_archive/vX.Y.Z/` – full snapshot (spec, core, sources, simulations) + `manifest.json` (hashes, coverage)
- `core/manifest.json` – the current released state
- `qa/runs/vX.Y.Z/` – `review.md`, `diff.patch`, `record.md`
- `CHANGELOG.md` entry; decided feedback items are stamped `released_in: vX.Y.Z`

Every build stamps its output with the core state: *released vX.Y.Z* or *Draft – changed since vX.Y.Z*. Learners and
reviewers can always see whether they are looking at reviewed content.

## QG4 · Pedagogical review (`mc.py review`)

`mc.py review` writes `qa/review-pending.md` with the automated results, the list of changes and a checklist:
truth of the content, alignment, learner-centred design, continuous improvement. The reviewer reads the changed
blocks (`mc.py diff --patch`), ticks every box (or `N/A: reason`), enters their name and `decision: approve`.
`mc.py release` refuses otherwise. The template is `templates/course/qa/review-checklist.md` – adapt it per institution.

## QG5 · Outputs (`mc.py build`, `tools/render_check.mjs`)

- No unfilled template code; every local link and iframe target exists; anchors resolve.
- LiaScript: every slide has narration, reveal steps 1..n without gaps, no accidental code indentation.
- SCORM: manifest is well-formed XML and lists only files that are in the package.
- Render check (headless Chrome): no JavaScript errors, no failed local requests, no empty canvases.
  For LiaScript files, use the official-viewer check of the slide-template tools
  (`Teaching/Tools/2026/Templates/tools/render_check.mjs`).

## Feedback loop

`mc.py feedback <course> --source learner|peer|reviewer|stakeholder|author --summary "…"` creates an item. Sources
required by the EU principle *Quality*: learners' feedback and peers' feedback. Each item gets a decision; accepted
items lead to a core change in the next cycle.
