#!/usr/bin/env python3
"""SessionStart hook for Claude Code: one status line per course (validation, open feedback, released/draft)."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
out = subprocess.run([sys.executable, str(root / "tools" / "mc.py"), "status"], capture_output=True, text=True, timeout=60)
print("Micro-credential pipeline – course status:\n" + (out.stdout.strip() or out.stderr.strip()))
