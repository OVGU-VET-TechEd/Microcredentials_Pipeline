# Format templates

A format turns liquid core content into one kind of material. Formats live in `templates/formats/<name>/` and
contain no course content. List them with `python3 tools/mc.py formats`.

| Format | Output | Built from |
|---|---|---|
| `md-slides` | LiaScript Markdown presentation, one file per unit (narration, reveal steps) | core + spec |
| `html-slides` | Standalone HTML deck per unit + index (← → Space, N notes, O overview, F fullscreen) | core + spec |
| `self-learning` | Offline HTML course: start page, one page per unit, progress, journal, portfolio export, rubrics | core + spec + evaluation |
| `scorm` | SCORM 1.2: full package (one SCO per unit) + one package per unit | extends `self-learning` |

## Anatomy

```
templates/formats/<name>/
  format.yaml          settings
  unit.tpl             page for one unit
  index.tpl            optional start page
  blocks/<type>.tpl    one snippet per block type; blocks/default.tpl as fallback
  parts/unit-card.tpl  optional repeated part for the index
  assets/              copied to the output (CSS, JS)
```

`format.yaml`:

```yaml
label: Human-readable name
markup: html            # html → Markdown converted to HTML · liascript → Markdown kept
extension: .html
unit_file: "{id}{ext}"  # {id} {slug} {ext}
unit_template: unit.tpl
index_template: index.tpl   # optional
include: [hook, concept, …] # block types shown; others are skipped
simulations: true       # copy used simulations into the output
evaluation_docs: true   # also write evaluation/*.md
extends: self-learning  # optional: inherit everything, override files
package: scorm12        # optional post-processing
vars: {SCORM: "1"}      # constants available as %%SCORM%%
```

## Template language

| Syntax | Meaning |
|---|---|
| `%%NAME%%` | value; an unknown name stops the build with an error |
| `%%IF NAME%% … %%ENDIF%%` | kept if NAME is not empty (no nesting) |
| `%%IFNOT NAME%% … %%ENDIF%%` | kept if NAME is empty |

`%%…%%` was chosen because LiaScript uses `{{…}}` for animations (same convention as the slide templates in
`Teaching/Tools/2026/Templates`).

### Variables in block snippets

| Variable | Content |
|---|---|
| `ID`, `TYPE`, `MINUTES`, `TITLE`, `TITLE-PLAIN` | block header |
| `BODY` | body (converted to the format's markup) |
| `SLIDE-BODY` | `@slide` if present, else body |
| `F-<FIELD>` / `P-<FIELD>` | field converted / as plain one-line text (e.g. `F-PREDICT`, `P-KEY`) |
| `A-<ATTR>` | attribute (`A-URL`, `A-ACCESSED`, `A-SIM`, `A-PRESET`) |
| `NARRATION` | `@say`, else first sentence of the body (plain) |
| `SIM-SRC`, `SIM-TITLE`, `SIM-HEIGHT` | simulation iframe |
| `CRITERIA`, `CRITERIA-LIST` | evidence criteria ids / list with descriptors |
| `SAVE-KEY` | key for journal fields (`<course>:<block id>`) |

### Variables in unit and index pages

`COURSE-ID`, `COURSE-TITLE`, `COURSE-SUBTITLE`, `COURSE-DESCRIPTION`, `AUDIENCE`, `AUTHOR`, `EMAIL`, `LANGUAGE`,
`NARRATOR`, `TOTAL-HOURS`, `ECTS`, `VERSION`, `STAMP`, `BUILD-DATE`, `UNIT-ID`, `UNIT-INDEX`, `UNIT-COUNT`,
`UNIT-TITLE`, `UNIT-HOURS`, `UNIT-INTRO`, `OUTCOMES`, `COMPETENCIES`, `BLOCKS`, `SOURCES`, `ASSESSMENT`,
`PREV-HREF`, `NEXT-HREF`, `UNITS-NAV`, `DATA-JSON`; index: `UNIT-CARDS`, `DESCRIPTOR`, `STACKED`, `COMPETENCY-LIST`.
UI strings: `T-<KEY>` from `templates/i18n/<language>.yaml`.

## Adding a format (example: printable handout)

1. `mkdir -p templates/formats/handout/blocks`
2. `format.yaml` with `markup: html`, `include: [concept, example, misconception, summary]`, `unit_file: "{id}-handout{ext}"`
3. `unit.tpl` (a print-friendly HTML page using `%%BLOCKS%%`, `%%OUTCOMES%%`, `%%SOURCES%%`) and `blocks/default.tpl`
4. `python3 tools/mc.py build courses/<course> --format handout` – the QG5 check runs automatically.

## Language

Set `language: de` in the spec; UI strings come from `templates/i18n/de.yaml`, LiaScript narration switches to
`Deutsch Female`. The core content itself is written in the course language (one course folder per language, or a
translated copy of `core/`).
