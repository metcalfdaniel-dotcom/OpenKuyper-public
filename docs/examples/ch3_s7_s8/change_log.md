# Change log — English row edits, Ch III §§7–8

Lane: **(b) Daniel-authorized direct editorial correction of the EN body.** Only
certain fixes: punctuation where the 1916 print contradicts the English, and one
register-#5 semicolon. No prose rewrites, no word changes, no re-ordering.

Snapshots taken immediately before writing (JSON, block level + page properties):

- `snapshots/en7_blocks_before.json` — §7 EN body, 12 blocks (sha256 705fd14d…)
- `snapshots/en7_page_before.json` — §7 EN page properties (sha256 b989f6cb…)
- `snapshots/en8_blocks_before.json` — §8 EN body, 3 blocks (sha256 3ecb475f…)
- `snapshots/en8_page_before.json` — §8 EN page properties (sha256 8177dc9e…)

Post-edit state: `en7_blocks_after.json`, `en8_blocks_after.json`.

Tokens: NL = frozen Dutch row, EN = English row, print = page image (the only witness).

## § 7 — `dfb3d94d…` (11 body blocks, unchanged)

| # | NL sent. | Joint | Before → after | Evidence |
|---|---|---|---|---|
| 1 | 25 | end of “What have laws … availed in this?” | `this?” the speaker` → `this? the speaker` | print p. 114: „…gebaat? vervolgde spr.” — **no closing quotation mark** at that joint; the Dutch sets „ at each paragraph of the extract and a closing ” only at its end. All nine other quotation paragraphs in the EN carry no closing mark. |
| 2 | 70 / 73 | Hochfeld quotation | `Völkerrecht: In our days` → `Völkerrecht: “In our days`; `imperatively necessary.` → `imperatively necessary.”` | print p. 116: `schrijft: „In onze dagen … gebiedend noodzakelijk is”.` The Dutch marks the quotation; the EN had dropped **both** marks. |
| 3 | 62 | `de eene helft van — den dag` | `one half of — the day` → `one half of the day` | print p. 116: “de eene helft van den dag voor het gezin” — no dash. (The frozen NL row carries a stray dash.) |
| 4 | 63 | `En daarom — weinig kinderen` | `And therefore few children` → `And therefore — few children` | print p. 116: “En daarom — weinig kinderen, zoo weinig mogelijk.” — dash present, EN lacked it. |
| 5 | 66 | `verheffing … moederschap — wie kan` | `But elevation — of woman … motherhood; who can accept that?` → `But elevation of woman … motherhood — who can accept that?` | print p. 116: “Maar verheffing der vrouw door beleedigende vernedering van het moederschap — wie kan die aanvaarden?” — dash belongs **after** *moederschap*, not after *verheffing*; no semicolon. |
| 6 | 69 | `… van het ras — zelfmoord … schaal — ziedaar` | `Limitation of — motherhood, … destruction — of the race; suicide, then, on a gigantic scale: that is what` → `Limitation of motherhood, … destruction of the race — suicide, then, on a gigantic scale — that is what` | print p. 116: “Beperking van het moederschap, besnoeiing van den stam, vernietiging van het ras — zelfmoord dus op reuschachtigen schaal — ziedaar wat …”. Dashes moved to the printed positions; the translator-supplied `;` and `:` removed. |
| 7 | 12 | `tweede natuur geworden, de begeerte` | `become second nature; the desire` → `become second nature, the desire` | print p. 113: comma, not semicolon. Checklist register #5 (semicolon where the Dutch has a comma). |
| 8 | 40 | `standpunt geplaatst, maar toch is` | `same position; yet in the popular` → `same position, yet in the popular` | print p. 114: `…geplaatst, maar toch is, in het volksbewustzijn, …` — comma. |

**Net effect §7:** em dashes 8 → 8 (now at the printed positions); semicolons 10 → 6
(= Dutch 6); quotation marks balanced at 6 pairs; straight quotes 0; double spaces 0;
no markdown characters in prose; block count 11 → 11; sentences 73 → 73.

## § 8 — `07e9f971…` (3 body blocks, unchanged)

