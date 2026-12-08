#!/usr/bin/env python3
"""Micro-credential pipeline CLI.

  python3 tools/mc.py new courses/<folder> --id MC-X --title "…"     scaffold a course from templates/course
  python3 tools/mc.py validate courses/<folder>                       QG1 design spec + QG2 liquid core content
  python3 tools/mc.py build courses/<folder> [--format all|md-slides|html-slides|self-learning|scorm]
                                                                      render core content into formats (+ QG5 build gate)
  python3 tools/mc.py evaluation courses/<folder>                     unit rubrics, stacked evaluation, EU descriptor
  python3 tools/mc.py diff courses/<folder>                           changes since the last released core version
  python3 tools/mc.py review courses/<folder>                         QG4: create qa/review-pending.md for a human reviewer
  python3 tools/mc.py release courses/<folder> --bump minor --rationale "…"
                                                                      QG3: gate, archive, manifest, changelog, QA record
  python3 tools/mc.py feedback courses/<folder> --source learner --summary "…"
                                                                      log learner / peer feedback (decided before next release)
  python3 tools/mc.py status [courses/<folder> …]                     one line per course
  python3 tools/mc.py check-links courses/<folder>                    HTTP check of every resource URL (network)
  python3 tools/mc.py formats                                         list format templates
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mclib import evaluation as ev                       # noqa: E402
from mclib import release as rel                         # noqa: E402
from mclib.buildcheck import check_build                 # noqa: E402
from mclib.model import PIPELINE, TEMPLATES, load_course  # noqa: E402
from mclib.render import Format, TemplateError, available_formats, build  # noqa: E402
from mclib.scorm import package                          # noqa: E402
from mclib.validate import open_feedback, print_report, validate  # noqa: E402


def cmd_new(a):
    dest = Path(a.course)
    if dest.exists() and any(dest.iterdir()):
        sys.exit(f"{dest} exists and is not empty")
    shutil.copytree(TEMPLATES / "course", dest, dirs_exist_ok=True)
    spec = dest / "microcredential.yaml"
    spec.write_text(spec.read_text().replace("MC-NEW", a.id).replace("Title of the micro-credential", a.title))
    print(f"created {dest}\nnext: fill microcredential.yaml (QG1), write core/*.md (QG2), then `mc.py validate {dest}`")


def cmd_validate(a):
    c = load_course(a.course)
    r = validate(c)
    if a.json:
        print(json.dumps({"ok": r.ok(), "findings": [f.__dict__ for f in r.findings], "coverage": r.coverage}, indent=2, default=str))
    else:
        print_report(c, r, a.verbose)
    return 0 if r.ok() else 1


def cmd_build(a):
    c = load_course(a.course)
    r = validate(c)
    if not r.ok() and not a.force:
        print_report(c, r)
        sys.exit("build refused: validation errors (use --force for a preview build of a broken course)")
    names = available_formats() if a.format == ["all"] else a.format
    status = 0
    for name in names:
        fmt = Format(name)
        try:
            if fmt.cfg.get("package") == "scorm12":
                out = c.root / "build" / name
                if out.exists():
                    shutil.rmtree(out)
                stage = out / "_stage"
                _, _, written = build(c, name, out_root=stage)
                problems = check_build(stage)
                zips = package(c, fmt, stage, out)
                problems += check_build(out)
                shutil.rmtree(stage)
                written = zips
            else:
                _, out, written = build(c, name)
                problems = check_build(out)
        except TemplateError as e:
            print(f"✗ {name}: {e}")
            status = 1
            continue
        mark = "✓" if not problems else "✗"
        print(f"{mark} {name:14} {len(written)} files → {out.relative_to(c.root)}")
        for p in problems:
            print(f"    ✗ {p}")
        status |= bool(problems)
    state = rel.core_state(c)
    print(f"\n  {state['label']}")
    return status


def cmd_evaluation(a):
    c = load_course(a.course)
    d = c.root / "evaluation"
    d.mkdir(exist_ok=True)
    for u in c.units:
        (d / f"{u.id}-evaluation.md").write_text(ev.unit_rubric_md(c, u, heading="#") + "\n", encoding="utf-8")
    (d / "stacked-evaluation.md").write_text(ev.stacked_md(c), encoding="utf-8")
    (d / "credential-descriptor.md").write_text(ev.descriptor_md(c), encoding="utf-8")
    print(f"wrote {len(c.units) + 2} files to {d}")


def cmd_diff(a):
    c = load_course(a.course)
    prev, changes, patch = rel.diff(c)
    print(f"since {'v' + prev if prev else '(no release yet)'}:")
    for ch in changes or ["no changes"]:
        print("  " + ch)
    if a.patch and patch:
        print("\n" + patch)


def cmd_review(a):
    c = load_course(a.course)
    r = validate(c)
    p = c.root / "qa" / "review-pending.md"
    if p.exists() and not a.overwrite:
        sys.exit(f"{p} exists – complete it, or pass --overwrite to regenerate")
    p.parent.mkdir(exist_ok=True)
    p.write_text(rel.review_template(c, r), encoding="utf-8")
    print(f"wrote {p.relative_to(c.root)} · validation {'PASS' if r.ok() else 'FAIL'}\n"
          "a human reviewer fills reviewer:, ticks every box, sets decision: approve – then `mc.py release`")


def cmd_release(a):
    c = load_course(a.course)
    r = validate(c)
    version, problems = rel.release(c, r, a.bump, a.rationale, a.allow_regression, open_feedback(c))
    if problems:
        print("release refused (QG3/QG4):")
        for p in problems:
            print("  ✗ " + p)
        return 1
    print(f"released {c.id} core content v{version} → core/_archive/v{version}, qa/runs/v{version}/, CHANGELOG.md")


def cmd_feedback(a):
    c = load_course(a.course)
    d = c.root / "qa" / "feedback"
    d.mkdir(parents=True, exist_ok=True)
    n = len(list(d.glob("FB-*.md"))) + 1
    p = d / f"FB-{dt.date.today():%Y%m%d}-{n:02d}.md"
    tpl = (TEMPLATES / "course" / "qa" / "feedback" / "_TEMPLATE.md").read_text()
    p.write_text(tpl.replace("%%SOURCE%%", a.source).replace("%%SUMMARY%%", a.summary.replace('"', "'"))
                    .replace("%%DATE%%", dt.date.today().isoformat()).replace("%%UNIT%%", a.unit or "all")
                    .replace("%%DETAIL%%", a.detail or ""), encoding="utf-8")
    print(f"logged {p.relative_to(c.root)} (status: open – decide it: accepted | declined | implemented)")


def cmd_status(a):
    paths = [Path(p) for p in a.courses] or sorted(p.parent for p in (PIPELINE / "courses").glob("*/microcredential.yaml"))
    if not paths:
        print("no courses yet – `python3 tools/mc.py new courses/<folder> --id MC-X --title \"…\"`")
    for p in paths:
        c = load_course(p)
        r = validate(c)
        fb = len(open_feedback(c))
        state = rel.core_state(c)
        print(f"{c.id:12} {('PASS' if r.ok() else 'FAIL'):4} · {len(r.errors)} err {len(r.warnings)} warn · "
              f"{len(c.units)} units / {c.spec.get('total_hours')} h · open feedback {fb} · {state['label']}")


def _http(url):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "mc-pipeline-linkcheck/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, resp.read(4096)
    except Exception as e:  # noqa: BLE001
        if "CERTIFICATE_VERIFY_FAILED" in repr(e):
            return "local-SSL", b""
        return getattr(e, "code", None) or type(e).__name__, b""


def cmd_check_links(a):
    """✓ reachable · ~ exists but the site blocks automated clients (check by hand once) · ✗ broken."""
    c = load_course(a.course)
    bad = 0
    targets = [(b.id, b.attrs.get("url")) for b in c.all_blocks() if b.type == "resource"]
    targets += [(f"src:{sid}", src["url"]) for sid, src in c.sources.items() if src.get("url")]
    for bid, url in targets:
        m = re.match(r"https?://(?:dx\.)?doi\.org/(10\..+)$", url)
        if m:                                   # DOIs: ask the DOI handle system whether the DOI exists
            code, body = _http(f"https://doi.org/api/handles/{m.group(1)}")
            mark = "✓" if code == 200 and b'"responseCode":1' in body.replace(b" ", b"") else "✗"
            note = "DOI registered" if mark == "✓" else f"DOI lookup {code}"
        else:
            code, _ = _http(url)
            mark = "✓" if code == 200 else "~" if code in (202, 401, 403, 429, "local-SSL") else "✗"
            note = str(code) + (" (this Python lacks the site's CA certificate – check in a browser)" if code == "local-SSL"
                                else " (site blocks automated clients – check in a browser)" if mark == "~" else "")
        bad += mark == "✗"
        print(f"{mark} {bid:20} {url}  · {note}")
    return 1 if bad else 0


def cmd_formats(a):
    for name in available_formats():
        f = Format(name)
        print(f"{name:14} {f.cfg.get('label', '')} · markup {f.markup}" + (f" · extends {f.cfg['extends']}" if f.cfg.get("extends") else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("new"); p.add_argument("course"); p.add_argument("--id", required=True); p.add_argument("--title", required=True); p.set_defaults(f=cmd_new)
    p = sp.add_parser("validate"); p.add_argument("course"); p.add_argument("--json", action="store_true"); p.add_argument("-v", "--verbose", action="store_true"); p.set_defaults(f=cmd_validate)
    p = sp.add_parser("build"); p.add_argument("course"); p.add_argument("--format", nargs="+", default=["all"]); p.add_argument("--force", action="store_true"); p.set_defaults(f=cmd_build)
    p = sp.add_parser("evaluation"); p.add_argument("course"); p.set_defaults(f=cmd_evaluation)
    p = sp.add_parser("diff"); p.add_argument("course"); p.add_argument("--patch", action="store_true"); p.set_defaults(f=cmd_diff)
    p = sp.add_parser("review"); p.add_argument("course"); p.add_argument("--overwrite", action="store_true"); p.set_defaults(f=cmd_review)
    p = sp.add_parser("release"); p.add_argument("course"); p.add_argument("--bump", choices=rel.BUMPS, required=True)
    p.add_argument("--rationale", required=True); p.add_argument("--allow-regression"); p.set_defaults(f=cmd_release)
    p = sp.add_parser("feedback"); p.add_argument("course"); p.add_argument("--source", required=True, choices=["learner", "peer", "reviewer", "stakeholder", "author"])
    p.add_argument("--summary", required=True); p.add_argument("--unit"); p.add_argument("--detail"); p.set_defaults(f=cmd_feedback)
    p = sp.add_parser("status"); p.add_argument("courses", nargs="*"); p.set_defaults(f=cmd_status)
    p = sp.add_parser("check-links"); p.add_argument("course"); p.set_defaults(f=cmd_check_links)
    p = sp.add_parser("formats"); p.set_defaults(f=cmd_formats)
    a = ap.parse_args()
    sys.exit(a.f(a) or 0)


if __name__ == "__main__":
    main()
