"""Automated quality gates QG1 (design spec) and QG2 (liquid core content).

Every check is [mechanical]: it needs no pedagogical judgement. Pedagogical checks are done by a human
reviewer in QG4 (see docs/quality-protocol.md and `mc.py review`).
"""
from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass
from pathlib import Path

from .model import BLOCK_TYPES, LEARNING_TYPES, PIPELINE, citations, split_front_matter

PLACEHOLDER = re.compile(r"⟨[^⟩]*⟩")
EU_MANDATORY = [
    ("learner_identification", "Identification of the learner"),
    ("country_region", "Country/Region of the issuer"),
    ("awarding_body", "Awarding body"),
    ("date_of_issuing", "Date of issuing"),
    ("level", "Level (EQF / QF-EHEA), if applicable"),
    ("assessment_type", "Type of assessment"),
    ("participation_form", "Form of participation in the learning activity"),
    ("quality_assurance", "Type of quality assurance used"),
]
# title, learning outcomes and notional workload are derived from the spec itself (title, units, total_hours)
EU_OPTIONAL = ["prerequisites", "supervision_identity_verification", "grade", "stackability", "further_information"]
INTERACTIVE_TYPES = {"simulation", "resource", "demo", "activity"}


@dataclass
class Finding:
    level: str   # error | warning | info
    gate: str    # QG1 | QG2
    code: str
    msg: str
    where: str = ""


class Report:
    def __init__(self):
        self.findings = []
        self.coverage = {}

    def add(self, level, gate, code, msg, where=""):
        self.findings.append(Finding(level, gate, code, msg, where))

    def err(self, *a):
        self.add("error", *a)

    def warn(self, *a):
        self.add("warning", *a)

    def info(self, *a):
        self.add("info", *a)

    @property
    def errors(self):
        return [f for f in self.findings if f.level == "error"]

    @property
    def warnings(self):
        return [f for f in self.findings if f.level == "warning"]

    def ok(self):
        return not self.errors


def open_feedback(course):
    items = []
    for p in sorted((course.root / "qa" / "feedback").glob("*.md")):
        if p.name.startswith("_"):
            continue
        front, _, _ = split_front_matter(p.read_text(encoding="utf-8"))
        if str(front.get("status", "open")).lower() == "open":
            items.append((p, front))
    return items


