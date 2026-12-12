# OpenKuyper

An English translation of Abraham Kuyper's *Antirevolutionaire Staatkunde*,
Volume 1 (1916–17), prepared for English readers with the Dutch original
alongside. Kuyper's political theology and constitutional argument are dense
and historically situated, and the translation keeps his argument,
terminology, and sentence structure available to readers who do not read
Dutch.

## The source text

The Dutch text is Abraham Kuyper's (1837–1920) *Antirevolutionaire
Staatkunde*, published in two volumes by J.H. Kok in Kampen in 1916. Page
scans come from the Internet Archive:

- Volume 1: https://archive.org/details/antirevolutionai01kuyp (Princeton /
  Americana collections)
- Volume 2: https://archive.org/details/antirevolutiona02kuyp (University of
  Toronto / Robarts collections)

The Dutch text and the scans are in the public domain by age. NOTICE.md
records the basis and the identifiers to cite.

## The English translation

The English translation is a working translation by Daniel Metcalf, prepared
with machine assistance and human revision. These are working drafts, not
finally reviewed text. Volume 1 has the Foreword and chapters 1 through 9.
Volume 2 has the complete Dutch OCR text and English chapter files for ten
chapters. docs/STATUS.md records what is present for each part.

## Method

The OCR text is checked against the printed page before it is used. English
drafts are adjudicated sentence by sentence against the Dutch, with one
English sentence for one Dutch sentence by default and every deviation
labeled with a rule. Paragraph breaks follow the printed indents. A termbase
and a terminology protocol fix the rendering of recurring terms. Translator's
notes explain choices where the Dutch is ambiguous.

See docs/METHOD.md for the full method.

## Repository layout

The repository separates source text, translation, documentation, proof
output, and code so that each part can be cited on its own.

- `manuscript/` — Dutch source and English translation by chapter, plus front matter.
- `source-materials/` — Dutch scans, OCR texts, and comparison corpora.
- `docs/` — method, status, and worked examples.
- `proofs/` — alignment and typography proof output.
- `tooling/` — pipeline code, termbase, and the terminology checker.

## Citation

Dutch text: Kuyper, Abraham. *Antirevolutionaire Staatkunde*. Kampen: J.H.
Kok, 1916. Internet Archive, antirevolutionai01kuyp.

Translation: Kuyper, Abraham. *Antirevolutionaire Staatkunde*, Vol. 1. Trans.
Daniel Metcalf. This repository, chapter and section.

Scans: Internet Archive, antirevolutionai01kuyp (Vol. 1) and
antirevolutiona02kuyp (Vol. 2).

## License

The English translation is licensed under CC BY 4.0, with attribution to
Daniel Metcalf. The Dutch text and the scans are in the public domain. The
tooling is licensed under MIT (see LICENSE).

This translation is not affiliated with or endorsed by any publisher or
rights holder of later editions.
