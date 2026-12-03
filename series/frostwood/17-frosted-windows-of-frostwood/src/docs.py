"""Writes ../README.md (phone-friendly KDP paperback checklist) and ../listing.md from the built files,
so every number (pages, spine, cover size, printing cost, royalty) comes from build-info.json / cover-info.json."""
import json
from gen import BANDS
D = json.load(open("../data.json")); info = json.load(open("../build-info.json")); cov = json.load(open("../cover-info.json"))
ver = open("../verification.md").read()
PAGES = info["pages"]; marks = info["marks"]
NP = sum(len(D[b]) for b in ("Easy", "Medium", "Hard", "Expert"))
cnt = {b: len(D[b]) for b in ("Easy", "Medium", "Hard", "Expert")}
PRICE = 9.99
PRINT = 2.30 if 24 <= PAGES <= 110 else round(1.00 + 0.012 * PAGES, 3)
ROY = round(0.60 * PRICE - PRINT, 2)
print_txt = "$2.30 flat (24–110 pages)" if PRINT == 2.30 else f"$1.00 + {PAGES} × $0.012 = ${PRINT:.3f}"
SLUG = "frostwood-17-frosted-windows-of-frostwood"
BASE = "https://github.com/blakelapierre/kdp-books/blob/main/series/frostwood/17-frosted-windows-of-frostwood/"
tr = {b: (min(p["grade"]["trials"] for p in D[b]), max(p["grade"]["trials"] for p in D[b])) for b in ("Medium", "Hard", "Expert")}
allpass = "ALL CHECKS PASSED" in ver
SUB = f"{NP} Hitori Logic Puzzles for Adults and Teens: Easy to Expert Shading Number Puzzles with Solutions"
pv = lambda name, label: f"[{label}]({BASE}previews/{name})"
P = lambda k: marks[k]
DESC = f"""<b>On the coldest nights in Frostwood, frost creeps across the window panes: at the old lodge on the mountain, in the cottages of the village, on the carriages of the Frostwood Express and up at the mountain huts below the peaks.</b>

Every window in this book is a grid of numbered panes, and every one is a <b>Hitori</b> puzzle. Frost over (shade in) some of the panes so that no number shows twice in any row or column, no two frosted panes touch side by side, and the clear panes still join up in one piece so you can see out.

Every puzzle has <b>exactly one solution</b>, checked by computer, and every one can be solved by logic alone, with <b>no guessing</b>.

<b>Inside you'll find:</b>
<ul>
<li>{NP} Hitori puzzles in four parts, in order of difficulty</li>
<li>{cnt['Easy']} Easy (6×6) and {cnt['Medium']} Medium (8×8), two per page</li>
<li>{cnt['Hard']} Hard (10×10) and {cnt['Expert']} Expert (12×12), one per page</li>
<li>Big, clear squares with room to shade and circle</li>
<li>A how-to-play guide with a fully worked example and the key solving tricks</li>
<li>Complete solutions at the back, with the frosted panes shaded</li>
<li>6 × 9 inch paperback, easy to carry and easy to write in</li>
<li>Black-and-white ink illustrations: a frontispiece of the lodge window seat on a snowy night, a scene opening each section and small drawings on the puzzle pages</li>
</ul>

From the Lodge Windows to the Mountain Huts, the puzzles grow step by step. First you'll frost the twins and keep the panes beside them clear. Then you'll learn to spot the square caught between two twins, and never to wall off part of the window. By the end you'll be asking “what if this pane were frosted?” and following it until something breaks.

Book seventeen of the cozy Frostwood Puzzle Books. A good fit for adults, teens and families who enjoy Hitori, Sudoku, Nurikabe, logic puzzles and brain teasers, and a calm, screen-free winter gift.

Sharpen a pencil, pour some cocoa, and start frosting."""
assert len(DESC) < 4000
KW = ["hitori puzzle book", "hitori puzzles for adults", "shading logic puzzles", "logic puzzles with solutions",
      "number puzzles like sudoku", "winter puzzle book for adults", "cozy puzzle gift for puzzle lovers"]
