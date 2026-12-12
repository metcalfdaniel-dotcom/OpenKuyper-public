#!/usr/bin/env python3
"""Compare punctuation marks sentence by sentence: NL vs EN.

For each aligned pair, print the ordered sequence of marks (; : — , ? !) in the
Dutch and in the English, so a joint that the English has retyped (semicolon for
comma, em dash invented, colon dropped) is visible without reading the prose.
"""
import json
import re
from pathlib import Path

MARKS = [";", ":", "—", ",", "?", "!", "”", "“", '"']


def seq(text):
    t = text
    return [c for c in t if c in MARKS]


def squash(s):
    out = []
    for c in s:
        if not out or out[-1] != c:
            out.append(c)
    return out


for nl_pre, en_pre, label in [("nl7", "en7", "§7"), ("nl8", "en8", "§8")]:
    nl = json.loads(Path(f"{nl_pre}_sents.json").read_text())
    en = json.loads(Path(f"{en_pre}_sents.json").read_text())
    print(f"\n{'='*70}\n{label}: mark sequences NL | EN\n{'='*70}")
    for a, b in zip(nl, en):
        snl, sen = seq(a["text"]), seq(b["text"])
        same = snl == sen
        flag = "   " if same else ">> "
        print(f"{flag}[{a['n']:2d}] NL {''.join(snl)}")
        if not same:
            print(f"     {'':>3} EN {''.join(sen)}")
    # totals
    for tag, data in (("NL", nl), ("EN", en)):
        allt = " ".join(x["text"] for x in data)
        print(f"{label} {tag} totals: ; {allt.count(';')}  : {allt.count(':')}  "
              f"— {allt.count('—')}  , {allt.count(',')}  curly-open {allt.count('“')}  "
              f"curly-close {allt.count('”')}  straight {allt.count(chr(34))}")
