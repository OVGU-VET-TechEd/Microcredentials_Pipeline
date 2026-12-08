---
course: MC-AIW-01
reviewer: ""          # name of the human reviewer (not the author of this change)
date: 2026-11-30
decision: ""          # approve | revise
---

# QG4 · Pedagogical review · MC-AIW-01 How AI Works: Concepts You Can See, Change and Teach

Tick every box (`- [x]`). If an item does not apply, tick it and write `N/A: reason`.
`mc.py release` refuses while a box is open, reviewer is empty or decision is not `approve`.

## Automated results (QG1–QG2, filled by `mc.py review`)

- Validation: PASS · 0 errors · 3 warnings
  - ! open placeholder in credential.awarding_body: ⟨Otto-von-Guericke-Universität Magdeburg, faculty / institute⟩
  - ! open placeholder in credential.quality_assurance: Internal quality assurance of the university (⟨procedure, e.g. course evaluation + peer review⟩) and the documented pipeline gates QG1–QG5: versioned core content, automated checks, a four-eyes pedagogical review before every release, learner and peer feedback decided in every cycle.
  - ! open placeholder in credential.optional.stackability
- Changes since nothing (first release):
  - new  microcredential.yaml
  - new  sources.yaml
  - new  core/U1-learning-from-examples.md
  - new  core/U2-learning-as-optimisation.md
  - new  core/U3-neural-networks.md
  - new  core/U4-language-models.md
  - new  core/U5-ai-in-the-classroom.md
  - new  simulations/bias-lab.html
  - new  simulations/gradient-descent.html
  - new  simulations/knn.html
  - new  simulations/line-fit.html
  - new  simulations/neuron.html
  - new  simulations/next-token.html
  - new  simulations/overfitting.html
  - new  simulations/temperature.html
  - new  simulations/tiny-network.html

## Truth of the core content

- [ ] Every factual claim is correct and, where not common knowledge, cited from the source register.
- [ ] Changed blocks were read in full (see `mc.py diff --patch`), not only the summary.
- [ ] Sources have a fitting evidence status (peer-reviewed / official / textbook / grey / tool) for the weight of the claim.
- [ ] Simplifications are labelled as simplifications and are not wrong.

## Alignment (constructive alignment, EU "valid assessment")

- [ ] Learning outcomes are observable and fit the level stated in the descriptor.
- [ ] Learning blocks enable the outcomes; the evidence tasks let learners show them.
- [ ] Criteria are transparent to learners and rate the evidence, not effort or attendance.
- [ ] Unit evaluations follow the common matrix, so they can be stacked.

## Learner-centred design (EU "learner-centred", "relevance")

- [ ] Time estimates are realistic for the target group (spot-check one block by doing it).
- [ ] Interactive parts (simulations, resources, demos) work and have a fallback.
- [ ] Language is clear for the target group; terms are explained before they are used.
- [ ] Accessibility: text alternatives exist, nothing needs a paid account, no personal data is required.

## Continuous improvement

- [ ] All learner/peer feedback since the last release is decided (qa/feedback/).
- [ ] The rationale for this release states what changed and why.

## Reviewer notes

