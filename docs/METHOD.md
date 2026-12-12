# Method

This document describes how the Dutch text was prepared and how the English
translation was made and checked. It states the working method of this
repository, not a claim that any text is final.

## Status of the texts

The English texts are machine-assisted working drafts under review. The
refined texts in `manuscript/` have been revised against the Dutch, but they
are not final. Draft, refined, and adjudication files sit side by side so that
the revision history stays visible.

## Governing English models

Two groups of Kuyper's English renderings set the target voice.

- *Lectures on Calvinism* (1898, Stone Lectures) is the benchmark for voice:
  cadence, argument structure, and rhetorical force.
- The de Vries translations of *The Work of the Holy Spirit* and *To Be Near
  Unto God* are the baseline for terminology and for devotional warmth where
  it meets political theory.

The models guide style and vocabulary. They do not override the Dutch.

## Register and syntax

Kuyper writes long periodic sentences with deliberate parallelism. The
translation preserves those sentences and that parallelism wherever English
can carry them, and it does not summarize or paraphrase the argument. Where
English cannot carry a Dutch construction, the deviation is recorded as a
correspondence rule instead of being flattened without a trace. The register
is formal, scholarly, and theological.

## Terminology

A termbase and a protocol fix the rendering of recurring terms.

| Dutch term | Rendering | Rule |
| --- | --- | --- |
| kring | circle | Never "sphere". |
| soevereiniteit in eigen kring | sovereignty in its own circle | Never "sphere sovereignty". |
| ordinantiën | ordinances | Never "rules" or "laws". |
| Gemeene Gratie | Common Grace | Fixed rendering. |
| antithese | the antithesis | Fixed rendering. |
| organisch / mechanisch | organic / mechanical | Keep the distinction. |
| modern terms | do not use | values, lifestyle, social construct, worldview, mindset, narrative, identity politics, social justice |

The checker in `tooling/scripts/check_terminology.py` holds the same lists.

## Correspondence and paragraphing

English sentences correspond to Dutch sentences one to one by default.
Merges and splits are labeled with rules M1, M2, and S1 through S3, and the
worked examples in `docs/examples/ch3_s7_s8/` show them in
`align_table_7.md` and `align_table_8.md`.

Paragraph breaks follow the printed indents of the Dutch page, not the line
breaks of the OCR. Footnotes and numbered notes stay attached to the text they
belong to.

## Translator's notes

Translator's notes record a choice where the Dutch is ambiguous: an uncertain
term, a pun, or a construction that English can render in more than one way.
The notes for the Foreword in
`manuscript/front-matter/foreword.translator-notes.md` are the model.

## Checking

Run `python tooling/scripts/check_terminology.py <directory>` to scan a
directory of English Markdown files for forbidden terms and term variants.
