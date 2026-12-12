# OpenKuyper — alignment and typography proof package

Prepared 19 October 2026 from the attached Kuyper_Vol1_3col_Foreword_ChI_ChII.html.

## Status and scope

These are corrected-span TYPOGRAPHY PROOFS, not a corrected full edition. Three units have been reconstructed and manually checked for matching source spans: Foreword printed p. VII; complete Chapter I section 1, printed pp. 1–3; complete Chapter II section 4, printed pp. 92–93. The two complete sections use shared section-level units, not independently paired page slices. Internal output-page breaks are not claimed to be bilingual alignment anchors.

No Notion manuscript, original HTML, scan, or original PDF has been modified. The full 213-page WORKING_PROOF PDF generated separately retains known defects and is not the recommended publication file.

## Typography results

All variants: A4 landscape, 297 × 210 mm; margins 12 mm; gutters 4 mm; columns 88.3333 mm; Georgia embedded TrueType body font; line height 1.25 × body size; paragraph spacer 0.4 × body size. Notes fixed at 9 pt / 12 pt leading. All comparison text is selectable/searchable vector text.

| Variant | Body | Leading | PDF pages, including notes |
|---|---:|---:|---:|
| A — current point size | 9.5 pt | 11.875 pt | 9 |
| B — minus 10 percent | 8.55 pt | 10.6875 pt | 7 |
| C — minus 15 percent | 8.075 pt | 10.09375 pt | 7 |

The original HTML specifies 9.5 pt / 1.42 leading (13.49 pt), 4 pt paragraph margins, a Palatino/Iowan/Georgia font stack, max-width 280 mm, 4 mm gutters, and A4 landscape with 12 mm margins. Its nominal 280 mm maximum exceeds the 273 mm printable width. Whether this caused scaling or overrun in the user's original PDF cannot be established without that PDF and its generation settings. Variant A is the original POINT SIZE within the corrected proof geometry, not an unchanged baseline export.

Recommendation: B, 8.55 pt, as the provisional candidate. C saves no pages in this test and reduces readability further. The letter-size mismatch with the facsimile is reduced, not eliminated; original typography has different proportions. Matching total heights is not an alignment method.

Scans are preserved at source pixel resolution, with no upscaling, lossy recompression or distortion. Typical source width 920 pixels displayed at 88.333 mm yields approximately 265 effective pixels per inch, not 300. One visually checked excerpt of printed p. 3 is cropped at [0,0,920,565] in the embedded image's pixel coordinate system; this retains section 1 and excludes section 2. The printed page number and running heading remain visible. Crop coordinates are in the manifest. Other proof scans are uncropped. No all-page crop or deskew operation was performed.

## Implemented alignment repairs in the proofs

1. Foreword p. VII: retain the Dutch text through “voor hetgeen”; end English at the corresponding “for what”. The displaced continuation beginning “our fathers…” is excluded from THIS PROOF UNIT, not deleted from the manuscript. The proof is an excerpt, not the complete Foreword. The sentence remains unfinished at the authentic source-page boundary.
2. Chapter I section 1: combine the entire section across printed pp. 1–3; join the export fragments “o” and “utset” without adding lexical characters; reconnect the two Dutch page-boundary paragraph continuations with a word space. Stop both text streams at their shared section end. Crop the p. 3 facsimile before section 2.
3. Chapter I section 1 notes: move the [1]–[5] definitions and their continuation paragraphs out of main text into the proof's separate notes page. Preserve section-specific numbering. The Foreword note [1] remains separately labelled.
4. Chapter II section 4: combine complete section text and both facsimile pages into one explicitly labelled two-page source unit. Rejoin the Dutch paragraph at the p. 92/93 boundary with a space. Permit independent output-page continuations within the shared unit instead of asserting inaccurate page-level correspondence.
5. Produce stable unit IDs and a manifest recording exact included Dutch/English paragraphs, source image rows, and verification scope.

## Full-input structural findings — not a full semantic certification

The attachment contains 99 facsimile rows, 99 Dutch cells, and 99 English cells. It contains 26 apparent chunk-start markers per language, although the advertised scope comprises 29 sections including the Foreword. Sections I.7, I.9, and I.11 begin without those markers. Marker counts alone therefore cannot drive a complete rebuild.

At least 34 paragraphs start with numbered note definitions inside the English main-text column (approximately 2,192 whitespace-separated words). Their continuations may lack a numbered start. There are also 26 separate editorial-notes lists, whose relationship to the inline definitions needs reconciliation; the package does NOT assume all notes are duplicates. The archived original_apparatus.html is an evidence extraction, NOT a complete reconciled apparatus. Its labels state the limitation.

