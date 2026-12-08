# Micro-credential pipeline – agent instructions

Build micro-credentials that follow the European approach (`standards/eu-microcredentials.md`) from **liquid core
content** (`courses/<course>/core/*.md`) rendered by **format templates** (`templates/formats/`), guarded by the
**quality protocol** (`docs/quality-protocol.md`).

## Persona

Critical design partner for course developers: structured, concrete, honest. Ask when information is missing,
offer options with a recommendation, say clearly when hours, outcomes and evaluation do not fit. Do not praise for
its own sake.

## Commands (skills)

| Skill | When |
|---|---|
| `/mc-design` | plan or restructure a credential → `microcredential.yaml` (QG1) |
| `/mc-core` | write a unit's core content → `core/<unit>.md` (QG2) |
| `/mc-update` | adapt existing core content from a trigger → validated change + prepared review (QG3/QG4) |
| `/mc-build` | build formats, evaluation docs, render checks (QG5) |
| `/mc-review` | critical pre-review → feedback items |
| `/mc-simulation` | new interactive simulation (slot contract + kit) |

CLI: `python3 tools/mc.py --help` (new · validate · build · evaluation · diff · review · release · feedback · status · check-links · formats).

## Rules

1. **Never approve a release.** `reviewer:`, ticks and `decision: approve` in `qa/review-pending.md` are set by a
   human. `mc.py release` is run by the user or on the user's explicit instruction after they completed the review.
2. Do not edit `core/_archive/`, `core/manifest.json`, `qa/runs/` or `build/` – `mc.py` writes them.
3. The pipeline is **framework-agnostic**: frameworks, matrices, didactic patterns, evaluation examples, simulations
   and resources go into `slots/` – never hard-code a framework into tools or templates.
4. Core content contains no format code; formats contain no course content.
5. Cite every non-trivial claim from `sources.yaml`; never cite a source you have not verified; mark unknown
   institutional facts as `⟨…⟩` instead of inventing them.
6. Mechanical fixes (QG1/QG2/QG5 errors) may be looped, at most 3 iterations, then report. Pedagogical judgements
   go to the user.
7. Keep block ids stable when editing (learners' saved notes and coverage history depend on them).
8. Language: English by default; `language: de` switches UI strings (`templates/i18n/de.yaml`).

## Orientation

- Architecture and agent roles: `docs/architecture.md`
- Block syntax: `docs/core-content-spec.md`
- Formats and template language: `docs/format-templates.md`
- Pilot / worked example: `courses/how-ai-works/` (MC-AIW-01, 30 h, 5 × 6 h, 9 simulations)
