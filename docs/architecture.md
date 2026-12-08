# Architecture

## Idea

One micro-credential = **one design spec** + **liquid core content** + **pluggable slots**, rendered by
**format templates**, guarded by **quality gates**. Content is written once and becomes slides, an HTML deck, a
self-learning course and SCORM packages. It is updated in versioned, reviewed cycles.

```mermaid
flowchart LR
  subgraph Slots["slots/ (pluggable, empty by design)"]
    FW[frameworks]:::slot
    EM[evaluation matrices]:::slot
    DP[didactic patterns]:::slot
    EE[evaluation examples]:::slot
    SIM[simulations + kit]:::slot
    RES[resources]:::slot
  end
  SPEC["microcredential.yaml<br/>credential · competencies · units<br/>outcomes · criteria · stacking"] -->|QG1| CORE
  Slots -.-> SPEC
  Slots -.-> CORE
  CORE["core/*.md<br/>liquid core content<br/>typed blocks + sources"] -->|QG2| GATE{"QG3 change gate<br/>QG4 human review"}
  GATE -->|release vX.Y.Z| ARCH[(core/_archive<br/>manifest · CHANGELOG · qa/runs)]
  CORE --> BUILD["mc.py build"]
  BUILD -->|QG5| F1[md-slides<br/>LiaScript]
  BUILD -->|QG5| F2[html-slides]
  BUILD -->|QG5| F3[self-learning]
  BUILD -->|QG5| F4[SCORM 1.2]
  SPEC --> EVAL["evaluation/<br/>unit rubrics · stacked evaluation · EU descriptor"]
  F3 --> LEARN([learners]) --> FB[qa/feedback] --> GATE
  classDef slot fill:#e2f0f0,stroke:#0b6e75
```

## The micro-credential model (from `Grundlagen_Beschreibung.md`, generalised)

- A credential has a **total of X hours** (e.g. 30 h = 1 ECTS).
- It is split into **units of any size** (6 h, 4 h, 10 h …). Units share one frame:
  outcomes → core blocks → evidence → criteria rated on the **common evaluation matrix**.
- Every unit can be **evaluated and recorded on its own**; when all units are done, the unit evaluations
  **stack** to the full credential (`stacking.rule`, `aggregation`, optional extra `synthesis` task).
- The number of competencies is free, but each must be **defined, developed and evaluated** (QG1 S08).

## Repository layout

| Path | Content |
|---|---|
| `standards/` | EU micro-credential elements and principles, mapped to the pipeline |
| `docs/` | architecture, core-content syntax, format templates, quality protocol |
| `templates/course/` | scaffold for a new course (`mc.py new`) incl. review checklist and feedback template |
| `templates/formats/` | format templates (md-slides, html-slides, self-learning, scorm) |
| `templates/i18n/` | UI strings per language |
| `slots/` | framework, evaluation-matrix, didactic-pattern, evaluation-example, simulation and resource slots |
| `tools/mc.py` + `tools/mclib/` | CLI: validate, build, evaluation, diff, review, release, feedback, status, check-links |
| `tools/render_check.mjs` | headless-Chrome render check (QG5) |
| `tools/hooks/` | Claude Code hooks (guard protected files, session status) |
| `.claude/skills/` | agent skills: design, core authoring, update cycle, build, review, simulation |
| `courses/<course>/` | one folder per micro-credential |

## Agents

The pipeline is driven by Claude Code skills (pattern from the teaching-agent: one task file per command, a critical
persona; and from EI_Content_Agent: skills hold the method, hooks protect the data). Each skill names its inputs, the
gate it must pass and the artefact it leaves behind.

| Skill | Role | Leaves behind |
|---|---|---|
| `/mc-design` | Designer – intake, competencies, units, evaluation, stacking | `microcredential.yaml` passing QG1 |
| `/mc-core` | Core author – writes or extends a unit's core content | `core/<unit>.md` passing QG2 |
| `/mc-update` | Steward of the liquid content – one update cycle from a trigger | changed core + `qa/review-pending.md` |
| `/mc-build` | Producer – builds formats and runs render checks | `build/*` passing QG5 |
| `/mc-review` | Critical reviewer – learner and expert perspective, writes feedback items | `qa/feedback/*.md` |
| `/mc-simulation` | Simulation author – new simulation from the kit and contract | `simulations/<id>.html` |

Hard rule: **no agent approves a release.** `reviewer:` and `decision: approve` in `qa/review-pending.md` are set by a
person; the guard hook blocks agents from writing them, and from editing archives, manifests, QA records and builds.

## Ideas taken from the reference repositories

| Source | Idea used |
|---|---|
| `Teaching/Tools/2026/teaching-agent` | spec-driven workflow, task file per command, critical sparring-partner persona, mechanical vs. pedagogical checks, validation gate before publishing |
| `Teaching/Tools/2026/Templates` (+ `liascript-slide-templates`) | `%%PLACEHOLDER%%` convention, LiaScript conventions (narration, reveal steps), content file → assembled output, render check in the official viewer |
| `Research/AI_Tools/2026/EI_Content_Agent` | skills as method memory, source register with evidence status, hooks that guard data and show status at session start |
| `Research/AI_Tools/2026/Harness` | gated evolution: every variant archived with its diff and gate decision, non-regression check, abstention (a release is refused rather than forced) |
| `Research/AI_Tools/2026/NEXR_Agent` | content files with front matter + validator; grounded, not generated, knowledge |
| `Course_and_MC/…/MC_Testrun_AI_Competency` | MC01 course builder: EU descriptor table, constructive alignment, POE with fallbacks, workload budgeting, anthropomorphism lint |
