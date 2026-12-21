# KDP listing draft: *The Quiet Hour Acrostics*

> Draft only. Nothing has been published or submitted to KDP. Step-by-step publishing checklist: [README.md](README.md).

**Format: paperback**, 6 × 9 in, black & white on white paper, no bleed. The build was started earlier and left unfinished (puzzles generated); it was finished on 2026-12-21 (worked example fixed, interior built, cover, listing and checklist added).

## Title
**The Quiet Hour Acrostics**

## Subtitle
**50 Cozy Crostic Puzzles for Adults | Little Stories of Home to Reveal, Letter by Letter | Gentle, Steady & Deep, Full Solutions**

## Author
**Blake La Pierre** (matches the title page, copyright page, front cover and spine). No co-authors.

## Series
Standalone (not Frostwood). New puzzle type for the catalog: acrostics / crostics (clued answers whose letters fill a numbered diagram that reveals a passage, with the answers' first letters spelling the passage title).

## Description
The copy-paste HTML is in [README.md](README.md#3-copy-paste-fields).

## Keywords (7 slots)
1. acrostic puzzle books for adults
2. crostic puzzles with full solutions
3. quote puzzles cozy word games
4. double crostic style puzzle book
5. relaxing puzzle book for seniors
6. crossword and hidden message puzzles
7. cozy gift for crossword lovers

## Suggested categories
- Humor & Entertainment › Puzzles & Games › Crosswords
- Humor & Entertainment › Puzzles & Games › Word Games
- Humor & Entertainment › Puzzles & Games › Logic & Brain Teasers (optional third)

## Pricing
| List | Pages | Printing | Royalty (60%) |
|---|---|---|---|
| $9.99 | 140 | $1.00 + 140 × $0.012 = $2.68 | **$3.31** |

Expanded Distribution (optional, 40%): 0.40 × 9.99 − 2.68 = $1.32 per copy.

## How the puzzles work and were checked
- Each puzzle gives lettered clues A, B, C … with numbered answer boxes. Every box number points to a square in the diagram; the small corner letter in each diagram square names the clue it came from. Shaded squares are the spaces between words.
- When the diagram is filled it reads as the passage. The first letters of the answers, A down, spell the passage's title.
- All 50 passages are original cozy scenes from home (for example *The Fireside Chair*, *The Corner Tea Shop*, *Rain on the Roof*, *Apple Picking*).
- `src/verify.py` does not use the generator's code. For every puzzle it checks: numbers 1..N each used once; the filled diagram matches the passage exactly; first letters spell the title; every answer is in the ENABLE word list, is not a word of its own passage, and is used only once in the book; no banned or excluded words in answers or clues; every answer has a clue that does not contain the answer.
- Result: 50 of 50 puzzles pass, plus the worked example ([verification.md](verification.md)).
- The worked example on page 6 was replaced on 2026-12-21. The old example (passage "The tea is ready.", answers THEY, EDIT, AREAS) failed because THEY is on the excluded common-word list. The new one is title *Tea*, passage "A sleepy cottage is here.", answers TELESCOPE, EIGHTY, AREAS.
