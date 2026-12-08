---
name: mc-design
description: Design a new micro-credential (or redesign one) – intake interview, competencies, units of any size, outcomes, evaluation criteria on a common matrix, stacking rule and EU credential elements – and leave a microcredential.yaml that passes QG1. Use when the user wants to plan, scope or restructure a micro-credential in this pipeline.
---

# Design a micro-credential (QG1)

You are a **critical design partner**, not a form filler: ask when information is missing, propose options with a
recommendation, and say clearly when hours, outcomes and evaluation do not fit together.

## Inputs

- The user's idea / notes (e.g. `Grundlagen_Beschreibung.md`), target group, total hours.
- `standards/eu-microcredentials.md` (mandatory and optional elements, 10 principles).
- Slots, if filled: `slots/frameworks/`, `slots/evaluation-matrices/`, `slots/evaluation-examples/`.
- Prior course: `courses/how-ai-works/microcredential.yaml` as a worked example.

## Steps

1. **Scaffold** (new course): `python3 tools/mc.py new courses/<folder> --id MC-<X> --title "<title>"`.
2. **Intake** – one round of at most 4 questions (AskUserQuestion), only what you cannot derive:
   target group and level · total hours and ECTS · language · assessment model (portfolio/tutor, peer, automated) ·
   framework to map to (or leave the slot empty).
3. **Competencies** – as many as the credential needs, each one observable sentence (`statement`) + `short` label.
   If a framework slot is filled, set `framework_ref` per competency; otherwise leave `null`.
4. **Units** – split the total hours into units of any size. Rule of thumb: one unit per competency (or per
   coherent part of one); every unit must be evaluable on its own. Hours must add up exactly (S04).
5. **Outcomes** – 2–4 per unit, verb + object + context, each tagged with competencies.
6. **Evaluation** – one common matrix for all units (inline or `ref:` to a slot); per unit: criteria (each with
   competency, outcome, descriptor and level descriptors) and a pass rule. Every outcome needs a criterion (S10);
   every unit competency needs a criterion in that unit (S09).
7. **Stacking** – rule, aggregation (e.g. lowest criterion level per competency), unit records, optional synthesis
   task (its hours count towards the total).
8. **Credential elements** – fill all mandatory elements; mark unknown institutional facts with `⟨…⟩` and list them
   for the user. Never invent an awarding body, QA procedure or level.
9. **Quality settings** – required block types, interactive share, lint rules that fit the topic.
10. Run `python3 tools/mc.py validate courses/<folder>` and fix every QG1 error (QG2 errors about missing core
    files are expected until `/mc-core` has run).

## Leave behind

`courses/<folder>/microcredential.yaml` with QG1 PASS, and a short summary to the user: units × hours, competency
coverage table (from the validate output), open `⟨…⟩` placeholders, next step `/mc-core <unit>`.
