#!/usr/bin/env python3
"""Minimal requirements registry CLI: list / show / trace."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "requirements" / "registry.json"


def load():
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def find(entry_id):
    for req in load()["requirements"]:
        if req["id"] == entry_id:
            return req
    return None


def cmd_list():
    for req in load()["requirements"]:
        print("%s  %s" % (req["id"], req["title"]))


def cmd_show(entry_id):
    req = find(entry_id)
    if not req:
        print("unknown requirement: %s" % entry_id, file=sys.stderr)
        return 1
    print(json.dumps(req, indent=2))
    return 0


def repo_grep(entry_id):
    hits = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path == REGISTRY:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for no, line in enumerate(text.splitlines(), 1):
            if entry_id in line:
                hits.append("%s:%d: %s" % (path.relative_to(ROOT), no, line.strip()[:160]))
    return hits


def git_log(entry_id):
    try:
        out = subprocess.run(
            ["git", "log", "--oneline", "--grep", entry_id],
            cwd=str(ROOT), capture_output=True, text=True, check=False,
        ).stdout.strip()
    except OSError:
        return ""
    return out


def cmd_trace(entry_id):
    if not find(entry_id):
        print("unknown requirement: %s" % entry_id, file=sys.stderr)
        return 1
    print("== registry entry ==")
    print(json.dumps(find(entry_id), indent=2))
    print("== repo references ==")
    hits = repo_grep(entry_id)
    print("\n".join(hits) if hits else "(none outside registry)")
    print("== git log ==")
    print(git_log(entry_id) or "(none)")
    return 0


def main(argv):
    if not argv or argv[0] not in ("list", "show", "trace"):
        print("usage: requirements.py list | show REQ-NNN | trace REQ-NNN", file=sys.stderr)
        return 2
    if argv[0] == "list":
        cmd_list()
        return 0
    if len(argv) < 2:
        print("missing requirement id", file=sys.stderr)
        return 2
    return cmd_show(argv[1]) if argv[0] == "show" else cmd_trace(argv[1])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
