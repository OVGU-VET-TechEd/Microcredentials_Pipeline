"""Load a micro-credential course: spec, liquid core content, sources, simulations, evaluation matrix.

Everything the other modules need is read here, so validate / render / release all see the same model.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    raise SystemExit("PyYAML is missing: pip install -r requirements.txt")

PIPELINE = Path(__file__).resolve().parents[2]
TEMPLATES = PIPELINE / "templates"
SLOTS = PIPELINE / "slots"

# --- core content syntax ------------------------------------------------------------------------
BLOCK_OPEN = re.compile(r"^:::\s*([a-z][a-z0-9-]*)\b(.*)$")
BLOCK_CLOSE = re.compile(r"^:::\s*$")
ATTR = re.compile(r'([a-z][a-z0-9-]*)=(?:"([^"]*)"|(\S+))')
FIELD = re.compile(r"^@([a-z][a-z0-9-]*):\s?(.*)$")
CITE = re.compile(r"\[(@[^\]]+)\]")
LIST_ATTRS = {"outcomes", "competencies", "sources", "criteria"}

# Block vocabulary of the liquid core content. Every format decides how (and whether) it shows a type.
#   attrs  = required header attributes (besides id, minutes)
#   fields = required @fields
#   body   = body text required
BLOCK_TYPES = {
    "hook":          dict(attrs=["title"], fields=[], body=True,  doc="Opening case or question that makes the unit matter"),
    "concept":       dict(attrs=["title"], fields=[], body=True,  doc="Explanation of one idea; optional @key, @say"),
    "example":       dict(attrs=["title"], fields=[], body=True,  doc="Worked example or case"),
    "misconception": dict(attrs=["title"], fields=["myth", "fact"], body=False, doc="Common wrong belief, the correct view, body = why"),
    "simulation":    dict(attrs=["title", "sim"], fields=["predict", "observe", "explain", "fallback"], body=False,
                          doc="Interactive simulation (Predict-Observe-Explain); attr preset=k=v&k=v"),
    "resource":      dict(attrs=["title", "url", "accessed"], fields=["purpose", "task", "fallback"], body=False,
                          doc="External webpage with a purpose, a task and a fallback"),
    "demo":          dict(attrs=["title"], fields=["show"], body=False, doc="Something to show live; @say = talking points"),
    "activity":      dict(attrs=["title"], fields=[], body=True,  doc="Hands-on task; optional @output"),
    "reflection":    dict(attrs=["title"], fields=["prompt"], body=False, doc="Reflection prompt (saved in the learner journal)"),
    "transfer":      dict(attrs=["title"], fields=[], body=True,  doc="Transfer to the learners' own (teaching) practice"),
    "evidence":      dict(attrs=["title", "criteria"], fields=["task", "output"], body=False,
                          doc="Assessment task; produces the evidence that the unit evaluation rates"),
    "summary":       dict(attrs=["title"], fields=[], body=True,  doc="Takeaways; optional @key"),
}
LEARNING_TYPES = set(BLOCK_TYPES) - {"evidence"}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@dataclass
class Block:
    type: str
    attrs: dict
    body: str
    fields: dict
    line: int
    file: Path
    unit: str

    @property
    def id(self) -> str:
        return self.attrs.get("id", "")

    @property
    def title(self) -> str:
        return self.attrs.get("title", "")

    @property
    def minutes(self) -> int:
        try:
            return int(self.attrs.get("minutes", 0))
        except ValueError:
            return 0

    def where(self) -> str:
        return f"{self.file.name}:{self.line}"

    def text(self) -> str:
        return "\n".join([self.title, self.body, *self.fields.values()])


@dataclass
class Unit:
    spec: dict
    core_path: Path
    front: dict = field(default_factory=dict)
    blocks: list = field(default_factory=list)
    stray: list = field(default_factory=list)   # (line, text) outside blocks
    parse_errors: list = field(default_factory=list)

    @property
    def id(self):
        return self.spec.get("id", "")

    @property
    def title(self):
        return self.spec.get("title", "")

    @property
    def hours(self) -> float:
        return float(self.spec.get("hours", 0))

    @property
    def slug(self):
        return f"{self.id}-" + re.sub(r"[^a-z0-9]+", "-", self.title.lower()).strip("-")[:40]

    def outcomes(self):
        return self.spec.get("outcomes", []) or []

    def criteria(self):
        return (self.spec.get("evaluation") or {}).get("criteria", []) or []


@dataclass
class Course:
    root: Path
    spec: dict
    units: list
    sources: dict
    sims: dict          # sim id -> {"path": Path, "meta": dict | None, "error": str | None}
    matrix: dict
    i18n: dict

    @property
    def id(self):
        return self.spec.get("id", self.root.name)

    @property
    def title(self):
        return self.spec.get("title", "")

    @property
    def language(self):
        return self.spec.get("language", "en")

    def unit(self, uid):
        return next((u for u in self.units if u.id == uid), None)

    def competencies(self):
        return self.spec.get("competencies", []) or []

    def all_blocks(self):
        for u in self.units:
            yield from u.blocks

    def quality(self):
        return self.spec.get("quality", {}) or {}

    # files that make up the "truth" of the course: spec, core, sources, local simulations
    def truth_files(self):
        files = [self.root / "microcredential.yaml", self.root / "sources.yaml"]
        files += sorted((self.root / "core").glob("*.md"))
        files += sorted((self.root / "simulations").glob("*.html"))
        return [f for f in files if f.exists()]

    def truth_hash(self):
        h = hashlib.sha256()
        for f in self.truth_files():
            h.update(str(f.relative_to(self.root)).encode())
            h.update(f.read_bytes())
        return h.hexdigest()

    def manifest(self):
        p = self.root / "core" / "manifest.json"
        return json.loads(p.read_text()) if p.exists() else None


# --- parsing -------------------------------------------------------------------------------------
def split_front_matter(text):
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            front = yaml.safe_load(text[4:end]) or {}
            rest_start = text.find("\n", end + 4)
            offset = text[: rest_start + 1].count("\n") if rest_start != -1 else 0
            return front, text[rest_start + 1:] if rest_start != -1 else "", offset
    return {}, text, 0


def parse_attrs(s):
    attrs = {}
    for m in ATTR.finditer(s):
        key, val = m.group(1), m.group(2) if m.group(2) is not None else m.group(3)
        attrs[key] = [v.strip() for v in val.split(",") if v.strip()] if key in LIST_ATTRS else val
    return attrs


def parse_core(path: Path, unit_id: str) -> Unit:
    unit = Unit(spec={}, core_path=path)
    text = path.read_text(encoding="utf-8")
    unit.front, body, offset = split_front_matter(text)
    cur = None
    fname = None
    in_code = False
    for i, line in enumerate(body.split("\n"), start=offset + 1):
        if cur is None:
            m = BLOCK_OPEN.match(line)
            if m:
                cur = Block(type=m.group(1), attrs=parse_attrs(m.group(2)), body="", fields={}, line=i, file=path, unit=unit_id)
                fname, buf, in_code = None, [], False
                continue
            if line.strip() and not line.strip().startswith("<!--"):
                unit.stray.append((i, line.strip()[:60]))
            continue
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if not in_code and BLOCK_CLOSE.match(line):
            _store(cur, fname, buf)
            cur.body = cur.body.strip("\n")
            cur.fields = {k: v.strip("\n") for k, v in cur.fields.items()}
            unit.blocks.append(cur)
            cur = None
            continue
        if not in_code and BLOCK_OPEN.match(line):
            unit.parse_errors.append(f"{path.name}:{i}: block opened inside block {cur.id or cur.type} (missing ':::'?)")
        fm = FIELD.match(line) if not in_code else None
        if fm:
            _store(cur, fname, buf)
            fname, buf = fm.group(1), [fm.group(2)]
        else:
            buf.append(line)
    if cur is not None:
        unit.parse_errors.append(f"{path.name}:{cur.line}: block {cur.id or cur.type} is never closed with ':::'")
    return unit


def _store(block, fname, buf):
    text = "\n".join(buf)
    if fname is None:
        block.body = text
    else:
        block.fields[fname] = text


def citations(text):
    """[@id], [@id, p. 3], [@a; @b] -> list of (id, locator)."""
    out = []
    for m in CITE.finditer(text):
        for part in m.group(1).split(";"):
            part = part.strip().lstrip("@")
            if not part:
                continue
            sid, _, loc = part.partition(",")
            out.append((sid.strip(), loc.strip()))
    return out


def read_sim_meta(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.search(r'<script type="application/json" id="sim-meta">(.*?)</script>', text, re.S)
    if not m:
        return None, "no <script type=\"application/json\" id=\"sim-meta\"> block"
    try:
        return json.loads(m.group(1)), None
    except json.JSONDecodeError as e:
        return None, f"sim-meta is not valid JSON: {e}"


def find_sim(course_root: Path, sim_id: str):
    for base in (course_root / "simulations", SLOTS / "simulations"):
        p = base / f"{sim_id}.html"
        if p.exists():
            return p
    return None


def load_matrix(spec, root):
    m = spec.get("evaluation_matrix") or {}
    if isinstance(m, dict) and m.get("ref"):
        ref = Path(m["ref"])
        for base in (root, PIPELINE):
            if (base / ref).exists():
                return yaml.safe_load((base / ref).read_text()) or {}
        return {"_error": f"evaluation_matrix.ref not found: {ref}"}
    return m


def load_i18n(lang):
    base = yaml.safe_load((TEMPLATES / "i18n" / "en.yaml").read_text()) or {}
    p = TEMPLATES / "i18n" / f"{lang}.yaml"
    if lang != "en" and p.exists():
        base.update(yaml.safe_load(p.read_text()) or {})
    return base


def load_course(root) -> Course:
    root = Path(root).resolve()
    spec_path = root / "microcredential.yaml"
    if not spec_path.exists():
        raise SystemExit(f"{root}: no microcredential.yaml – is this a course folder?")
    spec = yaml.safe_load(spec_path.read_text(encoding="utf-8")) or {}
    units = []
    for us in spec.get("units", []) or []:
        core = root / us.get("core", f"core/{us.get('id')}.md")
        if core.exists():
            u = parse_core(core, us.get("id", ""))
        else:
            u = Unit(spec={}, core_path=core, parse_errors=[f"core file missing: {core.relative_to(root)}"])
        u.spec = us
        units.append(u)
    src_path = root / "sources.yaml"
    raw = (yaml.safe_load(src_path.read_text(encoding="utf-8")) or {}) if src_path.exists() else {}
    sources = {s["id"]: s for s in (raw.get("sources") or []) if isinstance(s, dict) and "id" in s}
    sims = {}
    for b in (b for u in units for b in u.blocks if b.type == "simulation"):
        sid = b.attrs.get("sim")
        if sid and sid not in sims:
            p = find_sim(root, sid)
            meta, err = read_sim_meta(p) if p else (None, "simulation file not found")
            sims[sid] = {"path": p, "meta": meta, "error": err}
    return Course(root=root, spec=spec, units=units, sources=sources, sims=sims,
                  matrix=load_matrix(spec, root), i18n=load_i18n(spec.get("language", "en")))
