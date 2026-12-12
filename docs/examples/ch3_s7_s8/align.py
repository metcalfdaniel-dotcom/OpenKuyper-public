#!/usr/bin/env python3
"""Sentence segmentation for the OpenKuyper NL/EN chunk pairs (alignment aid).

Rules:
  * split at . ! ? followed by whitespace and an uppercase letter or an opening
    quote, and at ?/! followed by lowercase (Dutch prints these as sentence ends)
  * never split after an abbreviation, an initial (single capital), or a number
    with a decimal point (80.000, 251bis, 24:9)
  * never split after a closing curly quote unless the next word is capitalised
  * a fragment that is only quotation marks is appended to the previous sentence
Writes <prefix>_sents.json and prints a numbered list.
"""
import json
import re
import sys
from pathlib import Path

ABBR = {
    "dr", "d", "j", "jj", "jr", "sr", "art", "no", "nr", "p", "pp", "vs", "bijv",
    "d.i", "n.l", "nl", "enz", "resp", "vgl", "prof", "mr", "st", "zgn", "etc",
    "d.w.z", "m.a.w", "b.v", "i.v.m", "o.a", "e.d", "e.a", "fig", "cap", "blz",
    "sam", "ib", "ibid", "n.1", "vgl", "afd", "hoofdst",
}


def _is_abbr(word: str) -> bool:
    w = word.lower().strip(".")
    if not w:
        return False
    if len(w) == 1:                       # initial: D. J. / R. Katholieke
        return True
    return w in ABBR


def split_sentences(text: str):
    t = re.sub(r"\s+", " ", text.replace("\n", " ")).strip()
    out, buf, i, n = [], "", 0, len(t)
    while i < n:
        ch = t[i]
        buf += ch
        if ch in ".!?":
            j = i + 1
            while j < n and t[j] == " ":
                j += 1
            nxt = t[j] if j < n else ""
            # allow a closing quote between the stop and the space
            k = i + 1
            while k < n and t[k] in "”\"’'":
                buf += t[k] if t[k] not in "”\"" else t[k]
                k += 1
            if k > i + 1:
                j = k
                while j < n and t[j] == " ":
                    j += 1
                nxt = t[j] if j < n else ""
                i = k - 1
            m = re.search(r"([\w.]+)$", buf[:-(j - (i + 1))] if j > i + 1 else buf[:-1])
            word = m.group(1) if m else ""
            digit_dot = (ch == "." and i > 0 and t[i - 1].isdigit()
                         and i + 1 < n and t[i + 1].isdigit())
            if digit_dot or _is_abbr(word):
                i += 1
                continue
            if nxt and (nxt.isupper() or nxt in "“‘"):
                out.append(buf)
                buf = ""
            elif ch in "?!" and nxt and nxt.islower():
                out.append(buf)
                buf = ""
            elif ch == "?" or ch == "!":
                pass
        elif ch == "”":
            j = i + 1
            while j < n and t[j] == " ":
                j += 1
            nxt = t[j] if j < n else ""
            if nxt and nxt.isupper():
                out.append(buf)
                buf = ""
        i += 1
    if buf.strip():
        out.append(buf)
    sents = []
    for s in out:
        s = re.sub(r"\s+", " ", s).strip()
        if not s:
            continue
        if sents and re.fullmatch(r"[\s”\"’'.,;:!?]*", s):
            sents[-1] += s
        else:
            sents.append(s)
    return sents


def main():
    for prefix in sys.argv[1:]:
        data = json.loads(Path(f"{prefix}_blocks.json").read_text())
        para, num, alls = [], 0, []
        for b in data:
            if b["type"] not in ("paragraph", "quote"):
                continue
            sents = split_sentences(b["text"])
            idx = []
            for s in sents:
                num += 1
                idx.append(num)
                alls.append({"n": num, "para": b["type"], "text": s, "words": len(s.split())})
            para.append({"type": b["type"], "sents": idx})
        Path(f"{prefix}_sents.json").write_text(json.dumps(alls, indent=1, ensure_ascii=False))
        Path(f"{prefix}_para.json").write_text(json.dumps(para, indent=1))
        print(f"\n{'='*100}\n{prefix}: {num} sentences\n{'='*100}")
        for p in para:
            print(f"[{p['type']}] {p['sents']}")
        for s in alls:
            print(f"{s['n']:3d} ({s['words']:3d}w) {s['text']}")
        print(f"\nTOTAL {prefix}: {num} sentences")


if __name__ == "__main__":
    main()
