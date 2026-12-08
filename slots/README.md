# Slots – room for frameworks, evaluation and didactic options

The pipeline is deliberately **framework-agnostic**. Slots are the places where concrete choices plug in later,
without changing the pipeline code. Each slot has a `_TEMPLATE` file; copy it, fill it, and reference it from a
course spec. A slot is shared by all courses; a course can also keep course-local versions in its own folder.

| Slot | Plugs into | Referenced by | Status |
|---|---|---|---|
| `frameworks/` | competency frameworks (e.g. UNESCO AI CFT, DigCompEdu, HETAICF, institutional profiles) | `framework.ref`, `competencies[].framework_ref` | empty |
| `evaluation-matrices/` | rating scales shared across courses | `evaluation_matrix.ref` | empty |
| `didactic-patterns/` | reusable didactic designs (POE, conceptual change, unplugged, case method …) | authors / `/mc-core` skill | empty |
| `evaluation-examples/` | worked evidence tasks with criteria and sample artefacts | authors / `/mc-design` skill | empty |
| `simulations/` | interactive simulations (contract + kit) | `::: simulation sim=<id>` | kit only; pilot simulations live in the pilot course |
| `resources/` | vetted external websites with purpose, task and fallback | authors / `/mc-core` skill | empty |

Lookup order for simulations: `courses/<course>/simulations/<id>.html`, then `slots/simulations/<id>.html`.
Promote a course-local simulation to the shared slot when a second course needs it.
