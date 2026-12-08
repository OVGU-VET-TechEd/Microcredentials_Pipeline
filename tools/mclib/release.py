"""QG3 change gate and QG4 human review: every change of the liquid core content becomes a reviewed, archived version.

  mc.py diff     what changed since the last released version
  mc.py review   create qa/review-pending.md (automated results + the pedagogical checklist for a human reviewer)
  mc.py release  gate: validation PASS · no open feedback · no lost coverage · completed review → archive + manifest + changelog
"""
from __future__ import annotations

import datetime as dt
import difflib
import hashlib
import json
import re
import shutil

from .model import TEMPLATES, split_front_matter

BUMPS = ("major", "minor", "patch")


def core_state(course):
    m = course.manifest()
    h = course.truth_hash()
    if not m:
        return {"released": False, "version": "0.0.0-draft", "label": "Draft · core content not yet released (no QA record)"}
    if m.get("hash") == h:
        return {"released": True, "version": m["version"],
                "label": f"Core content v{m['version']} · released {m['date']} · reviewed by {m.get('reviewer', '?')}"}
    return {"released": False, "version": m["version"] + "+draft",
            "label": f"Draft · core content changed since v{m['version']} ({m['date']}) – not yet reviewed"}


def bump(version, kind):
    major, minor, patch = (int(x) for x in re.match(r"(\d+)\.(\d+)\.(\d+)", version).groups())
    if kind == "major":
        return f"{major + 1}.0.0"
    if kind == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def coverage_snapshot(course):
    return {
        "competencies": {k["id"]: sorted(c["id"] for u in course.units for c in u.criteria() if c.get("competency") == k["id"])
                         for k in course.competencies()},
        "outcomes": {o["id"]: sorted(b.id for b in u.blocks if o["id"] in (b.attrs.get("outcomes") or []))
                     for u in course.units for o in u.outcomes()},
        "criteria": {c["id"]: sorted(b.id for b in u.blocks if b.type == "evidence" and c["id"] in (b.attrs.get("criteria") or []))
                     for u in course.units for c in u.criteria()},
    }


def regressions(old, new):
    """Things that were covered in the last release and are no longer covered."""
    lost = []
    for group, label in (("competencies", "competency"), ("outcomes", "outcome"), ("criteria", "criterion")):
        for key, refs in (old or {}).get(group, {}).items():
            if refs and not new.get(group, {}).get(key):
                lost.append(f"{label} {key} was covered by {', '.join(refs)} and is no longer covered")
    return lost


def diff(course):
    m = course.manifest()
    if not m:
        return None, [f"new  {f.relative_to(course.root)}" for f in course.truth_files()], ""
    arch = course.root / "core" / "_archive" / f"v{m['version']}"
    changes, chunks = [], []
    current = {str(f.relative_to(course.root)): f for f in course.truth_files()}
    previous = {str(p.relative_to(arch)): p for p in arch.rglob("*") if p.is_file() and p.name != "manifest.json"}
    for rel in sorted(set(current) | set(previous)):
        a = previous[rel].read_text(encoding="utf-8").splitlines() if rel in previous else []
        b = current[rel].read_text(encoding="utf-8").splitlines() if rel in current else []
        if a == b:
            continue
        changes.append(("new  " if rel not in previous else "gone " if rel not in current else "edit ") + rel)
        chunks.append("\n".join(difflib.unified_diff(a, b, f"v{m['version']}/{rel}", f"working/{rel}", lineterm="", n=2)))
    return m["version"], changes, "\n\n".join(chunks)


def review_template(course, report):
    tpl = (TEMPLATES / "course" / "qa" / "review-checklist.md").read_text(encoding="utf-8")
    prev, changes, _ = diff(course)
    auto = [f"- Validation: {'PASS' if report.ok() else 'FAIL'} · {len(report.errors)} errors · {len(report.warnings)} warnings"]
    auto += [f"  - ! {f.msg}" for f in report.warnings]
    auto += [f"- Changes since {('v' + prev) if prev else 'nothing (first release)'}:"] + [f"  - {c}" for c in changes or ["none"]]
    return (tpl.replace("%%COURSE-ID%%", course.id).replace("%%COURSE-TITLE%%", course.title)
               .replace("%%DATE%%", dt.date.today().isoformat()).replace("%%AUTOMATED%%", "\n".join(auto)))


