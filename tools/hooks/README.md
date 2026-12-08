# Optional Claude Code hooks

Two hooks make agent work on this pipeline safer. They are **not active** until you enable them – that is your
decision, because hooks change how Claude Code behaves in this folder.

| Hook | Script | Effect |
|---|---|---|
| `PreToolUse` on Write/Edit/MultiEdit | `guard.py` | Blocks agent edits of `core/_archive/`, `core/manifest.json`, `qa/runs/`, `build/`, and blocks an agent from setting the reviewer, ticking boxes or approving in `qa/review-pending.md` |
| `SessionStart` | `session_status.py` | Prints `mc.py status` (validation, open feedback, released/draft) at the start of a session |

To enable them, copy `settings.example.json` to `.claude/settings.json` in the pipeline folder (or merge it into an
existing one), or ask Claude Code to do it for you.

Note: the guard covers the editing tools, not shell commands. The decisive protection is in `mc.py release` itself,
which refuses without a completed human review.
