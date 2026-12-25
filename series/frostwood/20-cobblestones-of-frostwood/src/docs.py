"""Writes ../README.md (phone-friendly KDP paperback checklist) and ../listing.md from the built files,
so every number (pages, spine, cover size, printing cost, royalty) comes from build-info.json / cover-info.json."""
import json
D = json.load(open("../data.json")); info = json.load(open("../build-info.json")); cov = json.load(open("../cover-info.json"))
ver = open("../verification.md").read()
PAGES = info["pages"]; marks = info["marks"]
NP = sum(len(D[b]) for b in ("Easy", "Medium", "Hard", "Expert"))
cnt = {b: len(D[b]) for b in ("Easy", "Medium", "Hard", "Expert")}
PRICE = 9.99
PRINT = 2.30 if 24 <= PAGES <= 110 else round(1.00 + 0.012 * PAGES, 3)
ROY = round(0.60 * PRICE - PRINT, 2)
print_txt = "$2.30 flat (24–110 pages)" if PRINT == 2.30 else f"$1.00 + {PAGES} × $0.012 = ${PRINT:.3f}"
SLUG = "frostwood-20-cobblestones-of-frostwood"
BASE = "https://github.com/blakelapierre/kdp-books/blob/main/series/frostwood/20-cobblestones-of-frostwood/"
RAW = "https://github.com/blakelapierre/kdp-books/raw/main/series/frostwood/20-cobblestones-of-frostwood/"
tr = {b: (min(p["grade"]["trials"] for p in D[b]), max(p["grade"]["trials"] for p in D[b])) for b in ("Medium", "Hard", "Expert")}
t2 = {b: (min(p["grade"]["t2"] for p in D[b]), max(p["grade"]["t2"] for p in D[b])) for b in ("Easy", "Medium", "Hard", "Expert")}
allpass = "ALL CHECKS PASSED" in ver
SUB = f"{NP} Suguru Logic Puzzles for Adults and Teens: Easy to Expert Cobblestone Number Puzzles with Solutions"
pv = lambda name, label: f"[{label}]({BASE}previews/{name})"
P = lambda k: marks[k]
DESC = f"""<b>All winter long the village pavers of Frostwood are at work, laying rounded cobblestones in neat patches: along the village lanes, across the lodge courtyard, in the station yard beside the Frostwood Express and up the old mountain path.</b>

Every puzzle in this book is a square of cobblestones divided into patches by thick outlines, and every one is a <b>Suguru</b> puzzle (also called <b>Tectonic</b> or <b>Number Blocks</b>). A few stones already carry a number. Fill in the rest so that each patch holds the numbers from 1 up to the number of stones in it, and no two stones that touch, side by side or corner to corner, share a number.

Every puzzle has <b>exactly one solution</b>, checked by computer, and every one can be solved by logic alone, with <b>no guessing</b>.

<b>Inside you'll find:</b>
<ul>
<li>{NP} Suguru puzzles in four parts, in order of difficulty</li>
<li>{cnt['Easy']} Easy (6×6) and {cnt['Medium']} Medium (7×7), two per page</li>
<li>{cnt['Hard']} Hard (8×8) and {cnt['Expert']} Expert (9×9), one per page</li>
<li>Big, clear squares with thick patch outlines and room to write</li>
<li>A how-to-play guide with a fully worked example and the key solving tricks</li>
<li>Complete solutions at the back</li>
<li>6 × 9 inch paperback, easy to carry and easy to write in</li>
<li>Black-and-white ink illustrations: a frontispiece of the cobbled village lane on a snowy evening, a scene opening each section and small drawings on the puzzle pages</li>
</ul>

From the Village Lanes to the Mountain Path, the puzzles grow step by step. First you'll count the stones in each patch and see which numbers are ruled out by the stones that touch. Then you'll follow where a number can and cannot go inside its patch. By the end you'll be planning several steps ahead on the largest squares.

Book twenty of the cozy Frostwood Puzzle Books. A good fit for adults, teens and families who enjoy Suguru, Tectonic, Sudoku, logic puzzles and brain teasers, and a calm, screen-free winter gift.

Sharpen a pencil, pour some cocoa, and start laying the stones."""
assert len(DESC) < 4000
KW = ["suguru puzzle book", "suguru puzzles for adults", "tectonic puzzle book", "number blocks puzzles",
      "logic puzzles with solutions", "number puzzles like sudoku", "cozy winter puzzle book for adults"]
