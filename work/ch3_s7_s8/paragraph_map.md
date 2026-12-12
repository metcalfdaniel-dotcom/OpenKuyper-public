# Printed paragraph map — Ch III §§7–8

Geometric, from the page images only (`antirevolutionai01kuyp`, `page/n<leaf>.jpg`,
2242 × 3496; leaf = printed page + 15). No OCR text layer was consulted.

Method (`para_map.py`): Otsu binarisation → horizontal projection → text-line bands;
the running head (all ink above y = 340) and the rule beneath it are dropped; per line
the leftmost ink x and the leftmost column carrying ink in the upper 45 % of the band
("first true letter") are measured, so a hanging opening quote („) — which the 1916
compositor sets inside the indent — is stepped over rather than mistaken for the block
margin. Two block lefts are learned per page: the body block (B0) and, where the print
sets the Kouwer extract, an indented quotation block (BQ, ≈ +100 px). A line is a
printed paragraph start when its first letter sits ≥ 30 px right of its block left,
corroborated by a short preceding line.

Raw per-line geometry: `geom_report.json`. Script: `para_map.py`.

## Per-page block margins

| Page | B0 (body left) | BQ (quotation block) | text right | lines | paragraph starts (line, ink-top y) |
|---|---|---|---|---|---|
| 112 | 232 | — | 2073 | 34 | 8 · § 7 heading (y 1137, centred), 9 · ¶1 (y 1294) |
| 113 | 110 | 224 | 1948 | 39 | 25 · y 2385 (quotation opens) |
| 114 | 341 (= BQ; page is entirely the quotation) | — | 2077 | 43 | 0 · y 385, 21 · y 1751, 32 · y 2467, 40 · y 2988 |
| 115 | 229 (= BQ) | — | 1963 | 43 | 12 · y 1161, 24 · y 1944, 34 · y 2595, 42 · y 3115 |
| 116 | 225 | 323 | 2069 | 36 | 19 · y 1709 (closing ¶ of §7), 31 · § 8 heading (y 2787), 32 · §8 ¶1 (y 2941) |
| 117 | 129 | — | 1971 | 37 | 30 · y 2669 (§8 ¶2) |
| 118 | 230 | — | 2075 | 37 | none |
| 119 | 130 | — | 1964 | 34 | 22 · § 9 heading (y 2188), 23 · §9 ¶1 (y 2343) |

## § 7 — Te hoog gespannen verwachting (pp. 112–116): **11 printed paragraphs**

| ¶ | Starts | Page · y | Opening words (from the print) | Note |
|---|---|---|---|---|
| 1 | p. 112 | y 1294 | “Wat we daarentegen niet konden en niet mochten toegeven …” | begins after the § 7 heading; **p. 112 confirms the long opening paragraph**, which runs to “…waarvan ’t verslag zegt:” (p. 113) |
| 2 | p. 113 | y 2385 | “„Met de afnemende zuigelingensterfte …” | quotations are set in an **indented block** (BQ = 224 on p. 113, 341 on p. 114, 323 on p. 116): a genuine quotation block, not body paragraphs |
| 3 | p. 114 | y 385 | “„Wat hebben wetten, wat hebben waarschuwingen …” | page-top indent — the preceding ¶ ended short on p. 113 |
| 4 | p. 114 | y 1751 | “„Hand in hand met de stelselmatige beperking …” | |
| 5 | p. 114 | y 2467 | “„In 1869 heeft paus Pius IX …” | |
| 6 | p. 114 | y 2988 | “„Voor zoover echter wetten mogen gelden …” | runs over to p. 115, top line unindented (continuation) |
| 7 | p. 115 | y 1161 | “„Persoonlijk kan ik mij hierin niet …” | |
| 8 | p. 115 | y 1944 | “„Daarbij ziet men geneeskundigen en rechtsgeleerden …” | hanging „ occupies the indent; found only after the hanging-quote correction |
| 9 | p. 115 | y 2595 | “„Ook de vrouwenbeweging dreigt daartoe …” | |
| 10 | p. 115 | y 3115 | “„Diep treurig noemde spr. het …” | runs over to p. 116; ends “…kan doorboren.”” |
| 11 | p. 116 | y 1709 | “Het volsta, zoo we er nog aan toevoegen, wat Dr. Albert Hochfeld …” | **Hochfeld is quoted inline inside this paragraph** („In onze dagen … noodzakelijk is”), not as a block quotation |

The English row already carries this shape: 1 paragraph + 9 `quote` blocks + 1 paragraph
= 11. Verified against the block API (`en7_blocks_raw.json`), not against OCR.

## § 8 — Zwakheid van het Pacificisme (pp. 116–119): **2 printed paragraphs**

| ¶ | Starts | Page · y | Opening words | Note |
|---|---|---|---|---|
| 1 | p. 116 | y 2941 | “En niet anders staat het met het Pacificisme.” | begins after the § 8 heading (p. 116, y 2787); runs across pp. 117–118 |
| 2 | p. 117 | y 2669 | “Zeer stellig is het uitgaan van de ideale begeerte …” | p. 118 has no indent at all; the paragraph ends on p. 119 at “Helaas, hoe bang is het gekomen !” and § 9 begins on the same page |

The English row carries 2 paragraphs. Matches.

## Anomalies met and how they were resolved

1. **p. 113, a line missed** — the 9-character line “stonden.” fell under the initial
   15 %-width floor and was discarded, which made the following paragraph start look
   uncorroborated. Floor lowered to 6 %; the line is present in `geom_report.json`.
2. **Hanging „** — quoted paragraphs whose first glyph is the low double quote do not
   move the leftmost-ink x (p. 115 ¶8). Left edge is therefore taken from the first
   column with ink in the upper band, and only that.
3. **p. 113 line 28** — one line showed a spurious +101 px indent (a light patch on the
   scan); rejected by the short-preceding-line test. Checked visually: no indent there.
4. **p. 119** — the last two detected starts are the § 9 heading and § 9 ¶1, outside
   this assignment; § 8 ends mid-page.