Manually observed word-fragment joins across English page cells include:
- pp. 1/2: o | utset
- pp. 11/12: Euro | pean (inside a translator note)
- pp. 19/20: born | e
- pp. 20/21: risin | g
- pp. 34/35: hal | f-believer
- pp. 49/50: representatio | n
- pp. 56/57: tha | t
- pp. 58/59: w | as
- pp. 63/64: c | oast
- pp. 64/65: gove | rnment
- pp. 80/81: a | s
- pp. 84/85: w | hat

These are evidence of unsafe export slicing, not merely ordinary PDF line wraps. Only the o|utset case has been repaired in the delivered proof units; the others remain on the full-rebuild checklist.

### Newly confirmed substantive coverage gap

The Dutch cell for printed p. 16 contains only the opening paragraph of section 7 (199 characters, excluding the artificial numeric marker). It does NOT contain the concluding section-6 paragraph present at the top of the original printed page. The original PDF at /data/ch2/vol1.pdf, zero-based page index 31, includes the paragraph beginning “In niets echter is hiermede aan de krachtige opleving van het zedelijke te kort gedaan” and ending “Het Kindeke in de kribbe te Bethlehem strekke ten bewijze.” The English counterpart (“In nothing, however, is the vigorous revival of the moral thereby impaired…”) occurs in the previous English cell.

This is omitted Dutch content in the comparison export, not a reason to delete corresponding English. It must be recovered from the authorized Dutch witness and checked against the scan before full publication. No Dutch wording was invented or inserted into these proofs to conceal the gap.

Inspection of the live section-7 Dutch page confirms a full section-7 witness exists. It does not by itself resolve the missing section-6 tail.

## Root-cause certainty

The attachment demonstrably mixes apparatus into the English stream and applies unsafe/mismatched page cuts. The actual code that generated this 99-row artifact, and its applicable AGENTS.md, were not available in this sandbox. A separate older reader-generation pipeline was found but not assumed to be the target pipeline. The exact upstream algorithm responsible for these defects has therefore NOT been established. These proof repairs use explicit inspected anchors, not a guessed correction to repository code. No claim is made that an upstream repository has been fixed.

## Validation

Automated on all three variants:
- PDF extraction from each main-text column exactly matches reconstructed proof-unit text after WHITESPACE-ONLY normalization and removal of discretionary soft hyphens. Lexical characters and substantive punctuation are retained.
- Embedded Georgia/Georgia Bold fonts verified with pdffonts.
- No source-span text dropped to force one-page proofs; continuation pages retained.
- Original resolution preserved in embedded images.
- Bookmarks added for the three proof units.
- Exact boundary assertions for the p. VII and o|utset examples are included in the build script.

Visual: inspected rendered B proof pages for the Foreword and dense Chapter II content. All proof pages exported as PNG at 144 dpi for inspection. No actual laptop, phone, or accessibility-screen-reader test was conducted. Reading order is checked by column-clipped extraction, not asserted as fully tagged PDF accessibility. Helvetica labels use standard PDF fonts; body fonts are embedded.

## Remaining before a publication-ready full PDF

- Obtain/inspect the actual generator and its repository instructions.
- Recover the omitted section-6 Dutch tail from the authoritative witness.
- Build and verify alignment manifests across ALL included sections; use paragraph/section groupings where page cuts cannot be justified.
- Reconcile the entire footnote apparatus, including continuations and restarted numbers.
- Repair all confirmed sliced words and restore paragraph boundaries from the source, not from heuristics.
- Perform full-scope source-vs-export coverage checks and inspect every exceptional scan crop.
- Complete rendered-page overlap/clipping review and laptop/phone viewport checks.
- Obtain typography approval before the final full rebuild.

## Reproduction

Dependencies: Python 3; beautifulsoup4, Pillow, reportlab, pymupdf; Georgia TrueType fonts.

Place the supplied original HTML at /data/Kuyper_original.html. The script does not modify it.
Run:

    python3 /data/build_alignment_proofs.py

The script currently uses sandbox absolute paths; adjust paths/font locations when transferring to the repository. It writes outputs under /data/OpenKuyper_alignment_proofs. All source text and image-row mappings for the three proof units are recorded in alignment_manifest.json.

Approve B provisionally, choose A or C, or request a revised proof. The complete edition remains unapproved.
