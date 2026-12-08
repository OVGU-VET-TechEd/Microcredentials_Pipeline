# Simulation slot – contract and kit

A simulation is **one self-contained HTML file** that works offline, in an iframe, in LiaScript, in the HTML deck,
in the self-learning course and inside SCORM. No external scripts, fonts or network requests.

## Contract (checked by QG2 C09 and QG5)

1. File name = id: `<id>.html`, placed in `courses/<course>/simulations/` or here.
2. A metadata block in the `<head>`:

   ```html
   <script type="application/json" id="sim-meta">
   {
     "id": "knn",
     "title": "Learning from examples: k nearest neighbours",
     "concepts": ["decision boundary", "overfitting"],
     "height": 600,
     "variables": [
       {"name": "k", "type": "range", "min": 1, "max": 25, "step": 2, "default": 5, "meaning": "number of neighbours"}
     ],
     "fallback": "What to do on paper if the simulation cannot be used."
   }
   </script>
   ```

3. Every variable in `variables` is a control with `data-var="<name>"` and can be preset by URL:
   `knn.html?k=1&noise=0`. Core content uses this: `::: simulation sim=knn preset="k=1&noise=0"`.
   QG2 refuses presets for undeclared variables.
4. Learners **change variables and watch effects** – readouts state what happened in words (e.g. "Big gap: …").
5. Responsive (works from 360 px width), keyboard-usable controls, colour is never the only signal.
6. No JavaScript errors, no empty canvas (render check).

## Kit

`_kit/kit.css` and `_kit/kit.js` give every simulation the same look and helpers:
`bind()` (controls + URL presets), `val()`, `setVal()`, `rng(seed)` (reproducible random numbers), `gauss()`,
`fit(canvas)` (HiDPI canvas), `css('--A')`, `onResize()`.

Write the source with the markers `/*KIT-CSS*/` (inside `<style>`) and `/*KIT-JS*/` (inside `<script>`), then:

```bash
python3 slots/simulations/_kit/assemble.py courses/<course>/simulations/_src/<id>.html courses/<course>/simulations/<id>.html
node tools/render_check.mjs courses/<course>/simulations/<id>.html
```

Start from `_TEMPLATE.html`. The pilot (`courses/how-ai-works/simulations/_src/`) has nine worked examples:
k-NN, overfitting, line fit with loss landscape, gradient descent, neuron, tiny network, temperature, next-token
generator, bias lab.
