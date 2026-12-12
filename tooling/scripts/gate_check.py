#!/usr/bin/env python3
"""Requirements gate: registry validation, waiver expiry, findings triage.

Semantics:
  default            validate registry ids/fields
  --check-waivers    fail if any waiver is expired
  --findings FILE    triage [{rule, path}] findings against waivers:
                     expired matching waiver -> FAIL, active matching -> suppressed,
                     no matching waiver -> FAIL
  --today YYYY-MM-DD override today's date
"""
import argparse
import datetime
import fnmatch
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "requirements" / "registry.json"
WAIVERS = ROOT / "requirements" / "gate-waivers.jsonl"
REQUIRED = ("id", "title", "statement", "refs", "source")


def today(args):
    return args.today or datetime.date.today().isoformat()


def load_registry():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    seen = set()
    errors = []
    for req in data.get("requirements", []):
        for field in REQUIRED:
            if not req.get(field):
                errors.append("%s missing %s" % (req.get("id", "?"), field))
        rid = req.get("id", "")
        if not rid.startswith("REQ-"):
            errors.append("bad id: %r" % rid)
        if rid in seen:
            errors.append("duplicate id: %s" % rid)
        seen.add(rid)
    return data, errors


def load_waivers():
    waivers = []
    if not WAIVERS.exists():
        return waivers
    for no, line in enumerate(WAIVERS.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            waivers.append(json.loads(line))
        except json.JSONDecodeError as exc:
            print("bad waiver line %d: %s" % (no, exc), file=sys.stderr)
    return waivers


def check_waivers(args):
    day = today(args)
    failed = False
    for w in load_waivers():
        if w.get("expires", "") < day:
            print("EXPIRED waiver: %s %s (expired %s)" % (w.get("rule"), w.get("path"), w.get("expires")))
            failed = True
        else:
            print("active waiver: %s %s (expires %s)" % (w.get("rule"), w.get("path"), w.get("expires")))
    return 1 if failed else 0


def triage(args):
    day = today(args)
    findings = json.loads(Path(args.findings).read_text(encoding="utf-8"))
    waivers = load_waivers()
    failed = False
    for f in findings:
        rule, path = f.get("rule", ""), f.get("path", "")
        matched = [
            w for w in waivers
            if fnmatch.fnmatch(rule, w.get("rule", "")) and fnmatch.fnmatch(path, w.get("path", ""))
        ]
        active = [w for w in matched if w.get("expires", "") >= day]
        if active:
            print("SUPPRESSED %s %s (waiver expires %s)" % (rule, path, active[0]["expires"]))
        elif matched:
            print("FAIL %s %s (waiver expired %s)" % (rule, path, matched[0]["expires"]))
            failed = True
        else:
            print("FAIL %s %s (no waiver)" % (rule, path))
            failed = True
    return 1 if failed else 0


def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-waivers", action="store_true")
    parser.add_argument("--findings")
    parser.add_argument("--today")
    args = parser.parse_args(argv)

    _, errors = load_registry()
    if errors:
        for err in errors:
            print("REGISTRY ERROR: %s" % err)
        return 1
    print("registry OK: %d requirements" % len(load_registry()[0]["requirements"]))

    if args.check_waivers:
        return check_waivers(args)
    if args.findings:
        return triage(args)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
