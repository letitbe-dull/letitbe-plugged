#!/usr/bin/env python3
"""checkpoint_gate.py — PreToolUse gate for the fucking-design skill.

Hard-enforces the step->checkpoint sequence: the next work step is BLOCKED until
the previous step's checkpoint has been logged as PASS in checkpoint-log.md.

Decisions are returned as JSON on stdout with exit 0, never via exit 2. That is
deliberate: it lets hooks.json fall back between interpreters (`python3 ... ||
python ...`) without the fallback firing on a legitimate block. An exit-2 block
would be indistinguishable from "interpreter missing" to the shell.

Two rules keep it from deadlocking:

  1. A Write whose path ends in `checkpoint-log.md` is ALWAYS allowed — that write
     is how a PASS gets recorded, so gating it would make PASS impossible.
  2. No log means the skill is not running, so everything is allowed. This hook is
     global once the plugin is installed; it must stay inert in unrelated projects.

Tune GATED_TOOLS / LOG_NAME below if the skill's steps change.
"""
import json
import re
import sys
import time
from pathlib import Path

LOG_NAME = "checkpoint-log.md"
# Tools whose invocation marks the start of a work step and must be gated.
GATED_TOOLS = {"WebSearch", "Write"}
# A log not touched within this many seconds is treated as stale (a previous run's
# leftover) and ignored — the gate goes inert rather than judging this run against
# last run's verdicts. An active run rewrites the log at every checkpoint, so its
# mtime stays fresh; only an abandoned log ages out.
STALE_AFTER_SECONDS = 3 * 60 * 60  # 3 hours
# How deep below the project root to look for the log. The skill writes it at the
# root; a couple of levels covers a monorepo package without walking the tree.
MAX_DEPTH = 2
SKIP_DIRS = {
    ".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build",
    ".next", "target", "vendor", ".cache", "coverage",
}


def candidate_logs(root: Path):
    """Yield checkpoint-log.md paths at or shallowly below root.

    A bounded, pruned walk — not `glob('**/...')`. This runs on every Write and
    every WebSearch in every project, so it must not touch node_modules.
    """
    def walk(directory: Path, depth: int):
        log = directory / LOG_NAME
        if log.is_file():
            yield log
        if depth >= MAX_DEPTH:
            return
        try:
            entries = list(directory.iterdir())
        except OSError:
            return
        for entry in entries:
            if entry.is_dir() and entry.name not in SKIP_DIRS and not entry.name.startswith("."):
                yield from walk(entry, depth + 1)

    yield from walk(root, 0)


def find_log(root: Path) -> Path | None:
    """Return the most recently modified *fresh* log, or None.

    Newest wins so a second, older log lying around cannot be judged against. A log
    older than STALE_AFTER_SECONDS is a previous-run leftover: skip it, so a stale
    PASS can't wave a new run's first step through and a stale REDO can't block it.
    """
    now = time.time()
    fresh = []
    for path in candidate_logs(root):
        try:
            age = now - path.stat().st_mtime
        except OSError:
            continue
        if age <= STALE_AFTER_SECONDS:
            fresh.append((age, path))
    if not fresh:
        return None
    return min(fresh)[1]


def last_verdict(text: str) -> str | None:
    verdicts = re.findall(r"Verdict:\s*(\w+)", text, re.IGNORECASE)
    return verdicts[-1].upper() if verdicts else None


def read_payload() -> dict:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except (json.JSONDecodeError, ValueError):
        return {}
    return payload if isinstance(payload, dict) else {}


def target_path(payload: dict) -> str:
    tool_input = payload.get("tool_input") or {}
    return str(tool_input.get("file_path") or tool_input.get("path") or "")


def allow() -> int:
    """Say nothing and exit clean: the tool call follows the normal permission flow."""
    return 0


def deny(reason: str) -> int:
    json.dump({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }, sys.stdout)
    return 0


def main() -> int:
    payload = read_payload()

    if payload.get("tool_name") not in GATED_TOOLS:
        return allow()

    # Rule 1: the checkpoint-log write itself is always allowed.
    if target_path(payload).replace("\\", "/").endswith(LOG_NAME):
        return allow()

    # Rule 2: gate only once the skill is actually running. Step 0 creates the log;
    # no log means fucking-design is not active and this must not interfere.
    root = Path(payload.get("cwd") or Path.cwd())
    log = find_log(root)
    if log is None:
        return allow()

    try:
        verdict = last_verdict(log.read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return allow()

    if verdict == "PASS":
        return allow()

    return deny(
        f"fucking-design checkpoint gate: the last verdict in {log.name} is "
        f"{verdict or 'MISSING'}, not PASS. Complete the self-review for the step you "
        "just finished — restate the ask, judge intent and provenance, append a PASS "
        "block — before starting the next step."
    )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # never break the user's session over a gate bug
        sys.stderr.write(f"checkpoint_gate error: {exc}\n")
        sys.exit(1)
