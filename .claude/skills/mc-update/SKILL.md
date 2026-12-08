---
name: mc-update
description: Run one update cycle of the liquid core content of a released or draft micro-credential – from a trigger (learner/peer feedback, new source, outdated link, changed regulation, new simulation) to a validated change, a diff and a prepared human review (QG3/QG4). Use whenever existing core content is to be adapted, refreshed or corrected.
---

# Update cycle of the liquid core content (QG3 → QG4)

The core content stays true by changing in small, justified, reviewed steps. You prepare the change; a human
approves it. **You never fill in the reviewer, tick review boxes or set `decision: approve`.**

## Steps

1. **State.** `python3 tools/mc.py status courses/<course>` and `python3 tools/mc.py diff courses/<course>` – is
   there unreleased work already? List open items in `qa/feedback/`.
2. **Trigger → proposal.** For each trigger, write a one-paragraph proposal: what changes, why, which blocks,
   which sources. Typical triggers:
   - feedback item (learner / peer / reviewer) → decide with the user: accepted, declined, implemented
   - `check-links` failure or C08 stale-link warning → re-check, replace or update `accessed=`
   - new evidence or regulation → update the concept and the source register
   - time budget off in practice → move minutes, keep the unit sum
   Ask the user to confirm proposals that change outcomes, criteria or hours (these change the credential).
3. **Apply.** Edit `core/*.md`, `sources.yaml`, `microcredential.yaml` or simulations. Keep block ids stable
   (renaming breaks learners' saved notes). Record decisions in the feedback items
   (`status:` + `decision:`).
4. **Validate.** `python3 tools/mc.py validate courses/<course>` – PASS required (mechanical fixes: at most 3 loops).
5. **Coverage.** If you removed an outcome, criterion or competency, say so explicitly; the release will refuse
   unless the user passes `--allow-regression "reason"`.
6. **Prepare review.** `python3 tools/mc.py review courses/<course> [--overwrite]`. Tell the user:
   who should review (not the author of the change), to read `mc.py diff --patch`, and the release command:
   `python3 tools/mc.py release courses/<course> --bump patch|minor|major --rationale "…"`
   (patch = wording/links, minor = new or changed blocks, major = outcomes/criteria/hours).
7. **After release:** rebuild with `/mc-build`.

## Leave behind

Validated changes, decided feedback items, `qa/review-pending.md`, and a short change summary for the reviewer.
