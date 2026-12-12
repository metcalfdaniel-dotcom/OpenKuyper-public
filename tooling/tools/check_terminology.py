#!/usr/bin/env python3
"""check_terminology.py - NONPRODUCTION OpenKuyper terminology / OCR-artifact checker.

Scope: mechanical detection only. This script cannot judge whether a rendering is
interpretively correct; it flags candidates for a qualified human reviewer.

Forbidden renderings embedded below are taken from the OpenKuyper Translation
Ruleset & Toolkit (v1) - "Ruleset v1". Each rule is tagged with its source.

Usage:
    python3 check_terminology.py <draft.md>

Exit codes:
    0  PASS  - no findings
    1  FAIL  - numbered findings, each with the file line number

Python 3.11+, standard library only. No network access.
"""

from __future__ import annotations

import json
import os
import re
import sys

# ---------------------------------------------------------------------------
# Ruleset v1 - forbidden renderings
#
# Ruleset v1 fixes the approved English rendering of Kuyper's Dutch terms. The
# entries below are the forbidden side of that table; the approved side is
# recorded in each finding so the reviewer can see what to substitute.
# ---------------------------------------------------------------------------

TERMBASE_PATH = os.path.expanduser("~/OpenKuyper/tooling/termbase/kuyper_termbase.json")

# (rule_id, compiled pattern, description, approved rendering per Ruleset v1)
TEXT_RULES: list[tuple[str, re.Pattern[str], str, str]] = [
    (
        "T1",
        re.compile(r"\bsphere\s+sovereignty\b", re.IGNORECASE),
        'forbidden phrase "sphere sovereignty" (Ruleset v1)',
        'render soevereiniteit in eigen kring with "circle", never "sphere"',
    ),
    (
        "T2",
        # Mechanical proxy: any occurrence of "justice" is reported because the
        # checker cannot see which Dutch word it stands for. In a Kuyper draft
        # it is a likely rendering of recht.
        re.compile(r"\bjustice\b", re.IGNORECASE),
        'word "justice" - possible rendering of recht (Ruleset v1)',
        'recht is rendered "law" / "right", not "justice"',
    ),
    (
        "T3",
        re.compile(r"\b(?:decrees?|statutes?)\b", re.IGNORECASE),
        'word "decree(s)"/"statute(s)" - possible rendering of ordinantien (Ruleset v1)',
        'ordinantien is rendered "ordinances"',
    ),
    (
        "T4",
        # Case-sensitive: only the capitalised title is the Overheid rendering.
        re.compile(r"\bthe\s+State(?:'s)?\b"),
        'phrase "the State" - possible rendering of Overheid (Ruleset v1)',
        'Overheid is rendered "the magistrate" / "the civil authority"',
    ),
    (
        "T5",
        re.compile(r"\bspheres?\b", re.IGNORECASE),
        'word "sphere" - possible rendering of kring (Ruleset v1)',
        'kring is rendered "circle"',
    ),
]

# Ruleset v1 OCR-artifact patterns (scanning damage, not translation choices).
RUNNING_HEAD = re.compile(r"^[A-Z0-9][A-Z0-9 .,;:'\"!?()&/–—-]{7,59}$")
BRACKET_INSERT = re.compile(r"\[[A-Z][a-z']*(?:\s+[a-z][a-z'’\-]*){0,4}\]")


def read_lines(path: str) -> list[str]:
    with open(path, encoding="utf-8") as handle:
        return handle.read().splitlines()


def check_line(number: int, text: str) -> list[tuple[int, str, str, str]]:
    """Return (line, rule_id, message, approved) findings for one line."""
    findings: list[tuple[int, str, str, str]] = []
    stripped = text.strip()

    phrase_hit = False
    for rule_id, pattern, message, approved in TEXT_RULES:
        match = pattern.search(text)
        if not match:
            continue
        # Do not double-report the bare word inside the already-flagged phrase.
        if rule_id == "T5" and re.search(r"\bsphere\s+sovereignty\b", text, re.IGNORECASE):
            phrase_hit = True
            continue
        findings.append((number, rule_id, f'{message}: "{match.group(0)}"', approved))
    if phrase_hit:
        pass  # T1 already recorded the phrase itself

    # OCR artifact: an all-uppercase running head line, 8-60 characters.
    if 8 <= len(stripped) <= 60 and RUNNING_HEAD.fullmatch(stripped):
        if re.search(r"[A-Z]{2,}", stripped):
            findings.append(
                (
                    number,
                    "O1",
                    f'OCR running head (all-uppercase line): "{stripped}"',
                    "delete the running head; it is scanning debris, not text",
                )
            )

    # OCR artifact: bracket-inserted sentence-initial capital phrase.
    for match in BRACKET_INSERT.finditer(text):
        findings.append(
            (
                number,
                "O2",
                f'OCR bracket-insertion: "{match.group(0)}"',
                "resolve against the page image; bracket inserts are not Kuyper's text",
            )
        )

    return findings


def termbase_note() -> str:
    """Read-only cross-check of the OpenKuyper termbase. Never modified."""
    try:
        with open(TERMBASE_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as exc:
        return f"NOTE termbase cross-check skipped ({TERMBASE_PATH} unreadable: {exc.__class__.__name__})"
    if isinstance(data, dict) and isinstance(data.get("terms"), dict):
        count = len(data["terms"])
    elif isinstance(data, dict):
        count = len(data)
    elif isinstance(data, list):
        count = len(data)
    else:
        return f"NOTE termbase cross-check skipped (unrecognised structure in {TERMBASE_PATH})"
    return f"NOTE termbase cross-check: {count} entries in {TERMBASE_PATH} (read-only)"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python3 check_terminology.py <draft.md>", file=sys.stderr)
        return 2
    path = argv[1]
    try:
        lines = read_lines(path)
    except OSError as exc:
        print(f"ERROR cannot read {path}: {exc}", file=sys.stderr)
        return 2

    findings: list[tuple[int, str, str, str]] = []
    for number, text in enumerate(lines, start=1):
        findings.extend(check_line(number, text))

    print(termbase_note())

    if not findings:
        print(f"PASS: {path} - no forbidden renderings or OCR artifacts found")
        return 0

    print(f"FAIL: {len(findings)} finding(s) in {path}")
    for index, (number, rule_id, message, approved) in enumerate(findings, start=1):
        print(f"{index}. line {number}: [{rule_id}] {message}")
        print(f"     approved: {approved}")
    print("Mechanical checks only; interpretive translation judgment requires human review.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
