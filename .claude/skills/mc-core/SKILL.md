---
name: mc-core
description: Write or extend the liquid core content of one micro-credential unit (typed blocks with minutes, outcomes, sources, simulations, resources, evidence) so that it passes QG2. Use when a unit's core/*.md must be created or substantially written, e.g. "write U3", "create the core content for unit 2".
---

# Write liquid core content (QG2)

Core content is the format-independent truth of a unit. Everything you write here becomes slides, a deck, a
self-learning page and SCORM. Write for the target group in the spec, in the course language.

## Inputs

- `courses/<course>/microcredential.yaml` – the unit's hours, outcomes, competencies, criteria.
- `docs/core-content-spec.md` – block syntax and types (read it first).
- `courses/<course>/sources.yaml`; `slots/didactic-patterns/`, `slots/resources/`, `slots/simulations/` if filled.
- Worked example: `courses/how-ai-works/core/*.md`.

## Steps

1. **Budget first.** Make a table: block id · type · minutes · outcomes. Minutes must sum to unit hours × 60
   (± `quality.time_tolerance`). Typical shape for 6 h: hook 15 · 2–3 concepts 20–30 · 2 simulations 40–70 ·
   1–2 resources 25–45 · misconception 15 · reflection 15 · transfer 15–25 · evidence 55–65 · summary 10.
   Check `quality.min_interactive_share` and `required_block_types`.
2. **Didactic line.** Hook (a case from the learners' world) → concept → Predict–Observe–Explain with a simulation →
   misconception confronted → transfer to the learners' practice → evidence → summary.
3. **Write blocks.** One idea per concept, `@slide` for bodies over ~120 words, `@key` for the one sentence to keep.
   Simulations: `@predict`, `@observe` (one step per line), `@explain`, `@fallback`; presets only with declared
   variables. Resources: real URLs you have verified, `accessed=` today, purpose, task, fallback.
4. **Evidence.** One evidence block per unit linking all of the unit's criteria (`criteria=U1.K1,U1.K2,…`); task in
   parts A/B/C that map to the criteria; concrete output format.
5. **Sources.** Cite every non-trivial claim with `[@id]`; add new sources to `sources.yaml` with `short`,
   `citation` (APA), `url`/DOI and `status`. Do not cite what you have not verified; say so to the user instead.
6. **Validate (mechanical loop).** Run `python3 tools/mc.py validate courses/<course>`. Fix QG2 errors and
   re-run – at most 3 iterations; then stop and report what remains. Review every lint warning: reword your own
   voice, mark deliberate counter-examples with `lint=off`.

## Leave behind

`core/<unit>.md` with QG2 PASS, sources added, and a note to the user: time budget, interactive share, which claims
rest on which source type, and that the change is unreleased until `/mc-update` → human review → `mc.py release`.