assert all(len(k) <= 50 for k in KW)
spine = cov["spine_in"]; cw = cov["width_in"]

readme = f"""# Frosted Windows of Frostwood: KDP publishing checklist (paperback)

**Status: print-ready, not yet published.** Nothing has been submitted to KDP.
**Format: Paperback** (weekly Frostwood format rotation: book 16 was hardcover, so this one is paperback; Frostwood book 17).

| | |
|---|---|
| Format | **Paperback** |
| Series | A Frostwood Puzzle Book, **book 17** |
| Puzzles | **{NP}** Hitori puzzles: {cnt['Easy']} Easy 6×6, {cnt['Medium']} Medium 8×8, {cnt['Hard']} Hard 10×10, {cnt['Expert']} Expert 12×12 |
| Pages | **{PAGES}** |
| Trim | 6 × 9 in |
| Interior | Black & white on **white** paper, **no bleed** |
| Cover finish | **Matte** (recommended) |
| Price | **${PRICE:.2f}** USD |
| Printing cost | {print_txt} ≈ ${PRINT:.2f} |
| Royalty (60%) | 0.60 × {PRICE:.2f} − {PRINT:.3f} = **${ROY:.2f}** per copy |
| Spine | {PAGES} × 0.002252 = {spine:.4f} in |
| Full cover | {cw:.4f} × 9.25 in (with 0.125 in bleed) |

## 1. Files (download to your phone)

- **Interior PDF**: `{SLUG}-interior.pdf` · [view]({BASE}{SLUG}-interior.pdf) · [download]({BASE}{SLUG}-interior.pdf?raw=true)
- **Cover PDF** (paperback wrap): `{SLUG}-cover.pdf` · [view]({BASE}{SLUG}-cover.pdf) · [download]({BASE}{SLUG}-cover.pdf?raw=true)
- Previews: {pv('cover-full-wrap.png', 'cover')} · {pv('cover-with-kdp-guides.png', 'cover with KDP guides')} · {pv('interior-p003.png', 'title page')} · {pv('interior-p%03d.png' % P('howto'), 'how to play')} · {pv('interior-p%03d.png' % (P('howto') + 1), 'worked example')} · {pv('interior-p%03d.png' % (P('Easy') + 1), 'Easy page')} · {pv('interior-p%03d.png' % (P('Medium') + 1), 'Medium page')} · {pv('interior-p%03d.png' % (P('Hard') + 1), 'Hard page')} · {pv('interior-p%03d.png' % (P('Expert') + 1), 'Expert page')} · {pv('interior-p%03d.png' % (P('solutions') + 1), 'solutions page')} · {pv('interior-p%03d.png' % P('about'), 'thank you / also by')}

The repo is private, so be signed in to GitHub in your phone's browser. Tap *download*, then pick the file from Downloads in the KDP upload box.

## 2. Create the paperback in KDP

1. **kdp.amazon.com** → **Bookshelf** → **+ Create** → **Paperback**.
2. Fill in **Paperback Details** with the copy-paste blocks in section 3.
3. **Paperback Content**: ISBN → **Get a free KDP ISBN**; Publication date → leave blank; Print options → **Black & white interior with white paper**, trim **6 × 9 in**, **No bleed**, cover finish **Matte**.
4. **Manuscript** → upload `{SLUG}-interior.pdf`.
5. **Book cover** → **Upload a cover you already have** → upload `{SLUG}-cover.pdf`.
6. Answer the **AI-generated content** questions (section 4).
7. **Launch Previewer** → check every item in section 5 → **Approve** → **Save and Continue**.
8. **Paperback Rights & Pricing**: Territories **All territories**; Primary marketplace **Amazon.com**; list price **${PRICE:.2f}** (60% royalty, about ${ROY:.2f}/copy). Expanded Distribution is optional (40% rate).
9. Order a **proof copy** first if you can (section 5), then **Publish Your Paperback Book**.

## 3. Copy-paste fields

**Language:** English

**Book title**
```
Frosted Windows of Frostwood
```

**Subtitle**
```
{SUB}
```

**Series name** (number **17**)
```
A Frostwood Puzzle Book
```
Series number: `17`

**Edition number:** leave blank

**Author** (first name / last name). No co-authors or contributors.
```
Blake
```
```
La Pierre
```

**Description** (KDP accepts this HTML; {len(DESC):,} characters, limit 4,000)
```html
{DESC}
```

**Keywords** (one per box)
""" + "\n".join(f"{i}.\n```\n{k}\n```" for i, k in enumerate(KW, 1)) + f"""

**Categories** (pick up to 3 in the picker)
- Humor & Entertainment › Puzzles & Games › Logic & Brain Teasers
- Humor & Entertainment › Puzzles & Games › Puzzles
- Humor & Entertainment › Puzzles & Games › Math Games (optional third)

**Primary audience:** sexually explicit content → **No**; reading age → leave blank (or 13+).
**Low-content book:** No. **Large-print:** leave unchecked.

## 4. AI-generated content answers

KDP asks this on the Content page. Truthful answers for this book:

- **Texts: Yes.** The text (how-to pages, framing story, descriptions) was written with AI. Choose *Entire work* and the editing level that matches how much you changed it.
- **Images: Yes.** The cover and interior illustrations were drawn by AI-written code. Choose *Entire work* and the editing level that fits.
- **Translations: No.**
- The puzzles were generated and checked by AI-written code (covered by the text answer).

## 5. Proof check (Previewer or printed proof)

- [ ] Page count in the KDP previewer matches **{PAGES}** and the spine text sits centred on the spine with no wrap-around onto the covers.
- [ ] Numbers are easy to read on every band, including the two-digit numbers (10–12) in the Hard and Expert grids and the Medium grids (8×8, two per page).
- [ ] Each square has room to shade it in pencil, or to circle the number, and still read it.
- [ ] Easy and Medium pages: both puzzles fit on the page with clear space between them, and nothing touches the running head or page number.
- [ ] Solutions pages: the shaded (frosted) squares print as an even mid-gray with the white number still readable, also on the small Expert solutions (6 per page).
- [ ] The frontispiece (page 2) and title-page art print as crisp black ink: solid blacks are even, no gray haze, no banding.
- [ ] Vignettes on the Hard and Expert pages sit between the grid and the Started / Finished line without touching either.
- [ ] Blank pages show only the small centred vignette; section openers start on right-hand pages.
- [ ] Author on the front cover, spine and title page reads **Blake La Pierre** only.
- [ ] The back-cover barcode box is empty (KDP prints the barcode there), and the sample puzzle card on the back is clear of it.

## Illustrations in this edition

- Half-title vignette (a small window with frosted panes)
- Full-page framed frontispiece: the lodge window seat on a snowy night, a tall window of 4 × 5 panes with some panes frosted in fern frost and the snowy valley beyond, curtains, a cocoa mug, a book and a sleeping cat (caption: *The lodge window seat on a snowy night*)
- Title-page art: a cottage window at night, some panes frosted, a lantern on the sill, pines either side
- 4 section-opener scenes: the lodge on a snowy evening (Part One), the village lane with frosted cottage windows (Part Two), the Frostwood Express at the station with frost on its carriage windows (Part Three), a mountain hut with a big frosted window below the peaks (Part Four)
- 5 rotating vignettes (a frosted window, a lamppost, a cocoa mug by a window, a railway carriage, a cottage) under the {cnt['Hard'] + cnt['Expert']} full-page Hard and Expert puzzles
- A blank-page vignette (a cottage under the moon). The thank-you page has no vignette: the 15-book "Also by" list fills it.

All illustrations are black ink on white, 300 DPI, no gray washes, inside the page margins (no bleed). Sources: [illustrations/](illustrations/), drawn by [src/illustrations.py](src/illustrations.py) with the shared house-style library [src/inkart.py](src/inkart.py) (identical to the other Frostwood books). No people appear in any scene.

## Verification

All {NP} puzzles (and the worked example): exactly one solution, found by both an independent SAT solver (CaDiCaL via python-sat) and an independent plain backtracking counter, and equal to the stored answer. Uniqueness is checked under the full rules (any pane may be frosted, nothing assumed). Each fits its band: Easy needs only the basic and pair rules (no what-if), Medium needs {tr['Medium'][0]} to {tr['Medium'][1]} one-step "what if?" deductions, Hard {tr['Hard'][0]} to {tr['Hard'][1]} and Expert {tr['Expert'][0]} to {tr['Expert'][1]}. Generation is deterministic (fixed seeds, `PYTHONHASHSEED=0`). Full report: [verification.md](verification.md) ({'all checks passed' if allpass else 'SEE FAILURES'}).

## More detail

- [listing.md](listing.md): the full listing draft with competition, pricing and verification notes
- Rebuild commands: see the [main README](../../../README.md#rebuilding-a-book)
"""
open("../README.md", "w").write(readme)

