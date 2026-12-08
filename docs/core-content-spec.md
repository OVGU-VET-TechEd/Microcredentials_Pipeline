# Liquid core content – syntax reference

Core content is the **format-independent truth** of a unit: what is explained, shown, explored, reflected and
assessed. It is written once in `courses/<course>/core/<unit>.md` and rendered by every format template. It changes
over time ("liquid"), but only through the update protocol (`docs/quality-protocol.md`, QG3/QG4).

## File

```markdown
---
unit: U1
---

::: concept id=U1.c1 minutes=30 title="Learning from examples" outcomes=U1.LO1 sources=mitchell1997
Body in Markdown. Cite like this [@mitchell1997] or [@hastie2009, ch. 2.3] or [@a; @b].

@key: One-sentence key message.
@slide: Optional condensed version for slide formats (bullets).
@say: Optional narration / talking point.
:::
```

- A block opens with `::: <type> attr=value attr="value with spaces"` and closes with a line `:::`.
- Text before the first `@field:` is the **body**. `@name:` starts a field; it runs until the next field or `:::`.
- Text outside blocks is ignored by every format (and reported).
- Lists in attributes are comma-separated: `outcomes=U1.LO1,U1.LO2`.

## Attributes for every block

| Attribute | Required | Meaning |
|---|---|---|
| `id` | yes | `<unit>.<short>` – unique, e.g. `U1.s2` |
| `minutes` | yes | Notional learning time; the sum per unit must equal the unit hours |
| `title` | yes | Heading |
| `outcomes` | for learning blocks | Outcomes this block addresses (QG2 C05) |
| `sources` | no | Source ids the block relies on (in addition to inline citations) |
| `lint` | no | `off` for blocks that quote wrong wording on purpose |

## Block types

| Type | Purpose | Required besides the common attributes | Optional |
|---|---|---|---|
| `hook` | Opening case or question | body | `@say` |
| `concept` | Explanation of one idea | body | `@key`, `@slide`, `@say` |
| `example` | Worked example or case | body | `@slide`, `@say` |
| `misconception` | Common wrong belief → more accurate view | `@myth`, `@fact` | body = why it matters |
| `simulation` | Predict–Observe–Explain with an interactive simulation | `sim=<id>`, `@predict`, `@observe`, `@explain`, `@fallback` | `preset="k=1&noise=0"`, `height=`, `@params` |
| `resource` | External webpage with purpose and task | `url=`, `accessed=YYYY-MM-DD`, `@purpose`, `@task`, `@fallback` | |
| `demo` | Something to show live | `@show` | `@say` |
| `activity` | Hands-on task | body | `@output` |
| `reflection` | Prompt for the learning journal | `@prompt` | |
| `transfer` | Transfer to the learners' own practice | body | |
| `evidence` | Assessment task feeding the unit evaluation | `criteria=U1.K1,…`, `@task`, `@output` | |
| `summary` | Takeaways | body | `@key` |

Interactive types for `quality.min_interactive_share`: `simulation`, `resource`, `demo`, `activity`.

## How formats use the blocks

| Block | Markdown slides (LiaScript) | HTML slides | Self-learning / SCORM |
|---|---|---|---|
| concept | `@slide` (or body), key message as reveal step | `@slide` (or body), key box | full body, key box |
| simulation | Predict → (reveal) iframe + Observe → (reveal) Explain | Predict / Observe / Explain beside the simulation | three steps with note fields saved to the journal |
| resource | link + task | button + task, fallback in notes | link, task, note field, fallback |
| reflection | prompt | prompt | prompt + journal field |
| evidence | task + output + criteria ids | task + criteria | task, output, criteria, draft field, rubric at unit end |

Each format decides this in its own snippets (`templates/formats/<format>/blocks/<type>.tpl`) – the core never
contains format code.

## Writing rules (from the pilot)

1. Write the **minutes first**, then the text – budgets that do not add up fail QG2.
2. One idea per `concept`; add `@slide` when the body is longer than ~120 words.
3. Every simulation needs a fallback that works without a computer.
4. Cite every claim that is not common knowledge; prefer peer-reviewed or official sources.
5. Numbered steps: one step per line, not "1. … 2. …" in one line.
6. Keep the lint clean in your own voice; mark deliberate counter-examples with `lint=off`.