assert all(len(k) <= 50 for k in KW)
spine = cov["spine_in"]; cw = cov["width_in"]
RAW = RAW if "RAW" in globals() else BASE
files = (f"- **Interior PDF**: [download]({RAW}interior-{SLUG}.pdf) · [view]({BASE}interior-{SLUG}.pdf) · `interior-{SLUG}.pdf` (same bytes as `{SLUG}-interior.pdf`)\n"
         f"- **Cover PDF** (paperback wrap): [download]({RAW}cover-{SLUG}.pdf) · [view]({BASE}cover-{SLUG}.pdf) · `cover-{SLUG}.pdf` (same bytes as `{SLUG}-cover.pdf`)")

readme = f"""# Cobblestones of Frostwood: KDP publishing checklist (paperback)

**Status: print-ready, not yet published.** Nothing has been submitted to KDP.
**Format: Paperback** (weekly Frostwood format rotation: book 19 was hardcover, so this one is paperback; Frostwood book 20).

| | |
|---|---|
| Format | **Paperback** |
| Series | A Frostwood Puzzle Book, **book 20** |
| Puzzle type | Suguru (also called Tectonic or Number Blocks) |
| Puzzles | **{NP}** Suguru puzzles: {cnt['Easy']} Easy 6×6, {cnt['Medium']} Medium 7×7, {cnt['Hard']} Hard 8×8, {cnt['Expert']} Expert 9×9 |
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

- **Interior PDF**: [download]({RAW}interior-{SLUG}.pdf) · [view]({BASE}interior-{SLUG}.pdf) · `interior-{SLUG}.pdf` (same bytes as `{SLUG}-interior.pdf`: [view]({BASE}{SLUG}-interior.pdf) · [download]({RAW}{SLUG}-interior.pdf))
- **Cover PDF** (paperback wrap): [download]({RAW}cover-{SLUG}.pdf) · [view]({BASE}cover-{SLUG}.pdf) · `cover-{SLUG}.pdf` (same bytes as `{SLUG}-cover.pdf`: [view]({BASE}{SLUG}-cover.pdf) · [download]({RAW}{SLUG}-cover.pdf))
- Previews: {pv('interior-p001.png', 'half title')} · {pv('interior-p002.png', 'frontispiece')} · {pv('cover-full-wrap.png', 'cover')} · {pv('cover-with-kdp-guides.png', 'cover with KDP guides')} · {pv('interior-p003.png', 'title page')} · {pv('interior-p%03d.png' % P('howto'), 'how to play')} · {pv('interior-p%03d.png' % (P('howto') + 1), 'worked example')} · {pv('interior-p%03d.png' % (P('Easy') + 1), 'Easy page')} · {pv('interior-p%03d.png' % (P('Medium') + 1), 'Medium page')} · {pv('interior-p%03d.png' % (P('Hard') + 1), 'Hard page')} · {pv('interior-p%03d.png' % (P('Expert') + 1), 'Expert page')} · {pv('interior-p%03d.png' % (P('solutions') + 1), 'solutions page')} · {pv('interior-p%03d.png' % P('about'), 'thank you / also by')}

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
Cobblestones of Frostwood
```

**Subtitle**
```
{SUB}
```

**Series name** (number **20**)
```
A Frostwood Puzzle Book
```
Series number: `20`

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
- [ ] Numbers are easy to read on every band, including the Medium grids (7×7, two per page) and the Expert grids (9×9, one per page).
- [ ] Thick patch outlines and thin lines inside patches are both clear, and the very light tint on alternate patches does not make the numbers hard to read.
- [ ] Each empty stone has room for a pencilled number.
- [ ] Easy and Medium pages: both puzzles fit on the page with clear space between them, and nothing touches the running head or page number.
- [ ] Solutions pages: the gray numbers you fill in are easy to tell apart from the black numbers printed in the puzzle, also on the small solutions.
- [ ] The frontispiece (page 2) and title-page art print as crisp black ink: solid blacks are even, no gray haze, no banding.
- [ ] Vignettes on the Hard and Expert pages sit between the grid and the Started / Finished line without touching either.
- [ ] Blank pages show only the small centred vignette; section openers start on right-hand pages.
- [ ] Author on the front cover, spine and title page reads **Blake La Pierre** only.
- [ ] The back-cover barcode box is empty (KDP prints the barcode there), and the sample puzzle card on the back is clear of it.

## Illustrations in this edition

- Half-title vignette (a cobbled lane between two cottages)
- Full-page framed frontispiece: the cobbled lane through the village on a snowy evening, seen from above, with cottages and lamp posts either side (caption: *The cobbled lane through the village on a snowy evening*)
- Title-page art: a cobbled village street at night, cottages either side, lamp posts, snow on the stones
- 4 section-opener scenes: the cobbled village lanes (Part One), the lodge courtyard (Part Two), the station yard beside the Frostwood Express (Part Three), the old cobbled mountain path (Part Four)
- 5 rotating vignettes (a patch of cobbles, a pile of spare stones, a lamp post by a cottage, a cocoa mug, a lane between cottages) under the {cnt['Hard'] + cnt['Expert']} full-page Hard and Expert puzzles
- A blank-page vignette (cobbles under the moon) and a thank-you vignette (an armchair, a side table with cocoa and a sleeping cat)

All illustrations are black ink on white, 300 DPI, no gray washes, inside the page margins (no bleed). Sources: [illustrations/](illustrations/), drawn by [src/illustrations.py](src/illustrations.py) with the shared house-style library [src/inkart.py](src/inkart.py) (identical to the other Frostwood books). No people appear in any scene.

## Verification

All {NP} puzzles (and the worked example): exactly one solution, found by both the SAT solver (CaDiCaL via python-sat, `src/suguru.py`) and an independent plain backtracking counter (`src/sug_bt.py`), and equal to the stored answer. Each fits its band, graded by the step-by-step logic solver (`src/suguru.py`): Easy needs only basic singles; Medium needs patch-following steps ({t2['Medium'][0]}–{t2['Medium'][1]}); Hard needs more of them ({t2['Hard'][0]}–{t2['Hard'][1]}); Expert needs {t2['Expert'][0]}–{t2['Expert'][1]} patch-following steps, with {tr['Expert'][0]}–{tr['Expert'][1]} what-if steps. Generation is deterministic (fixed seeds, `PYTHONHASHSEED=0`). Full report: [verification.md](verification.md) ({'all checks passed' if allpass else 'SEE FAILURES'}).

## More detail

- [listing.md](listing.md): the listing draft with files, pricing and verification notes
- Rebuild commands: see the [main README](../../../README.md#rebuilding-a-book)
"""
open("../README.md", "w").write(readme)