listing = f"""# KDP listing draft: *Frosted Windows of Frostwood*

> Draft only. Nothing has been published or submitted to KDP. Step-by-step publishing checklist: [README.md](README.md).

**Format: Paperback** (6 × 9 in; weekly Frostwood format rotation, after book 16 in hardcover).

## Title
**Frosted Windows of Frostwood**

## Subtitle
**{SUB}**

## Author
**Blake La Pierre** (matches the title page, the copyright page, the front cover and the spine). No co-authors or contributors.

## Series
Book 17 of **"A Frostwood Puzzle Book"**. The cover and title page already say "A Frostwood Puzzle Book". If you set up the series on KDP, add this book as number 17. The "Also by" page lists books 1–11 and 13–16 (12 is an unfinished draft).

## Description ({len(DESC):,} characters; KDP limit is 4,000)
KDP accepts limited HTML (`<b>`, `<i>`, `<ul>`, `<li>`, `<br>`) in the description box.

```html
{DESC}
```

## Keywords (7 slots)
""" + "\n".join(f"{i}. {k}" for i, k in enumerate(KW, 1)) + f"""

## Suggested categories (pick 2–3 in KDP's category picker)
- Humor & Entertainment › Puzzles & Games › Logic & Brain Teasers
- Humor & Entertainment › Puzzles & Games › Puzzles
- Humor & Entertainment › Puzzles & Games › Math Games (optional third)

## Why Hitori, and the competition
Hitori had not been used anywhere in the Frostwood series, the standalone books or the *Advent Clock* doors. It fits Frostwood well: each grid is a window of numbered panes, the shaded squares are panes covered in frost, and the rule that the clear panes must join up means you can still see out. Public Amazon listings seen in a web search on 2026-12-03 (figures as shown in the search results; nothing else was checked):

| Book | Details shown | Price | Rating |
|---|---|---|---|
| *9x9 200 Hitori Puzzle Book* (Mike York, B09JJ7H7HV) | 8.5 × 11, 108 pp, 9×9 only, Oct 2021 | $8.14 | none shown |
| *Hitori Puzzle Book: 400 Logic Puzzles for Teens and Adults, 10x10* (Jim Riley, B0BLR71SZF) | 8.5 × 11, 160 pp, 10×10 only, Nov 2022 | $9.99 | 3★ / 1 |
| *Hitori Puzzle Book - 200 Puzzles 20x20* (Dan Harley, B0B9QS53KB) | 302 pp, 20×20 only, Aug 2022 | not shown | none shown |
| *Hitori Mixed Grids Deluxe - Volume 2* (Nick Snels, 150567610X) | 292 pp, 21×21 to 30×30, Dec 2014 | $19.14 | 5★ / 2 |
| *Hitori Puzzle Book: 200 Captivating 9x9 Logic Challenges* (BrainGrid Experts, B0DY8YLX6Z) | 119 pp, 9×9 only, Feb 2025 | $6.99 | none shown |

Sales ranks weren't shown and review counts are tiny, so demand is unmeasured and probably modest. The competition is plain, unthemed, single-size grids with no teaching pages. **Gap:** a cozy, illustrated, themed Hitori book with a smooth Easy-to-Expert curve (6×6 up to 12×12), a worked example, and computer-verified unique, no-guess puzzles at $9.99.

## Print specs used
- Trim 6 × 9 in (regular trim), black ink on **white** paper, no bleed interior, matte cover
- Interior: **{PAGES} pages** (includes the black-and-white ink illustrations: solid black line art on white, 300 DPI, no gray washes; the only gray is the shading of frosted squares in the worked example, rule pictures and solutions), all fonts embedded and subset (Crimson Text, Playfair Display SC, IBM Plex Sans Condensed, and DejaVu Sans for the ❄ symbol). Mirrored margins: inside 0.75 in, outside 0.55 in, top 0.70 in, bottom 0.75 in, above KDP's minimums.
- Layout: Easy (6×6) and Medium (8×8) two per page; Hard (10×10) and Expert (12×12) one per page with a vignette and a Started / Finished line. Solutions: 12 per page (Easy, Medium), 6 per page (Hard, Expert), frosted squares shaded gray.
- Spine width: {PAGES} × 0.002252 in = **{spine:.4f} in** (spine text is allowed; KDP recommends 79+ pages)
- Full-wrap cover: 0.125 + 6 + {spine:.4f} + 6 + 0.125 = **{cw:.4f} in × 9.25 in**. The barcode area (2 × 1.2 in, lower right of the back cover, 0.25 in in from the trim) has no text or art.

## Suggested price
**${PRICE:.2f} USD** (Amazon.com), the same as the Jim Riley 10×10 Hitori book and the earlier Frostwood paperbacks.

## Royalty math (from the actual {PAGES}-page interior)
KDP black-ink printing for white paper: **{print_txt}** per copy.
Paperback royalty at 60%: **0.60 × ${PRICE:.2f} − ${PRINT:.3f} = ${ROY:.2f}** per copy sold on Amazon.com (expanded distribution and other marketplaces pay less).

## Files to upload
- Interior: [`{SLUG}-interior.pdf`]({SLUG}-interior.pdf) ({PAGES} pages)
- Cover: [`{SLUG}-cover.pdf`]({SLUG}-cover.pdf) (full wrap, {cw:.4f} × 9.25 in; see `cover-info.json`)
- Illustration sources: [`illustrations/`](illustrations/) (drawn by `src/illustrations.py`)

## Things to decide or do before publishing
- **Author field**: **Blake La Pierre** only. Remove any other co-author/contributor if KDP shows one.
- **AI-content disclosure applies** (text and images; see README section 4).
- **ISBN**: KDP's free ISBN. KDP prints the barcode in the blank area on the back cover.
- **Proof copy**: check that the gray frosted squares in the solutions print evenly, and that the two-digit numbers in the 12×12 Expert grids are easy to read.
- **Page count**: if it changes, rebuild the cover (`src/cover.py` reads `build-info.json`) and rerun `src/docs.py`.

## Verification
Every puzzle was checked by an independent SAT solver (CaDiCaL via python-sat, with connectivity added as lazy cut clauses) and by an independent backtracking counter (`src/hit_bt.py`, which shares no code with the generator). Both use the full rules, with any pane allowed to be frosted. All {NP} puzzles, plus the worked example, have exactly one solution, and it matches the stored answer. Each fits its band, graded by the generator's step-by-step logic solver (`src/hitori.py`): Easy needs only the basic and pair rules, Medium needs {tr['Medium'][0]}–{tr['Medium'][1]} what-if steps, Hard {tr['Hard'][0]}–{tr['Hard'][1]} and Expert {tr['Expert'][0]}–{tr['Expert'][1]}. Full report: [verification.md](verification.md).

## Rebuild
From `src/`: `PYTHONHASHSEED=0 python3 master.py` (puzzles → `data.json`), `PYTHONHASHSEED=0 python3 verify.py`, `python3 illustrations.py`, `python3 build.py`, `python3 cover.py`, `python3 check_margins.py`, `python3 docs.py`.
"""
open("../listing.md", "w").write(listing)
print("pages", PAGES, "print", PRINT, "royalty", ROY, "desc", len(DESC))
