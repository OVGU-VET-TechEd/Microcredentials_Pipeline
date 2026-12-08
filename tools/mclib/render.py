"""Format templates: render liquid core content into Markdown slides, HTML slides, self-learning course, SCORM.

A format is a folder in templates/formats/<name>/ with
  format.yaml       settings (markup, which block types, file names, assets, optional `extends`)
  unit.tpl          page for one unit            (placeholders %%NAME%%)
  index.tpl         optional course start page
  blocks/<type>.tpl one snippet per block type   (types without a snippet use blocks/default.tpl)
  parts/*.tpl       optional repeated parts (unit-card.tpl)
  assets/           copied to the output

Template language (deliberately tiny, see docs/format-templates.md):
  %%NAME%%                          value; unknown names stop the build
  %%IF NAME%% … %%ENDIF%%           kept if NAME is non-empty   (no nesting)
  %%IFNOT NAME%% … %%ENDIF%%        kept if NAME is empty
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import shutil
from pathlib import Path

import yaml

from . import evaluation as ev
from .model import TEMPLATES, citations
from .release import core_state

try:
    import markdown as _md
except ImportError:  # pragma: no cover
    raise SystemExit("python-markdown is missing: pip install -r requirements.txt")

PH = re.compile(r"%%([A-Z0-9-]+)%%")
IFB = re.compile(r"%%IF(NOT)? ([A-Z0-9-]+)%%(.*?)%%ENDIF%%", re.S)
CITE_RE = re.compile(r"\[(@[^\]]+)\]")


class TemplateError(Exception):
    pass


def fill(tpl: str, vars: dict, name="template") -> str:
    tpl = IFB.sub(lambda m: m.group(3) if bool(vars.get(m.group(2))) != bool(m.group(1)) else "", tpl)
    missing = sorted({k for k in PH.findall(tpl) if k not in vars})
    if missing:
        raise TemplateError(f"{name}: unknown placeholder(s) {', '.join('%%' + k + '%%' for k in missing)}")
    return PH.sub(lambda m: str(vars[m.group(1)]), tpl)


# --- formats -------------------------------------------------------------------------------------
class Format:
    def __init__(self, name):
        self.name = name
        self.dirs = []
        cfg = {}
        n = name
        chain = []
        while n:
            d = TEMPLATES / "formats" / n
            if not (d / "format.yaml").exists():
                raise SystemExit(f"unknown format '{n}' (looked in {d})")
            c = yaml.safe_load((d / "format.yaml").read_text()) or {}
            chain.append((d, c))
            n = c.get("extends")
        for d, c in reversed(chain):          # parent first, child overrides
            self.dirs.insert(0, d)
            vars_ = {**cfg.get("vars", {}), **c.get("vars", {})}
            cfg.update(c)
            cfg["vars"] = vars_
        self.cfg = cfg

    def file(self, rel):
        for d in self.dirs:
            if (d / rel).exists():
                return d / rel
        return None

    def read(self, rel):
        p = self.file(rel)
        return p.read_text(encoding="utf-8") if p else None

    def snippet(self, btype):
        return self.read(f"blocks/{btype}.tpl") or self.read("blocks/default.tpl")

    @property
    def markup(self):
        return self.cfg.get("markup", "html")

    def includes(self, btype):
        inc = self.cfg.get("include")
        return btype in inc if inc else True


def available_formats():
    return sorted(p.parent.name for p in (TEMPLATES / "formats").glob("*/format.yaml"))


# --- markup --------------------------------------------------------------------------------------
class Markup:
    def __init__(self, course, kind):
        self.c, self.kind = course, kind

    def cite(self, text):
        def rep(m):
            parts = []
            for sid, loc in citations(m.group(0)):
                src = self.c.sources.get(sid, {})
                label = src.get("short", sid) + (f", {loc}" if loc else "")
                if self.kind == "html":
                    parts.append(f'<a class="cite" href="#ref-{html.escape(sid)}" title="{html.escape(src.get("citation", ""))}">{html.escape(label)}</a>')
                else:
                    parts.append(label)
            return "(" + "; ".join(parts) + ")"
        return CITE_RE.sub(rep, text)

    def block(self, text):
        """Markdown block text -> output markup."""
        text = self.cite(text or "")
        if self.kind == "html":
            return _md.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
        return text

    def inline(self, text):
        """One-line text (titles, attribute values)."""
        text = self.cite(text or "")
        if self.kind == "html":
            out = _md.markdown(text)
            return re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S)
        return text

    def plain(self, text):
        """Plain text for narration / attributes: no markup, one line."""
        text = re.sub(r"\[@[^\]]+\]", "", text or "")
        text = re.sub(r"(?m)^\s*(?:[-*+]|\d+\.)\s+", "", text)          # list markers (narration must not start a list)
        text = re.sub(r"(?m)^\s*\|.*\|\s*$", "", text)                  # table rows
        text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
        text = re.sub(r"[*_`#>]", "", text)
        return " ".join(text.split())

    def attr(self, text):
        return html.escape(self.plain(text), quote=True) if self.kind == "html" else self.plain(text)


def first_sentence(text, limit=220):
    m = re.match(r"(.+?[.!?])(\s|$)", text)
    s = m.group(1) if m else text
    return s if len(s) <= limit else s[:limit].rsplit(" ", 1)[0] + " …"


def jsonify(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


# --- builders ------------------------------------------------------------------------------------
def i18n_vars(course):
    return {"T-" + k.upper(): v for k, v in course.i18n.items()}


def course_vars(course, fmt, mk):
    s = course.spec
    state = core_state(course)
    cred = s.get("credential") or {}
    v = {
        "COURSE-ID": course.id,
        "COURSE-TITLE": mk.inline(s.get("title", "")) if mk.kind == "html" else s.get("title", ""),
        "COURSE-TITLE-PLAIN": mk.attr(s.get("title", "")),
        "COURSE-SUBTITLE": mk.inline(s.get("subtitle", "")),
        "COURSE-DESCRIPTION": mk.block(s.get("description", "")),
        "COMMENT": mk.plain(s.get("subtitle") or s.get("title", "")).replace(":", " –"),
        "AUDIENCE": mk.block(s.get("audience", "")),
        "AUTHOR": s.get("author", ""),
        "EMAIL": s.get("email", ""),
        "LANGUAGE": course.language,
        "NARRATOR": course.i18n.get("narrator", "US English Female"),
        "TOTAL-HOURS": f"{float(s.get('total_hours') or 0):g}",
        "ECTS": f"{s.get('ects')}" if s.get("ects") else "",
        "UNIT-COUNT": str(len(course.units)),
        "AWARDING-BODY": mk.inline(cred.get("awarding_body", "")),
        "VERSION": state["version"],
        "STAMP": mk.inline(state["label"]),
        "BUILD-DATE": dt.date.today().isoformat(),
        "FORMAT": fmt.name,
    }
    v.update(i18n_vars(course))
    v.update({k: (str(val) if val is not None else "") for k, val in fmt.cfg.get("vars", {}).items()})
    return v


def sim_src(course, b):
    sid = b.attrs.get("sim", "")
    preset = b.attrs.get("preset", "")
    return f"simulations/{sid}.html" + (f"?{preset}" if preset else "")


def block_vars(course, fmt, mk, b, base):
    v = dict(base)
    v.update({
        "ID": b.id, "TYPE": b.type, "MINUTES": str(b.minutes),
        "TITLE": mk.inline(b.title) if mk.kind == "html" else b.title,
        "TITLE-PLAIN": mk.attr(b.title),
        "BODY": mk.block(b.body),
        "SAVE-KEY": f"{course.id}:{b.id}",
        "OUTCOMES": ", ".join(b.attrs.get("outcomes", []) or []),
        "NARRATION": mk.plain(b.fields.get("say") or first_sentence(mk.plain(b.body)) or b.title),
    })
    for name in ("key", "say", "myth", "fact", "predict", "observe", "explain", "fallback", "purpose", "task",
                 "show", "output", "prompt", "params", "slide"):
        v["F-" + name.upper()] = mk.block(b.fields.get(name, "")) if b.fields.get(name) else ""
        v["P-" + name.upper()] = mk.plain(b.fields.get(name, ""))
    for name in ("url", "accessed", "sim", "preset", "height"):
        v["A-" + name.upper()] = mk.attr(b.attrs.get(name, "")) if mk.kind == "html" else b.attrs.get(name, "")
    if b.type == "simulation":
        meta = (course.sims.get(b.attrs.get("sim")) or {}).get("meta") or {}
        v["SIM-SRC"] = html.escape(sim_src(course, b), quote=True) if mk.kind == "html" else sim_src(course, b)
        v["SIM-TITLE"] = mk.attr(meta.get("title", b.attrs.get("sim", "")))
        v["SIM-HEIGHT"] = str(b.attrs.get("height") or meta.get("height") or 560)
    else:
        v["SIM-SRC"] = v["SIM-TITLE"] = v["SIM-HEIGHT"] = ""
    v["SLIDE-BODY"] = v["F-SLIDE"] or v["BODY"]
    v["CRITERIA"] = ", ".join(b.attrs.get("criteria", []) or []) if b.type == "evidence" else ""
    crit = []
    if b.type == "evidence":
        unit = course.unit(b.unit)
        for kid in b.attrs.get("criteria", []) or []:
            k = next((k for k in (unit.criteria() if unit else []) if k.get("id") == kid), {})
            crit.append(f"- **{kid}** ({k.get('competency', '')}) {k.get('descriptor', '')}")
    v["CRITERIA-LIST"] = mk.block("\n".join(crit)) if crit else ""
    return v


def unit_sources(course, unit):
    ids = []
    for b in unit.blocks:
        for sid, _ in citations(b.text()):
            if sid not in ids:
                ids.append(sid)
        for sid in b.attrs.get("sources", []) or []:
            if sid not in ids:
                ids.append(sid)
    return [course.sources[s] | {"id": s} for s in ids if s in course.sources]


def sources_markup(mk, srcs):
    if not srcs:
        return ""
    if mk.kind == "html":
        items = []
        for s in srcs:
            url = f' <a href="{html.escape(s["url"])}">{html.escape(s["url"])}</a>' if s.get("url") else ""
            items.append(f'<li id="ref-{html.escape(s["id"])}">{mk.inline(s.get("citation", ""))}{url}</li>')
        return "<ol class=\"sources\">\n" + "\n".join(items) + "\n</ol>"
    return "\n".join(f"{i}. {s.get('citation', '')}" + (f" <{s['url']}>" if s.get("url") else "") for i, s in enumerate(srcs, 1))


def unit_file(fmt, unit):
    pattern = fmt.cfg.get("unit_file", "{id}{ext}")
    return pattern.format(id=unit.id, slug=unit.slug, ext=fmt.cfg.get("extension", ".html"))


def unit_vars(course, fmt, mk, unit, idx, base):
    units = course.units
    v = dict(base)
    v.update({
        "UNIT-ID": unit.id, "UNIT-INDEX": str(idx + 1),
        "UNIT-TITLE": mk.inline(unit.title) if mk.kind == "html" else unit.title,
        "UNIT-TITLE-PLAIN": mk.attr(unit.title),
        "UNIT-HOURS": f"{unit.hours:g}",
        "UNIT-MINUTES": str(sum(b.minutes for b in unit.blocks)),
        "UNIT-INTRO": mk.block(unit.spec.get("intro", "")),
        "OUTCOMES": mk.block("\n".join(f"- **{o['id']}** {o.get('text', '')}" for o in unit.outcomes())),
        "COMPETENCIES": mk.block("\n".join(f"- **{cid}** {next((k.get('statement', '') for k in course.competencies() if k.get('id') == cid), '')}"
                                           for cid in unit.spec.get("competencies") or [])),
        "SOURCES": sources_markup(mk, unit_sources(course, unit)),
        "ASSESSMENT": mk.block(ev.unit_rubric_md(course, unit, heading="###")),
        "PREV-HREF": unit_file(fmt, units[idx - 1]) if idx > 0 else "",
        "PREV-TITLE": mk.attr(units[idx - 1].title) if idx > 0 else "",
        "NEXT-HREF": unit_file(fmt, units[idx + 1]) if idx + 1 < len(units) else "",
        "NEXT-TITLE": mk.attr(units[idx + 1].title) if idx + 1 < len(units) else "",
        "UNITS-NAV": "\n".join(
            f'<li class="{"current" if u is unit else ""}"><a href="{unit_file(fmt, u)}">{u.id} · {html.escape(u.title)}</a></li>'
            for u in units),
    })
    data = {
        "course": course.id, "unit": unit.id, "title": unit.title,
        "units": [{"id": u.id, "title": u.title, "file": unit_file(fmt, u), "blocks": [b.id for b in u.blocks if fmt.includes(b.type)],
                   "minutes": sum(b.minutes for b in u.blocks if fmt.includes(b.type))} for u in units],
        "blocks": [{"id": b.id, "type": b.type, "title": b.title, "minutes": b.minutes} for b in unit.blocks if fmt.includes(b.type)],
        "saveKeys": [f"{course.id}:{b.id}" for b in unit.blocks if b.type in ("reflection", "evidence") and fmt.includes(b.type)],
    }
    v["DATA-JSON"] = jsonify(data)
    return v


def index_vars(course, fmt, mk, base):
    v = dict(base)
    card = fmt.read("parts/unit-card.tpl") or "<li><a href=\"%%HREF%%\">%%UNIT-ID%% · %%UNIT-TITLE%%</a></li>"
    cards = []
    for i, u in enumerate(course.units):
        cv = dict(base)
        cv.update({"HREF": unit_file(fmt, u), "UNIT-ID": u.id, "UNIT-INDEX": str(i + 1), "UNIT-TITLE": html.escape(u.title),
                   "UNIT-HOURS": f"{u.hours:g}", "UNIT-INTRO": mk.inline(u.spec.get("intro", "")),
                   "COMPETENCIES": ", ".join(u.spec.get("competencies") or []),
                   "OUTCOMES": mk.block("\n".join(f"- {o.get('text', '')}" for o in u.outcomes()))})
        cards.append(fill(card, cv, f"{fmt.name}/parts/unit-card.tpl"))
    v.update({
        "UNIT-CARDS": "\n".join(cards),
        "DESCRIPTOR": mk.block(ev.descriptor_md(course).split("\n", 2)[2]),
        "STACKED": mk.block(ev.stacked_md(course).split("\n", 2)[2]),
        "COMPETENCY-LIST": mk.block("\n".join(f"- **{k['id']}** {k.get('statement', '')}" for k in course.competencies())),
        "DATA-JSON": jsonify({
            "course": course.id, "unit": None, "title": course.title,
            "units": [{"id": u.id, "title": u.title, "file": unit_file(fmt, u),
                       "blocks": [b.id for b in u.blocks if fmt.includes(b.type)],
                       "minutes": sum(b.minutes for b in u.blocks if fmt.includes(b.type)),
                       "saveKeys": [f"{course.id}:{b.id}" for b in u.blocks if b.type in ("reflection", "evidence")],
                       "prompts": {f"{course.id}:{b.id}": {"unit": u.id, "type": b.type, "title": b.title,
                                                         "prompt": mk.plain(b.fields.get("prompt") or b.fields.get("task", ""))}
                                   for b in u.blocks if b.type in ("reflection", "evidence")}}
                      for u in course.units],
            "blocks": [], "saveKeys": []}),
    })
    return v


def build(course, fmt_name, out_root=None, only_units=None):
    fmt = Format(fmt_name)
    mk = Markup(course, fmt.markup)
    out = Path(out_root or course.root / "build" / fmt_name)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    base = course_vars(course, fmt, mk)
    written = []
    used_sims = set()
    for idx, unit in enumerate(course.units):
        if only_units and unit.id not in only_units:
            continue
        parts = []
        for b in unit.blocks:
            if not fmt.includes(b.type):
                continue
            tpl = fmt.snippet(b.type)
            if tpl is None:
                raise TemplateError(f"format {fmt.name}: no blocks/{b.type}.tpl and no blocks/default.tpl")
            parts.append(fill(tpl, block_vars(course, fmt, mk, b, base), f"{fmt.name}/blocks/{b.type}.tpl").strip("\n"))
            if b.type == "simulation":
                used_sims.add(b.attrs.get("sim"))
        uv = unit_vars(course, fmt, mk, unit, idx, base)
        uv["BLOCKS"] = ("\n\n" if fmt.markup != "html" else "\n").join(parts)
        page = fill(fmt.read(fmt.cfg.get("unit_template", "unit.tpl")), uv, f"{fmt.name}/unit.tpl")
        target = out / unit_file(fmt, unit)
        target.write_text(page.rstrip() + "\n", encoding="utf-8")
        written.append(target)
    if fmt.cfg.get("index_template"):
        page = fill(fmt.read(fmt.cfg["index_template"]), index_vars(course, fmt, mk, base), f"{fmt.name}/index.tpl")
        target = out / fmt.cfg.get("index_file", "index.html")
        target.write_text(page.rstrip() + "\n", encoding="utf-8")
        written.append(target)
    for d in reversed(fmt.dirs):                         # parent assets first, child overrides
        if (d / "assets").is_dir():
            shutil.copytree(d / "assets", out / "assets", dirs_exist_ok=True)
    if fmt.cfg.get("simulations", True) and used_sims:
        (out / "simulations").mkdir(exist_ok=True)
        for sid in sorted(used_sims):
            p = course.sims.get(sid, {}).get("path")
            if p:
                shutil.copy2(p, out / "simulations" / p.name)
    for extra in fmt.cfg.get("course_files", []) or []:   # e.g. assets/ of the course itself
        src = course.root / extra
        if src.is_dir():
            shutil.copytree(src, out / extra, dirs_exist_ok=True)
    if fmt.cfg.get("evaluation_docs"):
        d = out / "evaluation"
        d.mkdir(exist_ok=True)
        for u in course.units:
            (d / f"{u.id}-evaluation.md").write_text(ev.unit_rubric_md(course, u, heading="#") + "\n", encoding="utf-8")
        (d / "stacked-evaluation.md").write_text(ev.stacked_md(course), encoding="utf-8")
        (d / "credential-descriptor.md").write_text(ev.descriptor_md(course), encoding="utf-8")
    return fmt, out, written