# --- QG1 · design spec ---------------------------------------------------------------------------
def check_spec(c, r: Report):
    s = c.spec
    for key in ["id", "title", "language", "total_hours", "audience", "units", "competencies"]:
        if not s.get(key):
            r.err("QG1", "S01", f"spec field '{key}' is missing or empty", "microcredential.yaml")

    cred = s.get("credential") or {}
    for key, label in EU_MANDATORY:
        val = cred.get(key)
        if not val:
            r.err("QG1", "S02", f"EU mandatory element missing: credential.{key} ({label})", "microcredential.yaml")
        elif PLACEHOLDER.search(str(val)):
            r.warn("QG1", "S03", f"open placeholder in credential.{key}: {val}", "microcredential.yaml")
    opt = cred.get("optional") or {}
    for key in EU_OPTIONAL:
        if PLACEHOLDER.search(str(opt.get(key, ""))):
            r.warn("QG1", "S03", f"open placeholder in credential.optional.{key}", "microcredential.yaml")

    total = float(s.get("total_hours") or 0)
    synth = float(((s.get("stacking") or {}).get("synthesis") or {}).get("hours", 0) or 0)
    unit_sum = sum(u.hours for u in c.units)
    if abs(unit_sum + synth - total) > 1e-6:
        r.err("QG1", "S04", f"unit hours ({unit_sum:g}) + synthesis ({synth:g}) ≠ total_hours ({total:g})", "microcredential.yaml")
    ects = s.get("ects")
    if ects:
        per = total / float(ects)
        if not 25 <= per <= 30:
            r.warn("QG1", "S04", f"{per:.1f} h per ECTS credit – the ECTS Users' Guide range is 25–30 h", "microcredential.yaml")

    comp_ids = [k.get("id") for k in c.competencies()]
    _dupes(r, "QG1", "S05", "competency", comp_ids)
    _dupes(r, "QG1", "S05", "unit", [u.id for u in c.units])
    _dupes(r, "QG1", "S05", "outcome", [o.get("id") for u in c.units for o in u.outcomes()])
    _dupes(r, "QG1", "S05", "criterion", [k.get("id") for u in c.units for k in u.criteria()])
    for k in c.competencies():
        if not k.get("statement"):
            r.err("QG1", "S01", f"competency {k.get('id')} has no statement", "microcredential.yaml")

    levels = [l.get("id") for l in (c.matrix.get("levels") or [])]
    if c.matrix.get("_error"):
        r.err("QG1", "S11", c.matrix["_error"], "microcredential.yaml")
    elif len(levels) < 2:
        r.err("QG1", "S11", "evaluation_matrix needs at least two levels", "microcredential.yaml")
    elif c.matrix.get("pass_level") not in levels:
        r.err("QG1", "S11", f"evaluation_matrix.pass_level '{c.matrix.get('pass_level')}' is not one of {levels}", "microcredential.yaml")

    comp_set = set(comp_ids)
    developed, evaluated = {}, {}
    for u in c.units:
        where = f"microcredential.yaml › {u.id}"
        if not u.outcomes():
            r.err("QG1", "S06", f"unit {u.id} has no learning outcomes", where)
        if not u.spec.get("competencies"):
            r.err("QG1", "S06", f"unit {u.id} names no competencies", where)
        ev = u.spec.get("evaluation") or {}
        if not u.criteria():
            r.err("QG1", "S06", f"unit {u.id} has no evaluation criteria", where)
        if not ev.get("pass_rule"):
            r.err("QG1", "S06", f"unit {u.id} has no evaluation.pass_rule", where)
        for cid in u.spec.get("competencies") or []:
            if cid not in comp_set:
                r.err("QG1", "S07", f"unit {u.id} names unknown competency {cid}", where)
            developed.setdefault(cid, []).append(u.id)
        out_ids = {o.get("id") for o in u.outcomes()}
        for o in u.outcomes():
            if not o.get("text"):
                r.err("QG1", "S01", f"outcome {o.get('id')} has no text", where)
            for cid in o.get("competencies") or []:
                if cid not in comp_set:
                    r.err("QG1", "S07", f"outcome {o.get('id')} names unknown competency {cid}", where)
        assessed_outcomes = set()
        unit_eval = set()
        for k in u.criteria():
            cid = k.get("competency")
            if cid not in comp_set:
                r.err("QG1", "S07", f"criterion {k.get('id')} names unknown competency {cid}", where)
            evaluated.setdefault(cid, []).append(k.get("id"))
            unit_eval.add(cid)
            for oid in _as_list(k.get("outcome")):
                if oid not in out_ids:
                    r.err("QG1", "S07", f"criterion {k.get('id')} names unknown outcome {oid}", where)
                assessed_outcomes.add(oid)
            if not k.get("descriptor"):
                r.err("QG1", "S01", f"criterion {k.get('id')} has no descriptor", where)
            for lvl in (k.get("levels") or {}):
                if levels and lvl not in levels:
                    r.err("QG1", "S11", f"criterion {k.get('id')} describes unknown level '{lvl}'", where)
        for cid in u.spec.get("competencies") or []:
            if cid not in unit_eval:
                r.err("QG1", "S09", f"unit {u.id} develops {cid} but no criterion of the unit evaluates it", where)
        for oid in out_ids - assessed_outcomes:
            r.err("QG1", "S10", f"outcome {oid} is not assessed by any criterion", where)

    for cid in comp_ids:
        if cid not in developed:
            r.err("QG1", "S08", f"competency {cid} is not developed in any unit", "microcredential.yaml")
        if cid not in evaluated:
            r.err("QG1", "S08", f"competency {cid} is never evaluated", "microcredential.yaml")
    r.coverage["competencies"] = {cid: {"units": developed.get(cid, []), "criteria": evaluated.get(cid, [])} for cid in comp_ids}

    if not (s.get("stacking") or {}).get("rule"):
        r.err("QG1", "S12", "stacking.rule is missing (how unit evaluations combine into the full credential)", "microcredential.yaml")

    fw = s.get("framework") or {}
    if fw.get("ref"):
        if not any((b / fw["ref"]).exists() for b in (c.root, PIPELINE)):
            r.err("QG1", "S13", f"framework.ref not found: {fw['ref']}", "microcredential.yaml")
    else:
        r.info("QG1", "S13", "no competency framework mapped (framework slot empty)", "microcredential.yaml")


