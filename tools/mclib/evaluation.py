"""Evaluation documents generated from the spec: unit rubrics, stacked evaluation, EU credential descriptor.

The rubric logic is the same for every unit (common frame), so unit evaluations can be stacked.
"""
from __future__ import annotations

from .validate import EU_MANDATORY, EU_OPTIONAL


def _cell(s):
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ").strip()


def md_table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    out += ["| " + " | ".join(_cell(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


def levels(course):
    return course.matrix.get("levels") or []


def level_text(course, criterion, level):
    return (criterion.get("levels") or {}).get(level["id"]) or level.get("descriptor", "")


def comp_label(course, cid):
    k = next((k for k in course.competencies() if k.get("id") == cid), None)
    return f"{cid}" + (f" – {k.get('short', '')}" if k and k.get("short") else "")


def evidence_blocks(unit):
    return [b for b in unit.blocks if b.type == "evidence"]


def unit_rubric_md(course, unit, heading="##"):
    t = course.i18n
    ev = unit.spec.get("evaluation") or {}
    lv = levels(course)
    lines = [f"{heading} {t['evaluation']} · {unit.id} {unit.title}", ""]
    for b in evidence_blocks(unit):
        lines += [f"**{t['evidence']}: {b.title}** ({b.minutes} min)", "", b.fields.get("task", ""), "",
                  f"**{t['output']}:** {b.fields.get('output', '')}", ""]
    lines += [f"**{t['pass-rule']}:** {ev.get('pass_rule', '')}", ""]
    head = [t["criterion"], t["competency"], t["outcome"]] + [l.get("label", l["id"]) for l in lv]
    rows = []
    for k in unit.criteria():
        outs = k.get("outcome")
        outs = ", ".join(outs) if isinstance(outs, list) else (outs or "")
        rows.append([f"**{k['id']}** {k.get('descriptor', '')}", k.get("competency", ""), outs] + [level_text(course, k, l) for l in lv])
    lines.append(md_table(head, rows))
    return "\n".join(lines)


def stacked_md(course):
    t = course.i18n
    st = course.spec.get("stacking") or {}
    lv = levels(course)
    lines = [f"# {t['stacked-evaluation']} · {course.title}", "",
             f"**{t['stacking-rule']}:** {st.get('rule', '')}", ""]
    if st.get("aggregation"):
        lines += [f"**{t['aggregation']}:** {st['aggregation']}", ""]
    if st.get("unit_records"):
        lines += [f"**{t['unit-records']}:** {st['unit_records']}", ""]
    lines += [f"## {t['competency-unit-matrix']}", ""]
    head = [t["competency"]] + [u.id for u in course.units]
    rows = []
    for k in course.competencies():
        row = [f"**{k['id']}** {k.get('short', '')}"]
        for u in course.units:
            ids = [c["id"] for c in u.criteria() if c.get("competency") == k["id"]]
            row.append(", ".join(ids) or "·")
        rows.append(row)
    lines += [md_table(head, rows), ""]
    synth = st.get("synthesis")
    if synth:
        lines += [f"## {t['synthesis']} ({synth.get('hours', 0)} h)", "", synth.get("task", ""), ""]
        if synth.get("criteria"):
            lines.append(md_table([t["criterion"], t["competency"]] + [l.get("label", l["id"]) for l in lv],
                                  [[f"**{k['id']}** {k.get('descriptor', '')}", k.get("competency", "")] +
                                   [level_text(course, k, l) for l in lv] for k in synth["criteria"]]))
            lines.append("")
    lines += [f"## {t['record-sheet']}", "",
              md_table([t["unit"], t["evidence"], t["criterion"], t["level-achieved"], t["date"], t["assessor"]],
                       [[u.id, ", ".join(b.title for b in evidence_blocks(u)), k["id"], "", "", ""]
                        for u in course.units for k in u.criteria()]), "",
              f"## {t['competency-profile']}", "",
              md_table([t["competency"], t["criteria"], t["resulting-level"]],
                       [[f"{k['id']} {k.get('short', '')}", ", ".join(c["id"] for u in course.units for c in u.criteria() if c.get("competency") == k["id"]), ""]
                        for k in course.competencies()]), "",
              f"**{t['decision']}:** ☐ {t['awarded']}  ☐ {t['not-yet-awarded']}   · {t['assessor']}: ________  · {t['date']}: ________", ""]
    return "\n".join(lines)


def descriptor_md(course):
    """EU micro-credential descriptor (mandatory + optional elements) for the full credential and each unit."""
    t = course.i18n
    s = course.spec
    cred = s.get("credential") or {}
    total = float(s.get("total_hours") or 0)
    ects = s.get("ects")
    workload = f"{total:g} h" + (f" ({ects} ECTS)" if ects else "")
    outcomes = "; ".join(f"{o['id']} {o.get('text', '')}" for u in course.units for o in u.outcomes())
    labels = dict(EU_MANDATORY)
    rows = [
        [labels["learner_identification"], cred.get("learner_identification", "")],
        ["Title of the micro-credential", s.get("title", "")],
        [labels["country_region"], cred.get("country_region", "")],
        [labels["awarding_body"], cred.get("awarding_body", "")],
        [labels["date_of_issuing"], cred.get("date_of_issuing", "")],
        ["Learning outcomes", outcomes],
        ["Notional workload", workload],
        [labels["level"], cred.get("level", "")],
        [labels["assessment_type"], cred.get("assessment_type", "")],
        [labels["participation_form"], cred.get("participation_form", "")],
        [labels["quality_assurance"], cred.get("quality_assurance", "")],
    ]
    opt = cred.get("optional") or {}
    opt_labels = {"prerequisites": "Prerequisites", "supervision_identity_verification": "Supervision and identity verification",
                  "grade": "Grade", "stackability": "Integration / stackability options", "further_information": "Further information"}
    lines = [f"# {t['descriptor']} · {s.get('title', '')}", "",
             f"{t['descriptor-intro']}", "",
             f"## {t['mandatory-elements']}", "", md_table([t["element"], t["value"]], rows), "",
             f"## {t['optional-elements']}", "",
             md_table([t["element"], t["value"]], [[opt_labels[k], opt.get(k, "")] for k in EU_OPTIONAL if opt.get(k)]), "",
             f"## {t['units-standalone']}", "",
             md_table([t["unit"], t["hours"], "ECTS", t["competencies"], t["learning-outcomes"]],
                      [[f"{u.id} {u.title}", f"{u.hours:g}", f"{u.hours / total * float(ects):.2f}" if ects and total else "",
                        ", ".join(u.spec.get("competencies") or []), "; ".join(f"{o['id']} {o.get('text', '')}" for o in u.outcomes())]
                       for u in course.units]), "",
             f"## {t['competencies']}", "",
             md_table(["ID", t["competency"], t["framework-ref"]],
                      [[k["id"], k.get("statement", ""), k.get("framework_ref") or "—"] for k in course.competencies()]), ""]
    return "\n".join(lines)
