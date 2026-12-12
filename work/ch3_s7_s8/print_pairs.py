#!/usr/bin/env python3
"""Print NL/EN sentence pairs side by side for semantic review."""
import json
import sys
import textwrap
from pathlib import Path

for nl_pre, en_pre in [("nl7", "en7"), ("nl8", "en8")]:
    nl = json.loads(Path(f"{nl_pre}_sents.json").read_text())
    en = json.loads(Path(f"{en_pre}_sents.json").read_text())
    print(f"\n{'#'*90}\n# {nl_pre.upper()}\n{'#'*90}")
    for a, b in zip(nl, en):
        print(f"\n[{a['n']:2d}] NL ({a['words']}w): "
              + textwrap.fill(a["text"], 150, subsequent_indent="        "))
        print(f"     EN ({b['words']}w): "
              + textwrap.fill(b["text"], 150, subsequent_indent="        "))
