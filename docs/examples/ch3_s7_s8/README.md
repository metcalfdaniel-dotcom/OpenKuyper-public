# Ch III §§7–8 — review pass (opencode lane, 2026-10-29)

Scope: **Ch III — Essence of the State, § 7 “Te hoog gespannen verwachting” (pp. 112–116)**
and **§ 8 “Zwakheid van het Pacificisme” (pp. 116–119)**. Dutch sources are the frozen
Translation Chunks rows; Notion is the source of truth, this directory is the working
evidence and the versioned backup.

| Artifact | What it is |
|---|---|
| `paragraph_map.md` | geometric printed-paragraph map for both sections, per-page block margins, anomalies and how they were resolved |
| `para_map.py` · `geom_report.json` | the detector and its raw per-line geometry |
| `align_table_7.md` · `align_table_8.md` | NL → EN sentence-correspondence tables (§4 schema), every deviation labelled with rule ID |
| `align.py` · `make_table.py` · `print_pairs.py` · `marks_compare.py` | segmentation, table build, side-by-side review, punctuation-joint comparison |
| `terminology_report.md` | lexicon pass: canonical → Project Lexicon → Senses → dictionary, with the conflict logged |
| `change_log.md` | every English edit, before → after, with the page-image evidence |
| `snapshots/` | JSON snapshots of both English rows (blocks + properties) taken **before** writing |
| `en7_blocks_after.json` · `en8_blocks_after.json` | post-edit block state |
| `typo_gate.py` | post-edit typography check (straight quotes, double spaces, markdown chars, mark counts) |
| `*.json` · `*_text.txt` · `pairs.txt` | extracted row text and the review working set |

## Result

| | §7 | §8 |
|---|---|---|
| Printed paragraphs (image) | **11** (1 + 9 quotation + 1) | **2** |
| English paragraphs | 11 | 2 |
| Sentences NL / EN | **73 / 73** | **38 / 38** |
| Deviations | none (strict 1:1) | one licensed **M2** join (NL 19/20) |
| Em dashes NL / EN after edits | 8 / 8 (printed positions) | 2 / 2 |
| Semicolons NL / EN after edits | 6 / 6 | 0 / 1 (the one is printed; the Dutch row lost it) |
| English edits applied | 8 joints | 3 joints |
| Dutch-row defects reported (comments) | 9 | 3 |

Statuses were **not** touched: both English rows remain `Drafted`, both Dutch rows
`OCR cleaned`. Reviewed is Daniel’s signature.

## Open for Daniel

1. `Rechtstaat` — no decisioned lexicon rendering exists; “the state of right” stands.
   Candidates: “the State of Right” / bare “Rechtsstaat”.
2. Project Lexicon `kring` is **Locked → sphere** and contradicts the canonical
   `kring → circle` plus Ruleset §2. The text follows canonical + Ruleset; the Locked
   row needs correcting.
3. §7 ¶9 — the Dutch row’s four dash joints are defective against p. 116. The English
   has been aligned to the print; the Dutch row still needs Daniel’s correction.
4. Casing: `Pacificisme` (body lower case vs heading capital) and `Bond`.
5. §8 NL 19/20 — accept the M2 join or split back to a strict 1:1.
6. §7 NL 57 — English colon where the Dutch prints a comma; left unmapped deliberately.

## Method notes

Page images are `antirevolutionai01kuyp`, `page/n<leaf>.jpg` (leaf = printed page + 15,
2242 × 3496). No OCR text layer was used for any reading. Every Dutch-row slip reported
was checked on the image first; several apparent “slips” (`3 milloen`, `Arbritage`,
`Condottierri`, `Potzdam`, `Mandschoerijë`) turned out to be the 1916 print’s own
readings and are recorded as faithful rather than reported as errors.