| # | NL sent. | Joint | Before → after | Evidence |
|---|---|---|---|---|
| 9 | 7 | `vrome vrede-wenschen, thans` | `wishes for peace; now` → `wishes for peace, now` | print p. 117: comma. Register #5. |
| 10 | 10 | `wonderen gedaan, en dat het na 1871` | `worked wonders; and that` → `worked wonders, and that` | print p. 117: comma + *en*. Register #5. |
| 11 | 15 | `worden ingeluid, en naast dit getuigenis` | `inaugurated; and alongside` → `inaugurated, and alongside` | NL row and the print’s punctuation habit: comma + *en*. Register #5. |

**Net effect §8:** semicolons 4 → 1. The survivor is `…eens weer worden; maar het
stellige getuigenis…` — and that semicolon is **printed** (p. 117), while the frozen Dutch
row has lost it (see “Dutch-row slips”). Em dashes 2 → 2; blocks 3 → 3; sentences 38 → 38.

## Deliberately not edited (flagged instead)

- **§7 1 `Rechtstaat` → “the state of right”** — no decisioned lexicon rendering. Casing
  and capital-R questions open.
- **§7 57 `Er is slechts één groot ideaal … , het moederschap`** — EN prints `pursue:
  motherhood` where the Dutch prints a comma. Mechanical mapping would give “pursue,
  motherhood”, which reads badly; left for a house-style call. §7 therefore shows 7
  colons against the Dutch 6: this is the one.
- **§8 `Pacificisme` casing** (body lower case vs heading capital) and **`Bond`**
  (Dutch capital, EN lower case).
- **§7 `Potzdam`** — Kuyper prints “Potzdam” (p. 116) and the NL row agrees; the EN
  silently modernises to “Potsdam”. Not reverted (a name-normalisation decision, not a
  punctuation fault).

## Dutch-row slips found (frozen rows — reported, not touched)

Posted as review comments on the Dutch rows, each anchored to the Dutch span and quoted
NL → EN. Every one was checked on the page image first.

1. §7 p. 112: `Rechtstaat ons allengs /an alle onrecht` — “/an” for “van”.
2. §7 p. 113: `Echtbreul^` for “Echtbreuk”.
3. §7 p. 113: `n.1.` for “n.l.” (print: `n.l. Japan en de Canadeesche`).
4. §7 p. 114: `het orgaan vanden „Bundfür Mutterschutz"` — for “van den „Bund für
   Mutterschutz””.
5. §7 p. 115: `het spreei<t van zelf` for “het spreekt van zelf”; `heiaas` for “helaas”;
   `redding der vrouwbekend` for “redding der vrouw bekend”.
6. §7 p. 115: `art. 25Ibis` for “art. 251bis”.
7. §7 p. 116: `Der Madchenhandel und seine Bedkmpfung im Volkerrecht` for “Der
   Mädchenhandel und seine Bekämpfung im Völkerrecht”.
8. §7 ¶9 (p. 116): four dash joints differ from the print — `van — den dag` (print: no
   dash), `En daarom weinig` (print: `En daarom — weinig`), `verheffing — der vrouw`
   (print: dash after `moederschap`, not after `verheffing`), `ras zelfmoord` (print:
   `ras — zelfmoord`). The English has been aligned to the print; **the Dutch row still
   needs its own correction.**
9. §8 p. 117: `correcter diplomatiel<e verhouding` for “diplomatieke”.
10. §8 p. 117: `zoo zal het eens weer worden maar het stellige getuigenis` — the print
    punctuates `worden; maar`.
11. §8 p. 119: `Helaas, hoe bang is het gekomen` — the print prints `gekomen !`.

**Checked and found faithful, though they look like OCR damage** (not reported as
faults): `3 milloen` (print: milloen), `Arbritage` (the 1916 print itself reads
“Arbritage”), `Condottierri` (print: double r), `Potzdam` (print: Potzdam — the English
“Potsdam” is a silent modernisation, flagged above), `Mandschoerijë`, `2 Samuel 24 : 9`
(spaces around the colon are the print’s).
