#!/usr/bin/env python3
"""Show the post-edit EN paragraphs 10 (§7 ¶9) and 11 (§7 ¶10) and the three §8 joins."""
import json

for f, want in (("en7_blocks_after.json", (9, 10)), ("en8_blocks_after.json", (0, 1))):
    d = json.load(open(f))
    blocks = [b for b in d["results"] if b["type"] in ("paragraph", "quote")]
    print(f"### {f}")
    for i in want:
        txt = "".join(x.get("plain_text", "") for x in blocks[i][blocks[i]["type"]]["rich_text"])
        print(f"\n-- block {i} ({blocks[i]['type']}) --\n{txt}")
