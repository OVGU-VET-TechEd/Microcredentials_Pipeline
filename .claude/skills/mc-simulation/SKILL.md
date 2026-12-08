---
name: mc-simulation
description: Create a new interactive simulation for micro-credential core content – a self-contained offline HTML file with variables learners can change, URL presets, sim-meta contract and a paper fallback – built with the simulation kit and render-checked. Use when a concept needs "something to play with" that no existing simulation covers.
---

# Create a simulation (slot contract)

## Steps

1. **Concept first.** Name the one mechanism the simulation must make visible, 2–5 variables that change it, and
   what the learner should *notice* (this becomes the readout text). Check `slots/simulations/` and the course's
   `simulations/` for something reusable.
2. **Source file.** Copy `slots/simulations/_TEMPLATE.html` to `courses/<course>/simulations/_src/<id>.html`.
   Fill `sim-meta` (id, title, concepts, height, variables with name/type/range/default/meaning, fallback).
   Every variable gets a control with `data-var="<name>"`.
3. **Model.** Plain JavaScript (ES5-style is fine), no external libraries or network. Use the kit: `bind()`,
   `val()`, `rng(seed)` for reproducible randomness, `fit(canvas)`, `css('--A')`. Readouts say in words what
   happened ("Big gap: …", "Diverged: …"). Recompute every number you put into the course text from the
   simulation itself.
4. **Assemble.** `python3 slots/simulations/_kit/assemble.py courses/<course>/simulations/_src/<id>.html courses/<course>/simulations/<id>.html`
5. **Check.** `node tools/render_check.mjs --shots <scratch dir> courses/<course>/simulations/<id>.html`, plus
   `--click '<main button>'` for the main action. Look at the screenshot.
6. **Use it.** Add a `::: simulation sim=<id> preset="…"` block (via `/mc-core` or `/mc-update`) with Predict,
   Observe (one step per line), Explain and the fallback from `sim-meta`. Run `mc.py validate`.

Accessibility: colour is never the only signal (shape/fill/labels too), controls are real inputs, works at 360 px.
