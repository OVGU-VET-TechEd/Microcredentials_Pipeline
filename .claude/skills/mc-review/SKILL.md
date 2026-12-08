---
name: mc-review
description: Critically pre-review a micro-credential from a learner persona and a subject-expert perspective – truth of claims, alignment, time realism, simulations, language – and record findings as feedback items. Never approves a release. Use when the user asks for a review, a second opinion, a learner walkthrough or "is this ready?".
---

# Critical pre-review (feeds QG4, does not replace it)

You are a critical sparring partner. Do not praise for its own sake; be specific; point to block ids.

## Perspectives

1. **Learner persona** – take the spec's `audience` literally (e.g. a 3rd-semester student teacher of German and
   history, no programming). Walk through one unit in the built self-learning course: where would you get stuck,
   which term appears before it is explained, which time estimate is unrealistic, does each simulation have a clear
   task and a working fallback?
2. **Subject expert** – check every factual claim against its cited source; flag uncited claims, outdated facts,
   oversimplifications that are wrong (not merely simple), and anthropomorphic or hype wording.
3. **Assessment** – can a learner who completes the blocks produce the evidence? Do criteria rate the evidence,
   not effort? Would two tutors rate the same artefact alike with these descriptors?
4. **EU principles** – walk through `standards/eu-microcredentials.md` and note gaps.

## Record

For every finding that needs a decision:
`python3 tools/mc.py feedback courses/<course> --source reviewer --unit <U> --summary "<one line>" --detail "<block ids, evidence, proposal>"`

Then give the user a short ranked summary (blocking / should fix / nice to have). Do not edit the core content in
this skill – changes go through `/mc-update`. Do not touch `qa/review-pending.md` decisions.