# --- QG2 · liquid core content -------------------------------------------------------------------
def check_core(c, r: Report):
    q = c.quality()
    tol = float(q.get("time_tolerance", 0.05))
    review_months = int(q.get("resource_review_months", 12))
    today = dt.date.today()
    lint = q.get("lint") or []
    required_types = q.get("required_block_types") or []
    min_interactive = q.get("min_interactive_share")
    all_ids = []
    used_sources = set()

    for u in c.units:
        for e in u.parse_errors:
            r.err("QG2", "C01", e)
        for line, txt in u.stray:
            r.warn("QG2", "C01", f"text outside a block is ignored by every format: '{txt}'", f"{u.core_path.name}:{line}")
        if u.front.get("unit") and u.front["unit"] != u.id:
            r.err("QG2", "C02", f"front matter says unit {u.front['unit']}, spec says {u.id}", u.core_path.name)

        out_ids = {o.get("id") for o in u.outcomes()}
        crit_ids = {k.get("id") for k in u.criteria()}
        covered_outcomes, linked_criteria = {}, set()
        minutes = 0
        interactive = 0
        types_present = set()

        for b in u.blocks:
            w = b.where()
            spec = BLOCK_TYPES.get(b.type)
            if not spec:
                r.err("QG2", "C02", f"unknown block type '{b.type}' (known: {', '.join(BLOCK_TYPES)})", w)
                continue
            types_present.add(b.type)
            if not b.id:
                r.err("QG2", "C02", f"{b.type} block without id", w)
            elif not b.id.startswith(u.id + "."):
                r.err("QG2", "C02", f"block id {b.id} must start with '{u.id}.'", w)
            all_ids.append(b.id)
            if b.minutes <= 0:
                r.err("QG2", "C03", f"{b.id}: minutes missing or not a positive integer", w)
            minutes += b.minutes
            if b.type in INTERACTIVE_TYPES:
                interactive += b.minutes
            for a in spec["attrs"]:
                if not b.attrs.get(a):
                    r.err("QG2", "C03", f"{b.id}: {b.type} needs attribute {a}=", w)
            for f in spec["fields"]:
                if not b.fields.get(f, "").strip():
                    r.err("QG2", "C03", f"{b.id}: {b.type} needs field @{f}:", w)
            if spec["body"] and not b.body.strip():
                r.err("QG2", "C03", f"{b.id}: {b.type} needs body text", w)

            for oid in b.attrs.get("outcomes", []) or []:
                if oid not in out_ids:
                    r.err("QG2", "C05", f"{b.id} refers to unknown outcome {oid}", w)
                elif b.type in LEARNING_TYPES:
                    covered_outcomes.setdefault(oid, []).append(b.id)
            if b.type == "evidence":
                for kid in b.attrs.get("criteria", []) or []:
                    if kid not in crit_ids:
                        r.err("QG2", "C06", f"{b.id} refers to unknown criterion {kid}", w)
                    linked_criteria.add(kid)

            cites = [sid for sid, _ in citations(b.text())] + list(b.attrs.get("sources", []) or [])
            for sid in cites:
                used_sources.add(sid)
                if sid not in c.sources:
                    r.err("QG2", "C07", f"{b.id} cites unknown source '{sid}'", w)

            if b.type == "resource":
                url = b.attrs.get("url", "")
                if not re.match(r"https?://", url):
                    r.err("QG2", "C08", f"{b.id}: url must start with http(s)://", w)
                try:
                    acc = dt.date.fromisoformat(b.attrs.get("accessed", ""))
                    if (today - acc).days > review_months * 30.5:
                        r.warn("QG2", "C08", f"{b.id}: link last checked {acc} – older than {review_months} months, re-check", w)
                except ValueError:
                    r.err("QG2", "C08", f"{b.id}: accessed= must be an ISO date (YYYY-MM-DD)", w)

            if b.type == "simulation":
                sim = c.sims.get(b.attrs.get("sim"))
                if not sim or sim["error"]:
                    r.err("QG2", "C09", f"{b.id}: simulation '{b.attrs.get('sim')}': {sim['error'] if sim else 'not found'}", w)
                else:
                    meta = sim["meta"]
                    for key in ("id", "title", "variables", "concepts"):
                        if key not in meta:
                            r.err("QG2", "C09", f"simulation {b.attrs.get('sim')}: sim-meta lacks '{key}'", sim["path"].name)
                    known = {v.get("name") for v in meta.get("variables", [])}
                    for pair in filter(None, b.attrs.get("preset", "").split("&")):
                        key = pair.split("=", 1)[0]
                        if key not in known:
                            r.err("QG2", "C09", f"{b.id}: preset variable '{key}' is not declared by {b.attrs.get('sim')} ({', '.join(sorted(known))})", w)

            if b.attrs.get("lint") != "off":
                fields = {k: v for k, v in b.fields.items() if not (b.type == "misconception" and k == "myth")}
                text = "\n".join([b.title, b.body, *fields.values()])
                for rule in lint:
                    for m in re.finditer(rule["pattern"], text, re.I):
                        lvl = rule.get("level", "warning")
                        r.add(lvl, "QG2", "C10", f"{b.id}: '{m.group(0)}' – {rule.get('message', 'lint rule')}", w)

        target = u.hours * 60
        if target and abs(minutes - target) > tol * target:
            r.err("QG2", "C04", f"unit {u.id}: blocks sum to {minutes} min, unit is {target:g} min (±{tol:.0%})", u.core_path.name)
        for oid in sorted(out_ids):
            if oid not in covered_outcomes:
                r.err("QG2", "C05", f"outcome {oid} is not addressed by any learning block (use outcomes={oid})", u.core_path.name)
        for kid in sorted(crit_ids - linked_criteria):
            r.err("QG2", "C06", f"criterion {kid} is not linked to any evidence block (criteria={kid})", u.core_path.name)
        for t in required_types:
            if t not in types_present:
                r.err("QG2", "C12", f"unit {u.id} has no '{t}' block (quality.required_block_types)", u.core_path.name)
        if min_interactive and minutes:
            share = interactive / minutes
            if share < float(min_interactive):
                r.err("QG2", "C11", f"unit {u.id}: {share:.0%} of time is interactive, quality.min_interactive_share is {float(min_interactive):.0%}", u.core_path.name)
        r.coverage.setdefault("units", {})[u.id] = {
            "minutes": minutes, "target": target, "interactive_share": round(interactive / minutes, 2) if minutes else 0,
            "outcomes": covered_outcomes,
        }

    _dupes(r, "QG2", "C02", "block", all_ids)
    for sid, src in c.sources.items():
        for key in ("citation", "short"):
            if not src.get(key):
                r.err("QG2", "C07", f"source {sid} lacks '{key}'", "sources.yaml")
        if sid not in used_sources:
            r.warn("QG2", "C07", f"source {sid} is never cited", "sources.yaml")

    for p, front in open_feedback(c):
        r.warn("QG2", "C13", f"open feedback item: {front.get('summary', p.stem)} – decide it before the next release", f"qa/feedback/{p.name}")


