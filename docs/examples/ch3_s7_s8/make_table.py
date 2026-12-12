#!/usr/bin/env python3
"""Emit the NL -> EN sentence-correspondence tables (Ruleset §4, schema v1).

Columns: ¶ | NL# | EN# | rule | verdict | NL (abridged) | EN (abridged).
Verdicts are keyed by (section, NL number) in VERDICTS; everything else is the
default 1:1 finding.
"""
import json
import textwrap
from pathlib import Path

VERDICTS = {
    ("§7", 1): ("1:1", "faithful. `Rechtstaat` → “the state of right” — **flagged**: no decisioned rendering (see terminology report)."),
    ("§7", 12): ("1:1", "faithful; EN had `;` for the printed comma (fixed, punctuation log #10)."),
    ("§7", 25): ("1:1", "faithful; EN carried a stray closing `”` the print does not have (fixed, punctuation log #1)."),
    ("§7", 26): ("1:1", "faithful (“vervolgde spr.” / “the speaker continued.”)."),
    ("§7", 40): ("1:1", "faithful; EN had `; yet` for the printed `, maar toch` (fixed, punctuation log #11)."),
    ("§7", 57): ("1:1", "faithful; EN prints `:` where the Dutch prints a comma — **flagged**, not edited (see notes)."),
    ("§7", 62): ("1:1", "faithful; EN carried the frozen row’s misplaced dash (print: no dash after “van”) — fixed, punctuation log #3."),
    ("§7", 63): ("1:1", "faithful; print prints “En daarom — weinig kinderen”; EN had no dash — fixed, punctuation log #4."),
    ("§7", 66): ("1:1", "faithful; dash moved to the print’s position and `;` removed (punctuation log #5)."),
    ("§7", 69): ("1:1", "faithful; the two dashes moved to the print’s positions, `;` and `:` removed (punctuation log #6)."),
    ("§7", 70): ("1:1", "faithful; opening `“` added to the Hochfeld quotation as printed (punctuation log #2)."),
    ("§7", 73): ("1:1", "faithful; closing `”` added as printed (punctuation log #2)."),
    ("§8", 7): ("1:1", "faithful; EN had `;` for the printed comma (punctuation log #7)."),
    ("§8", 10): ("1:1", "faithful; EN had `; and` for the printed `, en` (punctuation log #8)."),
    ("§8", 13): ("1:1", "faithful; EN `; but` is **printed** (p. 117) — the frozen Dutch row has lost the semicolon; EN kept, Dutch-row slip reported."),
    ("§8", 15): ("1:1", "faithful; EN had `; and` for the printed `, en` (punctuation log #9)."),
    ("§8", 19): ("M2", "licensed: the appositional numeral phrase “samen alzoo één millioen drie maal honderdduizend” (7 w.) is joined to NL 19 with a comma; the residual clause “en dit, waar …” stands as EN 20. One deviation, within the ≤5 % budget."),
    ("§8", 20): ("M2", "residual clause of NL 20 after the M2 join (see NL 19)."),
    ("§8", 38): ("1:1", "faithful; EN `!` is printed (“gekomen !”); the frozen Dutch row dropped it — Dutch-row slip reported."),
}


def abridge(s, n=90):
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


def escape(s):
    return s.replace("|", "\\|")


for nl_pre, en_pre, label in [("nl7", "en7", "§7"), ("nl8", "en8", "§8")]:
    nl = json.loads(Path(f"{nl_pre}_sents.json").read_text())
    en = json.loads(Path(f"{en_pre}_sents.json").read_text())
    paras = json.loads(Path(f"{nl_pre}_para.json").read_text())
    pidx = {}
    for i, p in enumerate(paras, start=1):
        for n in p["sents"]:
            pidx[n] = i
    out = [f"# Sentence correspondence — Ch III {label}", "",
           f"**NL {len(nl)} sentences = EN {len(en)} sentences.** Default 1:1; every "
           f"deviation is listed with the Dutch sentence number and rule ID.", "",
           "| ¶ | NL | EN | rule | verdict | NL (abridged) | EN (abridged) |",
           "|---|---|---|---|---|---|---|"]
    for a, b in zip(nl, en):
        rule, verdict = VERDICTS.get((label, a["n"]), ("1:1", "faithful."))
        out.append(f"| {pidx.get(a['n'], '')} | {a['n']} | "
                   f"{b['n']} | {rule} | {escape(verdict)} | {escape(abridge(a['text']))} | "
                   f"{escape(abridge(b['text']))} |")
    Path(f"align_table_{label.strip('§')}.md").write_text("\n".join(out) + "\n")
    print(f"wrote align_table_{label.strip('§')}.md ({len(nl)} rows)")
