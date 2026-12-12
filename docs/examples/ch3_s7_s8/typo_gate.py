#!/usr/bin/env python3
"""Typography gate on the post-edit EN rows (checklist G8/G19 subset)."""
import json
import re
import sys

for f in sys.argv[1:]:
    d = json.load(open(f))
    txt = "\n\n".join(
        "".join(x.get("plain_text", "") for x in bl[bl["type"]]["rich_text"])
        for bl in d["results"] if bl["type"] in ("paragraph", "quote")
    )
    print(f"== {f}: {len(txt)} chars")
    print(f"   straight quotes {txt.count(chr(34))} | double spaces {txt.count('  ')} "
          f"| em dash {txt.count(chr(8212))} | semicolon {txt.count(';')} "
          f"| colon {txt.count(':')} | open {txt.count(chr(8220))} | close {txt.count(chr(8221))}")
    md = [c for c in "#*_|`" if c in txt]
    print(f"   markdown chars in prose: {md}")
    for pat in (r".{35}motherhood.{55}", r".{30}few children.{30}",
                r".{35}necessary.{25}", r".{30}the day for the family.{20}",
                r".{25}In our days.{20}"):
        for m in re.finditer(pat, txt):
            print(f"   · {m.group(0)!r}")
