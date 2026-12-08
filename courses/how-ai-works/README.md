# MC-AIW-01 · How AI Works: Concepts You Can See, Change and Teach

Pilot of the pipeline, built from `Grundlagen_Beschreibung.md`: **1 ECTS (30 h) · 5 competencies × 6 h · each unit
evaluated on its own · evaluations stack at the end · core material as liquid content.** Target group: student
teachers (BA, semester 3–4+). Design decision: **no quizzes** – learning happens through simulations, things to show,
variables to change and curated interactive websites.

| Unit | Competency | Simulations (variables to change) | Web resources | Evidence |
|---|---|---|---|---|
| U1 Learning from Examples | C1 Learning from data | `knn` (k, label noise, data shape, clicks) · `overfitting` (degree, n, noise) | Teachable Machine | explanation for pupils + two settings |
| U2 Learning as Optimisation | C2 Training as optimisation | `line-fit` (w, b, learning rate, outlier; loss landscape) · `gradient-descent` (learning rate, start, momentum) | Distill: Why momentum really works | lab report |
| U3 Neural Networks | C3 Neural networks | `neuron` (w₁, w₂, bias, activation; AND/OR/XOR) · `tiny-network` (hidden neurons, learning rate, data) | TensorFlow Playground | explainer one neuron → network |
| U4 Language Models | C4 Language models | `next-token` (own training text, context length, temperature; flags fluent-but-false sentences) · `temperature` (scores, temperature, top-k) | Transformer Explainer | generator lab notebook |
| U5 AI in the Classroom | C5 Responsible classroom use | `bias-lab` (group share, measurement bias, label bias, threshold) | Gender Shades · UNESCO guidance | decision memo for a real tool |

Each unit: 360 min, 40–47 % interactive time, Predict–Observe–Explain for every simulation, a paper fallback for
every simulation and website, a transfer block for the learners' own teaching.

## Status

- QG1/QG2: PASS (3 warnings: open institutional placeholders `⟨…⟩` – awarding body, QA procedure, stacking target).
- Core content: **draft, not yet released**. A human review is prepared in `qa/review-pending.md`.
- Framework slot: empty (Grundlagen names UNESCO competencies – mapping can be added via `slots/frameworks/`).
- Web resources: links and source URLs checked on 2026-11-30 (`python3 tools/mc.py check-links courses/how-ai-works`).

## Files

| Path | |
|---|---|
| `microcredential.yaml` | spec: credential elements, competencies, units, criteria, stacking, quality settings |
| `core/U1…U5-*.md` | liquid core content |
| `sources.yaml` | 25 sources with evidence status |
| `simulations/*.html` | 9 simulations (built); `simulations/_src/` = sources for the kit assembler |
| `evaluation/` | unit rubrics, stacked evaluation, EU credential descriptor (generated) |
| `build/` | md-slides · html-slides · self-learning · scorm (generated) |
| `qa/` | review, feedback, QA records |

## Open decisions for the institution

`⟨…⟩` in `microcredential.yaml`: awarding body (faculty/institute), internal QA procedure, stacking target and the
validity period of unit records; author and contact.
