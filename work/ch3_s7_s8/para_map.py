#!/usr/bin/env python3
"""Geometric printed-paragraph map from the 1916 page images.

Per page:
  1. grayscale -> Otsu binary inverse (ink = white)
  2. horizontal projection -> text-line bands; the rule under the running head and
     the running head itself (all ink above y=340) are dropped
  3. per line: ink bounding box, rightmost column carrying a real glyph
     (>= 30% of the band height, so faint show-through is ignored), and the
     x of the first true letter -- a hanging opening quote („) sits low in the
     band and is stepped over, because the print hangs it into the indent
  4. block lefts are learned per page: leftmost stable cluster = body block (B0);
     a second stable cluster >= 70 px right of it = indented block quotation (BQ)
  5. paragraph start = first letter >= block left + 30 px, corroborated by the
     preceding line being short (a short final line + the next line's indent)

Geometry only. The OCR text layer is never consulted.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

INDENT_PX = 30
BLOCK_GAP_PX = 70
HEADER_MAX_Y = 340


def measure(path: Path):
    img = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    h, w = img.shape
    blur = cv2.GaussianBlur(img, (3, 3), 0)
    _, bw = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    proj = (bw > 0).sum(axis=1)
    thr = max(3, int(0.004 * w))
    on = proj > thr

    bands, i, n = [], 0, len(on)
    while i < n:
        if on[i]:
            j = i
            while j + 1 < n and on[j + 1]:
                j += 1
            bands.append((i, j))
            i = j + 1
        else:
            i += 1

    lines = []
    for (a, b) in bands:
        sub = bw[a:b + 1, :] > 0
        cols = np.where(sub.any(axis=0))[0]
        if not len(cols):
            continue
        span, height = cols.max() - cols.min(), b - a + 1
        if height <= 16 and span > 0.80 * w:          # rule under running head
            continue
        if a < HEADER_MAX_Y or height < 20 or span < 0.06 * w:
            continue

        colh = sub.sum(axis=0)
        rc = np.where(colh >= max(6, 0.30 * height))[0]
        x_right_hi = int(rc.max()) if len(rc) else int(cols.max())

        # ink present in the upper 45% of the band?
        upper = sub[: int(0.45 * height), :].any(axis=0)
        x_left = int(cols.min())
        win = slice(x_left, min(w, x_left + 55))
        hanging = not upper[win].any()
        if hanging:
            nxt = np.where(upper[x_left + 55:])[0]
            x_glyph = int(x_left + 55 + nxt.min()) if len(nxt) else x_left
        else:
            x_glyph = x_left

        lines.append({
            "y0": int(a), "y1": int(b), "h": int(height),
            "x_left": x_left, "x_right": int(cols.max()),
            "x_right_hi": x_right_hi, "x_glyph": x_glyph,
            "hanging_quote": bool(hanging),
        })
    return w, h, lines


def cluster_centers(vals, tol=9, min_members=5):
    vals = sorted(vals)
    groups, cur = [], [vals[0]]
    for v in vals[1:]:
        if v - cur[-1] <= tol:
            cur.append(v)
        else:
            groups.append(cur)
            cur = [v]
    groups.append(cur)
    groups = [g for g in groups if len(g) >= min_members]
    return [int(round(float(np.mean(g)))) for g in sorted(groups, key=len, reverse=True)]


def classify(path: Path):
    w, h, lines = measure(path)
    if not lines:
        return {"page": path.name, "lines": []}
    centers = cluster_centers([ln["x_glyph"] for ln in lines])
    centers.sort()
    B0 = centers[0]
    BQ = None
    for c in centers[1:]:
        if c >= B0 + BLOCK_GAP_PX:
            BQ = c
            break
    for ln in lines:
        x = ln["x_glyph"]
        if BQ is not None and x >= B0 + BLOCK_GAP_PX:
            ln["block"], ln["base"] = "quote", BQ
        else:
            ln["block"], ln["base"] = "body", B0
        ln["indent_px"] = x - ln["base"]
        ln["para_start"] = ln["indent_px"] >= INDENT_PX
    rights = sorted(ln["x_right_hi"] for ln in lines)
    block_right = rights[int(0.95 * (len(rights) - 1))]
    for ln in lines:
        ln["short"] = ln["x_right_hi"] < block_right - 0.055 * w
    # corroborate: a paragraph start must follow a short line (or a heading gap)
    for k, ln in enumerate(lines):
        prev = lines[k - 1] if k else None
        ln["after_short"] = bool(prev and prev["short"])
    return {"page": path.name, "w": w, "h": h, "B0": B0, "BQ": BQ,
            "block_right": int(block_right), "lines": lines}


def main():
    d = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
    rep = {}
    for p in sorted(d.glob("p*.jpg")):
        rep[p.name] = classify(p)

    for page, r in rep.items():
        print(f"\n{page}  B0={r['B0']} BQ={r['BQ']} right={r['block_right']} "
              f"{r['w']}x{r['h']}")
        for k, ln in enumerate(r["lines"]):
            fl = []
            if ln["para_start"]:
                fl.append("PARA-START")
            if ln["para_start"] and ln["after_short"]:
                fl.append("confirmed")
            if ln["short"]:
                fl.append("short")
            if ln["hanging_quote"]:
                fl.append("hangs-quote")
            print(f"  {k:2d} y={ln['y0']:4d} L={ln['x_left']:4d} G={ln['x_glyph']:4d} "
                  f"base={ln['base']:4d} ind={ln['indent_px']:+4d} "
                  f"Rhi={ln['x_right_hi']:4d} [{ln['block']}] {' '.join(fl)}")

    print("\n=== paragraph starts ===")
    for page, r in rep.items():
        st = [(k, r["lines"][k]["after_short"])
              for k, ln in enumerate(r["lines"]) if ln["para_start"]]
        print(f"{page}: lines={len(r['lines'])} starts(idx,confirmed)={st}")
    Path("geom_report.json").write_text(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
