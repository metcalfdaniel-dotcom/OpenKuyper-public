#!/usr/bin/env python3
"""Dump a Translation Chunks row's blocks to clean text, preserving block type.

Reads JSON saved from `ntn api v1/blocks/<page_id>/children`.
Writes <prefix>_text.txt (plain paragraphs separated by a blank line) and
<prefix>_blocks.json (type + text per block).
"""
import json
import sys
from pathlib import Path


def text_of(block):
    t = block.get("type")
    payload = block.get(t, {})
    rt = payload.get("rich_text", []) if isinstance(payload, dict) else []
    return "".join(x.get("plain_text", "") for x in rt)


def main():
    src, prefix = Path(sys.argv[1]), sys.argv[2]
    data = json.loads(src.read_text())
    out, para = [], []
    for b in data.get("results", []):
        t = b.get("type")
        if t in ("paragraph", "quote", "heading_1", "heading_2", "heading_3", "callout"):
            txt = text_of(b)
            para.append({"type": t, "text": txt})
            out.append(txt)
        elif t == "child_page":
            out.append(f"[child_page] {b.get('child_page', {}).get('title', '')}")
    Path(f"{prefix}_blocks.json").write_text(json.dumps(para, indent=1, ensure_ascii=False))
    Path(f"{prefix}_text.txt").write_text("\n\n".join(x for x in out if x).strip() + "\n", encoding="utf-8")
    print(f"{prefix}: {len(out)} blocks, " + str({t: sum(1 for p in para if p['type'] == t) for t in set(p['type'] for p in para)}))


if __name__ == "__main__":
    main()