listing = f"""# KDP listing draft: *Cobblestones of Frostwood*

> Draft only. Nothing has been published or submitted to KDP. Step-by-step publishing checklist: [README.md](README.md).

**Format: Paperback** (6 × 9 in; weekly Frostwood format rotation, after book 19 in hardcover).

## Files (download to your phone)
{files}

## Title
**Cobblestones of Frostwood**

## Subtitle
**{SUB}**

## Author
**Blake La Pierre** (matches the title page, the copyright page, the front cover and the spine). No co-authors or contributors.

## Series
Book 20 of **"A Frostwood Puzzle Book"**. The cover and title page already say "A Frostwood Puzzle Book". If you set up the series on KDP, add this book as number 20. The "Also by" page lists books 1–11 and 13–19 (12 is an unfinished draft).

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

## About the puzzle
Suguru (also called Tectonic or Number Blocks) had not been used in the Frostwood series before this book. Each grid is a square of cobblestones divided into patches of two to five stones, which suits the framing of the village pavers laying stones in patches along the lanes, the lodge courtyard, the station yard and the mountain path.

## Print specs used
- Trim 6 × 9 in (regular trim), black ink on **white** paper, no bleed interior, matte cover
- Interior: **{PAGES} pages** (includes the black-and-white ink illustrations: solid black line art on white, 300 DPI, no gray washes; the only gray is the very light tint on alternate patches, and the gray numbers filled in on the worked example and solutions), all fonts embedded and subset (Crimson Text, Playfair Display SC, IBM Plex Sans Condensed, and DejaVu Sans for the ❄ symbol). Mirrored margins: inside 0.75 in, outside 0.55 in, top 0.70 in, bottom 0.75 in, above KDP's minimums.
- Layout: Easy (6×6) and Medium (7×7) two per page; Hard (8×8) and Expert (9×9) one per page with a vignette and a Started / Finished line. Solutions: 16 per page (Easy, Medium), 12 per page (Hard, Expert); the numbers printed in the puzzle are black and the numbers you fill in are gray.
- Spine width: {PAGES} × 0.002252 in = **{spine:.4f} in** (spine text is allowed; KDP recommends 79+ pages)
- Full-wrap cover: 0.125 + 6 + {spine:.4f} + 6 + 0.125 = **{cw:.4f} in × 9.25 in**. The barcode area (2 × 1.2 in, lower right of the back cover, 0.25 in in from the trim) has no text or art.

## Suggested price
**${PRICE:.2f} USD** (Amazon.com).

## Royalty math (from the actual {PAGES}-page interior)
KDP black-ink printing for white paper: **{print_txt}** per copy.
Paperback royalty at 60%: **0.60 × ${PRICE:.2f} − ${PRINT:.3f} = ${ROY:.2f}** per copy sold on Amazon.com (expanded distribution and other marketplaces pay less).

## Files to upload
- Interior: [`interior-{SLUG}.pdf`](interior-{SLUG}.pdf) ({PAGES} pages; same bytes as [`{SLUG}-interior.pdf`]({SLUG}-interior.pdf))
- Cover: [`cover-{SLUG}.pdf`](cover-{SLUG}.pdf) (full wrap, {cw:.4f} × 9.25 in; see `cover-info.json`)
- Illustration sources: [`illustrations/`](illustrations/) (drawn by `src/illustrations.py`)

## Things to decide or do before publishing
- **Author field**: **Blake La Pierre** only. Remove any other co-author/contributor if KDP shows one.
- **AI-content disclosure applies** (text and images; see README section 4).
- **ISBN**: KDP's free ISBN. KDP prints the barcode in the blank area on the back cover.
- **Proof copy**: check that the gray solution numbers print clearly, and that the thick patch outlines stand out from the thin lines inside each patch.
- **Page count**: if it changes, rebuild the cover (`src/cover.py` reads `build-info.json`) and rerun `src/docs.py`.

## Verification
Every puzzle was checked by the SAT solver (CaDiCaL via python-sat, `src/suguru.py`) and by an independent backtracking counter (`src/sug_bt.py`, which shares no code with the generator). All {NP} puzzles, plus the worked example, have exactly one solution, and it matches the stored answer. Each fits its band, graded by the step-by-step logic solver (`src/suguru.py`): Easy needs only basic singles; Medium and Hard need patch-following steps ({t2['Medium'][0]}–{t2['Medium'][1]} and {t2['Hard'][0]}–{t2['Hard'][1]}); Expert needs {t2['Expert'][0]}–{t2['Expert'][1]} patch-following steps, with {tr['Expert'][0]}–{tr['Expert'][1]} what-if steps. Full report: [verification.md](verification.md).

## Rebuild
From `src/`: `PYTHONHASHSEED=0 python3 master.py` (puzzles → `data.json`), `PYTHONHASHSEED=0 python3 verify.py`, `python3 illustrations.py`, `python3 build.py`, `python3 cover.py`, `python3 check_margins.py`, `python3 docs.py`.
"""
open("../listing.md", "w").write(listing)
print("pages", PAGES, "print", PRINT, "royalty", ROY, "desc", len(DESC))
