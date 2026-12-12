# OpenKuyper

An English translation of Abraham Kuyper's *Antirevolutionaire Staatkunde*
(Vol. 1, 1916–17), built in public view from the Dutch original: cleaned OCR,
draft-and-adjudication translation pipeline, sentence-correspondence
alignment, and lexicon tooling. Work in progress — chapters are marked
Drafted until reviewed.

## Sources and provenance

Dutch page scans are public-domain copies via the Internet Archive
(see NOTICE.md for identifiers, collections, and the public-domain basis).
Dutch OCR text in `source-materials/` and `manuscript/` is transcribed from
those scans. The English translation is the project author's own work
(CC BY 4.0, see NOTICE.md).

## Method

Dutch text is OCR-cleaned against the printed page, translated through
multiple drafts plus adjudication, and aligned sentence-by-sentence under a
documented correspondence schema (1:1 by default; every merge/split
deviation rule-labelled). Paragraphing follows the printed indents.
Alignment evidence lives in `OpenKuyper_alignment_proofs/` and
`work/ch3_s7_s8/`; terminology is checked against the project lexicon
(`termbase/`, `openkuyper-consolidated-lexicon-tooling/`).

## Contents

- `manuscript/` — chapter texts and page records (Vol. 1)
- `volume-01/` — Foreword (NL/EN)
- `source-materials/` — Dutch source texts and scans (public domain, see NOTICE)
- `OpenKuyper_alignment_proofs/` — NL→EN alignment proofs
- `work/` — worked examples (state-capitalization pass; Ch. III §§7–8 review)
- `termbase/`, `config/`, `workflow/` — terminology rules and checker
- `openkuyper-consolidated-lexicon-tooling/`, `scripts/`, `pipeline/` — lexicon tooling and translation pipeline code (MIT, see LICENSE)

## Licence

Per-component: public-domain Dutch sources and scans (NOTICE.md);
English translation and project texts CC BY 4.0 (NOTICE.md);
software MIT (LICENSE).
