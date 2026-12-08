# European approach to micro-credentials – what the pipeline enforces

Source: European Commission (2021), *A European approach to micro-credentials* (brochure, Dec 2021,
`micro-credentials brochure updated.pdf`, CC BY 4.0), based on the Council Recommendation of 16 June 2022
(2022/C 243/02). This file condenses the brochure and maps each requirement to where the pipeline handles it.

## Definition

> A micro-credential is the record of the learning outcomes that a learner has acquired following a small volume of
> learning. These learning outcomes have been assessed against transparent and clearly defined standards. […]
> Micro-credentials are owned by the learner, can be shared and are portable. They may be standalone or combined into
> larger credentials. They are underpinned by quality assurance following agreed standards.

## Information elements

| # | Mandatory element | Where in the pipeline | Check |
|---|---|---|---|
| 1 | Identification of the learner | `credential.learner_identification` | QG1 S02 |
| 2 | Title of the micro-credential | `title` | QG1 S01 |
| 3 | Country/Region of the issuer | `credential.country_region` | QG1 S02 |
| 4 | Awarding body | `credential.awarding_body` | QG1 S02 |
| 5 | Date of issuing | `credential.date_of_issuing` | QG1 S02 |
| 6 | Learning outcomes | `units[].outcomes` | QG1 S06, S10 |
| 7 | Notional workload (ECTS where possible) | `total_hours`, `ects`, `units[].hours` | QG1 S04, QG2 C04 |
| 8 | Level (EQF, QF-EHEA), if applicable | `credential.level` | QG1 S02 |
| 9 | Type of assessment | `credential.assessment_type` + unit evaluation | QG1 S02, S06 |
| 10 | Form of participation | `credential.participation_form` | QG1 S02 |
| 11 | Type of quality assurance | `credential.quality_assurance` | QG1 S02 |

| Optional element | Where |
|---|---|
| Prerequisites | `credential.optional.prerequisites` |
| Supervision and identity verification during assessment | `credential.optional.supervision_identity_verification` |
| Grade achieved | `credential.optional.grade` + evaluation matrix |
| Integration / stackability options | `credential.optional.stackability` + `stacking` |
| Further information | `credential.optional.further_information` |

`mc.py evaluation` writes all elements into `evaluation/credential-descriptor.md`, for the full credential and for
every unit as a standalone part. The self-learning start page shows the same descriptor.

## The 10 principles and the pipeline

| Principle (brochure) | What the pipeline does |
|---|---|
| **Quality** – internal and external QA; internal QA covers the credential, the course, learner feedback and peer feedback | Gates QG1–QG5 (`docs/quality-protocol.md`); every core change is reviewed by a second person (QG4) and archived; learner and peer feedback are logged in `qa/feedback/` and must be decided before the next release |
| **Transparency** – measurable, comparable, understandable: outcomes, workload, content, level | Descriptor generated from the spec; minute budgets per block must add up to the unit hours (QG2 C04) |
| **Relevance** – distinct, targeted achievements, updated as necessary | Liquid core content: versioned updates with rationale; web resources older than `resource_review_months` are flagged (C08) |
| **Valid assessment** – outcomes assessed against transparent standards | Every outcome has a criterion (S10), every criterion an evidence task (C06), one common evaluation matrix for all units (S11) |
| **Learning pathways** – stack, validate, recognise | Units of any size with their own evaluation; `stacking` rule; one SCORM package per unit and one for the full credential |
| **Recognition** | Descriptor elements in the form recognition procedures expect; `framework` slot for mapping to qualification or competency frameworks |
| **Portability** – owned by the learner, open standards | Portfolio export (Markdown) in the self-learning course; SCORM 1.2; no learner data leaves the browser |
| **Learner-centred** – learners involved in QA | Learner feedback items block a release until decided; reviewer checklist on time realism and clarity |
| **Authentic** – identity of holder and issuer, date and place | `credential.*` elements; issuance itself happens in the institution's credential system (e.g. European Digital Credentials for Learning) |
| **Information and guidance** | Start page with audience, competencies, units, evaluation and descriptor |

Issuing the digital credential (signing, wallet) is outside the pipeline: export the descriptor to the institution's
credential system.
