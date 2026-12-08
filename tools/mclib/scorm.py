"""SCORM 1.2 packaging of the self-learning course.

One package for the full micro-credential (one SCO per unit + an overview SCO) and one package per unit,
so a unit can be offered on its own and stacked later (EU principle: learning pathways / stackability).
"""
from __future__ import annotations

import html
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from .render import unit_file


def _files(stage: Path, rels):
    out = []
    for rel in rels:
        p = stage / rel
        if p.is_dir():
            out += sorted(str(f.relative_to(stage)) for f in p.rglob("*") if f.is_file())
        elif p.exists():
            out.append(rel)
    return out


def manifest(tpl, ident, title, items, resources):
    """items: [(item_id, res_id, title)], resources: [(res_id, href, scormtype, files, deps)]"""
    it = "\n".join(f'      <item identifier="{i}" identifierref="{r}" isvisible="true">\n        <title>{html.escape(t)}</title>\n      </item>'
                   for i, r, t in items)
    rs = []
    for rid, href, kind, files, deps in resources:
        href_attr = f' href="{html.escape(href)}"' if href else ""
        body = "".join(f'\n      <file href="{html.escape(f)}"/>' for f in files)
        body += "".join(f'\n      <dependency identifierref="{d}"/>' for d in deps)
        rs.append(f'    <resource identifier="{rid}" type="webcontent" adlcp:scormtype="{kind}"{href_attr}>{body}\n    </resource>')
    xml = (tpl.replace("%%MANIFEST-ID%%", ident).replace("%%ORG-TITLE%%", html.escape(title))
              .replace("%%ITEMS%%", it).replace("%%RESOURCES%%", "\n".join(rs)))
    ET.fromstring(xml.encode("utf-8"))   # QG5: manifest must be well-formed XML
    return xml


def _zip(target: Path, stage: Path, files, manifest_xml):
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("imsmanifest.xml", manifest_xml)
        for f in files:
            z.write(stage / f, f)
    return target


def package(course, fmt, stage: Path, out: Path):
    tpl = fmt.read("imsmanifest.tpl")
    shared = _files(stage, ["assets"])
    safe_id = "".join(ch if ch.isalnum() else "-" for ch in course.id)
    sims_of = {u.id: sorted(f for f in {f"simulations/{b.attrs['sim']}.html" for b in u.blocks
                                        if b.type == "simulation" and fmt.includes(b.type)} if (stage / f).exists())
               for u in course.units}
    made = []

    # full credential
    items, resources = [("ITEM-OVERVIEW", "RES-OVERVIEW", course.i18n["overview"])], []
    resources.append(("RES-OVERVIEW", "index.html", "sco", ["index.html"], ["RES-SHARED"]))
    for u in course.units:
        f = unit_file(fmt, u)
        items.append((f"ITEM-{u.id}", f"RES-{u.id}", f"{u.id} · {u.title}"))
        resources.append((f"RES-{u.id}", f, "sco", [f] + sims_of[u.id], ["RES-SHARED"]))
    resources.append(("RES-SHARED", None, "asset", shared, []))
    files = ["index.html"] + [unit_file(fmt, u) for u in course.units] + shared + sorted({s for v in sims_of.values() for s in v})
    made.append(_zip(out / f"{safe_id}_full_scorm12.zip", stage, files,
                     manifest(tpl, f"{safe_id}-full", course.title, items, resources)))

    # one package per unit
    for u in course.units:
        f = unit_file(fmt, u)
        xml = manifest(tpl, f"{safe_id}-{u.id}", f"{u.id} · {u.title}", [(f"ITEM-{u.id}", f"RES-{u.id}", f"{u.id} · {u.title}")],
                       [(f"RES-{u.id}", f, "sco", [f] + sims_of[u.id], ["RES-SHARED"]), ("RES-SHARED", None, "asset", shared, [])])
        made.append(_zip(out / "units" / f"{safe_id}_{u.id}_scorm12.zip", stage, [f] + shared + sims_of[u.id], xml))
    return made