def _as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def _dupes(r, gate, code, what, ids):
    seen = set()
    for i in ids:
        if i in seen:
            r.err(gate, code, f"duplicate {what} id: {i}")
        seen.add(i)


def validate(course) -> Report:
    r = Report()
    check_spec(course, r)
    check_core(course, r)
    return r


def print_report(course, r: Report, verbose=False):
    print(f"\n{course.id} · {course.title}")
    for gate, name in (("QG1", "design spec"), ("QG2", "liquid core content")):
        fs = [f for f in r.findings if f.gate == gate and (verbose or f.level != "info")]
        e = sum(f.level == "error" for f in fs)
        w = sum(f.level == "warning" for f in fs)
        print(f"\n  {gate} {name}: {'PASS' if not e else 'FAIL'}  ({e} errors, {w} warnings)")
        for f in sorted(fs, key=lambda f: ("error", "warning", "info").index(f.level)):
            mark = {"error": "✗", "warning": "!", "info": "·"}[f.level]
            print(f"    {mark} [{f.code}] {f.msg}" + (f"  ({f.where})" if f.where else ""))
    cov = r.coverage
    if cov.get("units"):
        print("\n  Time budget and interactivity")
        for uid, d in cov["units"].items():
            print(f"    {uid}: {d['minutes']}/{d['target']:g} min · interactive {d['interactive_share']:.0%}")
    if cov.get("competencies"):
        print("\n  Competency coverage (developed in → evaluated by)")
        for cid, d in cov["competencies"].items():
            print(f"    {cid}: {', '.join(d['units']) or '—'} → {', '.join(d['criteria']) or '—'}")
    print(f"\n  Result: {'PASS' if r.ok() else 'FAIL'} · {len(r.errors)} errors · {len(r.warnings)} warnings\n")
