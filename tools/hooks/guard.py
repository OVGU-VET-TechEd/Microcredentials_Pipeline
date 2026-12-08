#!/usr/bin/env python3
"""PreToolUse guard (Write/Edit/MultiEdit) for Claude Code: keeps the QA trail trustworthy.

Blocks (exit 2, reason on stderr → shown to the agent):
  - edits of released snapshots, manifests, QA run records and generated builds (only `mc.py` writes them)
  - an agent setting `reviewer:`, ticking boxes or `decision: approve` in qa/review-pending.md (QG4 is human)

Activation is the user's decision: see tools/hooks/README.md.
"""
import json
import re
import sys

data = json.load(sys.stdin)
inp = data.get("tool_input") or {}
path = (inp.get("file_path") or inp.get("notebook_path") or "").replace("\\", "/")

PROTECTED = [
    (r"/core/_archive/", "released snapshots are immutable – change core/*.md and run `mc.py release`"),
    (r"/core/manifest\.json$", "the manifest is written only by `mc.py release`"),
    (r"/qa/runs/", "QA run records are immutable"),
    (r"/build/", "build output is generated – change core content or templates/formats and run `mc.py build`"),
]
for pattern, why in PROTECTED:
    if re.search(pattern, path):
        print(f"Blocked: {path} – {why}.", file=sys.stderr)
        sys.exit(2)

if path.endswith("/qa/review-pending.md"):
    texts = [inp.get("content") or "", inp.get("new_string") or ""]
    texts += [e.get("new_string", "") for e in inp.get("edits") or []]
    joined = "\n".join(texts)
    if (re.search(r"^decision:\s*approve", joined, re.M | re.I)
            or re.search(r'^reviewer:\s*"?[^"\s#]', joined, re.M)
            or re.search(r"^\s*- \[x\]", joined, re.M | re.I)):
        print("Blocked: the pedagogical review (QG4) is done by a human reviewer. Ask the user to complete "
              "qa/review-pending.md (reviewer, ticks, decision) – an agent must not approve a release.", file=sys.stderr)
        sys.exit(2)
sys.exit(0)
