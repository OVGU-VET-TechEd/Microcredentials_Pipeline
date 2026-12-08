"""QG5 build gate: static checks of generated outputs (every format, every build)."""
from __future__ import annotations

import re
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

LEFTOVER = re.compile(r"%%[A-Z0-9-]+%%|%%IF|%%ENDIF")


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append((tag, a[key]))


def check_html(path: Path, problems):
    text = path.read_text(encoding="utf-8")
    p = _Links()
    p.feed(text)
    for tag, ref in p.refs:
        u = urlparse(ref)
        if u.scheme in ("http", "https", "mailto", "data", "javascript") or ref.startswith("//"):
            continue
        if not u.path:
            if u.fragment and u.fragment not in p.ids:
                problems.append(f"{path.name}: anchor #{u.fragment} has no target")
            continue
        target = (path.parent / unquote(u.path)).resolve()
        if not target.exists():
            problems.append(f"{path.name}: <{tag}> points to missing file {u.path}")


def check_liascript(path: Path, problems):
    text = path.read_text(encoding="utf-8")
    slides = re.split(r"^## ", text, flags=re.M)[1:]
    for s in slides:
        title = s.split("\n", 1)[0]
        if "--{{0}}--" not in s:
            problems.append(f"{path.name}: slide '{title}' has no narration --{{{{0}}}}--")
        steps = [int(n) for n in re.findall(r"^ {6}\{\{(\d+)\}\}", s, re.M)]
        if steps and sorted(set(steps)) != list(range(1, max(steps) + 1)):
            problems.append(f"{path.name}: slide '{title}' reveal steps are not 1..n without gaps: {steps}")
        for n in steps:
            if f"--{{{{{n}}}}}--" not in s:
                problems.append(f"{path.name}: slide '{title}' step {{{{{n}}}}} has no narration")
    for i, line in enumerate(text.split("\n"), 1):
        if re.match(r"^ {4}(?!--\{\{)\S", line) and not re.match(r"^ {6}\{\{", line):
            problems.append(f"{path.name}:{i}: line indented by 4 spaces renders as code in LiaScript")
            break


def check_build(out: Path):
    problems = []
    for f in sorted(out.rglob("*")):
        if not f.is_file() or f.suffix not in (".html", ".md", ".xml"):
            continue
        if f.parent.name == "simulations" or "evaluation" in f.parts:
            continue
        text = f.read_text(encoding="utf-8")
        m = LEFTOVER.search(text)
        if m:
            problems.append(f"{f.relative_to(out)}: unfilled template code {m.group(0)}")
        if f.suffix == ".html":
            check_html(f, problems)
        elif f.suffix == ".md":
            check_liascript(f, problems)
    for z in sorted(out.rglob("*.zip")):
        with zipfile.ZipFile(z) as zf:
            names = set(zf.namelist())
            if "imsmanifest.xml" not in names:
                problems.append(f"{z.name}: imsmanifest.xml missing")
                continue
            man = zf.read("imsmanifest.xml").decode()
            for href in re.findall(r'<file href="([^"]+)"', man):
                if href not in names:
                    problems.append(f"{z.name}: manifest lists {href}, not in the package")
    return problems