def check_review(course):
    p = course.root / "qa" / "review-pending.md"
    if not p.exists():
        return None, ["no qa/review-pending.md – run `mc.py review` and let a reviewer complete it"]
    front, body, _ = split_front_matter(p.read_text(encoding="utf-8"))
    problems = []
    if not str(front.get("reviewer", "")).strip():
        problems.append("review-pending.md: reviewer: is empty")
    if str(front.get("decision", "")).strip().lower() not in ("approve", "approved"):
        problems.append("review-pending.md: decision: must be 'approve'")
    open_boxes = re.findall(r"^\s*- \[ \] (.+)$", body, re.M)
    problems += [f"review checklist item not ticked: {t[:80]}" for t in open_boxes]
    return front, problems


def release(course, report, kind, rationale, allow_regression=None, open_items=()):
    problems = []
    if not report.ok():
        problems.append(f"QG1/QG2 validation fails with {len(report.errors)} errors (run `mc.py validate`)")
    if open_items:
        problems += [f"open feedback item must be decided first: qa/feedback/{p.name}" for p, _ in open_items]
    if not rationale or len(rationale.strip()) < 10:
        problems.append("--rationale is required (why does the core content change? ≥ 10 characters)")
    m = course.manifest()
    new_cov = coverage_snapshot(course)
    lost = regressions(m.get("coverage") if m else None, new_cov)
    if lost and not allow_regression:
        problems += [f"coverage regression: {x} (pass --allow-regression \"reason\" if intended)" for x in lost]
    front, review_problems = check_review(course)
    problems += review_problems
    if m and m.get("hash") == course.truth_hash():
        problems.append(f"nothing changed since v{m['version']}")
    if problems:
        return None, problems

    version = bump(m["version"] if m else "0.0.0", kind)
    today = dt.date.today().isoformat()
    prev, changes, patch = diff(course)
    arch = course.root / "core" / "_archive" / f"v{version}"
    arch.mkdir(parents=True)
    files = {}
    for f in course.truth_files():
        rel = f.relative_to(course.root)
        (arch / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, arch / rel)
        files[str(rel)] = hashlib.sha256(f.read_bytes()).hexdigest()
    manifest = {"course": course.id, "version": version, "date": today, "previous": prev,
                "reviewer": front.get("reviewer"), "rationale": rationale.strip(),
                "allow_regression": allow_regression, "hash": course.truth_hash(), "files": files, "coverage": new_cov,
                "warnings": [f.msg for f in report.warnings]}
    (arch / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    (course.root / "core" / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

    run = course.root / "qa" / "runs" / f"v{version}"
    run.mkdir(parents=True, exist_ok=True)
    shutil.move(str(course.root / "qa" / "review-pending.md"), run / "review.md")
    (run / "diff.patch").write_text(patch or "(first release)\n", encoding="utf-8")
    decided = sorted(p.name for p in (course.root / "qa" / "feedback").glob("*.md")
                     if not p.name.startswith("_") and str(split_front_matter(p.read_text())[0].get("released_in", "")) == "")
    for name in decided:   # stamp decided feedback with the release it went into
        p = course.root / "qa" / "feedback" / name
        p.write_text(p.read_text().replace("\n---", f"\nreleased_in: v{version}\n---", 1))
    record = [f"# QA record · {course.id} v{version}", "", f"- Date: {today}", f"- Previous version: {prev or '—'}",
              f"- Reviewer: {front.get('reviewer')}", f"- Rationale: {rationale.strip()}",
              f"- Validation: PASS ({len(report.warnings)} warnings)", f"- Coverage regression accepted: {allow_regression or 'no'}",
              f"- Feedback decided in this cycle: {', '.join(decided) or 'none'}", "", "## Changed files", ""]
    record += [f"- {c}" for c in changes] + ["", "## Warnings at release", ""] + [f"- {f.msg}" for f in report.warnings] + [""]
    (run / "record.md").write_text("\n".join(record), encoding="utf-8")

    cl = course.root / "CHANGELOG.md"
    old = cl.read_text(encoding="utf-8") if cl.exists() else "# Changelog\n"
    head, _, rest = old.partition("\n")
    entry = f"\n## v{version} · {today}\n\n{rationale.strip()}\n\n- Reviewer: {front.get('reviewer')}\n" + \
            "".join(f"- {c}\n" for c in changes) + f"- QA record: qa/runs/v{version}/record.md\n"
    cl.write_text(head + "\n" + entry + rest, encoding="utf-8")
    return version, []
