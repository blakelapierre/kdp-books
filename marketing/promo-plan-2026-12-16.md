# Promo plan for the other books — 2026-12-16

Blake asked on Dec 16, 2026: "see what you can do to promote our other books, we have an unpaid invoice so ads are disabled from showing at the moment, but see what our best books are to promote and setup ads for them if you can".

**Ads can't show until the unpaid invoice is paid.** The new campaigns below are switched on (ENABLED), so they'll start running once billing is fixed. Nothing was posted anywhere, and no video was rendered.

## 1. Which books to promote

Only the ten live books can be advertised, and The Advent Clock is left out because this plan is about the other books. No book except The Advent Clock has ever shown a Best Sellers Rank on its public Amazon page ([sales-history.md](sales-history.md), Dec 14), so none of them has a visible sales record to rank by. The choice is based on fit instead:

| Rank | Book | ASIN | Price | Why |
|---|---|---|---|---|
| 1 | **The Thief Stayed the Night** (Frostwood 1, paperback) | B0HLMMS675 | $9.99 | It's Book 1 of the 5-book Frostwood series, so a buyer can go on to the others. It's a cozy snowbound-lodge mystery, which fits the Dec 15–Jan 10 Frostwood winter window in [holiday.md](holiday.md). Its break-even ACoS is about 34%. It was only ever advertised inside the paused 7-ASIN auto campaign (1 click total), so it has never had a campaign of its own. |
| 2 | **Frostwood Express** (Frostwood 2, paperback) | B0HLMB966Q | $11.99 | Book 2 of the series, set on the snowy railway. At $11.99 it has the highest print royalty of the Frostwood paperbacks (about $3.89). "Train tracks puzzle book" is a specific search that buyers of this kind of puzzle make. Like Thief, it was only ever in the paused 7-ASIN auto. Its Train Tracks Short is one of the few TikTok posts that still gains a view now and then (Dec 14 check). |
| 3 | **Stars over Frostwood** (Frostwood 4 on Amazon, paperback) | B0HQK44N59 | $9.99 | It's in the series, and Star Battle is also known as "Queens" and "Two Not Touch". The campaign is written out below and hasn't been created yet. |

Lower priority:
- **Bridges of Frostwood** (B0HN6JKQQV): its auto campaign never got a click. It could get a manual campaign later if the first ones work.
- **Tents** and **Fences of Frostwood**: these are fine to add later. Fences isn't linked into the series yet, and it's a $17.99 hardcover.
- **Porch Swing Crosswords** and **Stories We Keep**: their autos never got a click, and neither is a winter Frostwood book.
- **Tidewhistle Cove** (Kindle $3.99): it still looks enrolled in Kindle Unlimited, and its royalty per sale is small.

## 2. Campaigns created 2026-12-16 (via Adspirer, profile 427992898389565)

Both are Sponsored Products campaigns with **manual keyword** targeting, because the earlier per-book auto campaigns (Stories, Porch Swing, Bridges) never got a click. Both use **Dynamic bids – down only**, a **$3/day** budget, and keyword bids from $0.40 to $0.55. Together they come to **$6/day**, under the $10/day cap. Both were created **ENABLED**. No existing campaign was changed, and no budget was raised.

### KW - Thief Stayed the Night PB - Winter
- Campaign ID `144887178591152` · ad group `175582247173655` · ASIN B0HLMMS675 · $3/day · ad group default bid $0.45 · ENABLED

| Keyword | Match | Bid |
|---|---|---|
| winter mystery puzzle book | Exact | $0.55 |
| cozy mystery puzzle book | Exact | $0.55 |
| mystery puzzle book for adults | Exact | $0.50 |
| snowbound mystery puzzle | Phrase | $0.45 |
| winter puzzle book for adults | Phrase | $0.45 |
| cozy logic puzzles | Phrase | $0.40 |
| cozy mystery gifts | Phrase | $0.40 |

### KW - Frostwood Express PB - Winter
- Campaign ID `173527640186594` · ad group `6461205903913` · ASIN B0HLMB966Q · $3/day · ad group default bid $0.45 · ENABLED

| Keyword | Match | Bid |
|---|---|---|
| train tracks puzzle book | Exact | $0.55 |
| train tracks puzzles for adults | Exact | $0.50 |
| train tracks logic puzzles | Phrase | $0.50 |
| gifts for train lovers | Phrase | $0.45 |
| winter puzzle book | Phrase | $0.40 |
| logic puzzle book for adults | Phrase | $0.40 |

No negative keywords were added, to save Adspirer calls. Once there's a search-term report, add the negatives from [amazon-ads.md §6](amazon-ads.md#6-negative-keywords): free, pdf, download, app, kindle unlimited, ebook, large print, for kids, children, sudoku, and for Express also toy train, train set, lego.

**Adspirer quota:** 13 of 15 were used before this run. The two create calls used the last 2, so **0 calls remain until the reset on 2026-12-19**. `list_tools`, `get_tool_schema` and `get_usage_status` are free.

## 3. Ready-to-apply specs (after the Dec 19 reset, and only if Blake wants them)

These would add at most $3/day, keeping the new campaigns at $9/day in total.

### Pending A: KW - Stars over Frostwood PB - Winter (priority 3)
- Sponsored Products · MANUAL · ENABLED · ASIN **B0HQK44N59** · **$2/day** · default bid $0.40 · Dynamic bids – down only

| Keyword | Match | Bid |
|---|---|---|
| star battle puzzle book | Exact | $0.55 |
| star battle puzzles for adults | Exact | $0.50 |
| two not touch puzzle book | Phrase | $0.45 |
| queens puzzle book | Phrase | $0.40 |
| winter logic puzzle book | Phrase | $0.40 |

One Adspirer call: `create_amazon_sp_campaign`.

### Pending B: lower the Advent campaigns toward $5/day (holiday plan, Dec 16)
This wasn't done because the quota ran out. The last known budgets are Oct 18 Advent auto `47473767889736` at $5/day and Exact - Advent Clock HC `49035542833902` at $5/day, which is $10/day together. To reach $5/day in total, set each to **$2.50/day** with `update_amazon_campaigns`, which takes both in one call. Check the current budgets and states first with `list_amazon_campaigns`. The plan pauses the Advent campaigns around Dec 21.

### Blake's part
- **Pay the unpaid ads invoice.** Until then, no campaign serves, new or old.
- Optional KDP fixes that help conversion: remove "Grok Bot" as co-author on The Thief Stayed the Night and Frostwood Express.

## 4. Free promotion (no ads, nothing rendered or posted)

All three pieces below use the existing book-promo pipeline: `tidewhistle-video/src/promo.py`, with Kokoro narration (`KOKORO_DIR=/workspace/tts`, `python3 promo.py NAME --tts`) and a local render on this computer. They aren't rendered yet, to save credits. The post text follows the format of [book-promos/post/](book-promos/post/). Don't re-run `build_promo_queue.py`, because it wipes the statuses. Add rows to `queue.tsv` by hand instead. Post between 3 and 10 PM PT. On YouTube, set **Altered or synthetic content = Yes** and **Made for kids = No**.

### Promo 1: `frostwood-top-hat` (P1) + `frostwood-top-hat-p2`: a new Thief case for the winter gap
This uses Case Two, "the snowman's top hat", from The Thief Stayed the Night. The existing scenes (lodge, hall, suspects panel) can be reused. I checked the clues against the book's data: only Verity Hollis fits all seven.

**P1 narration and on-screen text**
1. (lodge, big text "Who took the snowman's hat?") "Forty-eight snowmen, one missing top hat. Can you find the prankster?"
2. (hall) "At the Frostwood Snowman Contest, Sir Frostington, the lodge's seven-foot snowman, wore Colonel Pemberton's famous top hat. At half past three, the hat was gone."
3. (notebook) "The Blue team was being judged the whole time. The teachers and students were on the junior judging panel. And the note's joke only made sense to guests who were at Saturday's welcome dinner."
4. (notebook) "Footprints led to the East Wing stairs, where rooms end in eleven to twenty. And the prankster bragged that back home, the snow lasts until spring."
5. (suspects, 5 left: Effie Hollis, Verity Hollis, Hazel Pilbeam, Ada Varley, Blanche Varley) "That leaves five contestants."
6. (suspects) "Two clues left. A dropped mitten had a surname starting somewhere from A to L. And where the hat had been, someone left a toffee-apple stick, licked perfectly clean."
7. (ask "Who took the top hat?") "So, who took the top hat? Comment your guess. The answer is in Part 2."

**P2 narration**
1. "Who took the top hat? Let's check the last clues."
2. "The mitten's surname starts from A to L, so the Varleys and Hazel Pilbeam are out."
3. "And the toffee-apple stick means the prankster's snack was a toffee apple. Effie Hollis had chestnuts."
4. "The prankster was Verity Hollis, a dentist from Buffalo, in room one eleven!"
5. (end card) "Twelve snowed-in cases are waiting in The Thief Stayed the Night, in paperback. The link to buy is in the bio and the description."

**YouTube title (P1):** Who took the snowman's top hat? ⛄ A snowed-in logic mystery
**YouTube description (P1):**
> Forty-eight contestants, one missing top hat, seven clues. Can you find the prankster? Comment your guess. Answer in Part 2.
>
> 📖 The Thief Stayed the Night (Frostwood 1): https://www.amazon.com/dp/B0HLMMS675
>
> Cozy puzzles and mysteries from Blake La Pierre. #shorts #puzzle #cozy

**TikTok caption (P1):** same text, with "📖 The Thief Stayed the Night (Frostwood 1) · link to buy in bio" and #logicpuzzle #cozymystery #whodunit #puzzlebook #booktok
**YouTube title (P2):** The snowman's top hat: the answer ⛄
**YouTube description (P2):** "The prankster was Verity Hollis, in room 111. Did you get it?" plus the same book link and hashtags.
Set YouTube Related video P1 → P2.

### Promo 2: `frostwood-express-winter`: a cozy Train Tracks Short for the holiday break
This is a single Short that shows the answer at the end, so it doesn't need a Part 2. It uses Easy puzzle No. 2 from Frostwood Express (6×6) with the existing `tracks` panel. On screen: rows 2 4 4 5 5 2, columns 4 1 3 4 5 5, with the given pieces at cells 6 (SW), 11 (NS), 14 (ES) and 21 (ES).

**Narration**
1. (lodge, big text "Snowed in? Lay the track.") "Snowed in for the holidays? Here's a cozy puzzle for a quiet afternoon."
2. "This is a Train Tracks puzzle from Frostwood Express. Lay one railway from the arrow on the left to the arrow at the bottom."
3. "The numbers tell you how many squares in each row and column hold track. No branches, no loops."
4. "Pause the video and try it. Fifteen seconds, starting now."
5. (solution) "Here's the track. Did the train make it home?"
6. (end card "200 puzzles · Frostwood Express · paperback · on Amazon") "There are two hundred more, from easy to expert, in Frostwood Express. The link to buy is in the bio and the description."

**YouTube title:** Can you lay the track before the snow melts? 🚂 Train Tracks puzzle
**YouTube description:**
> A cozy Train Tracks logic puzzle for a snowy afternoon. Pause and try it in 15 seconds, then see the answer.
>
> 📖 Frostwood Express (Frostwood 2): https://www.amazon.com/dp/B0HLMB966Q
>
> Cozy puzzles and mysteries from Blake La Pierre. #shorts #puzzle #cozy

**TikTok caption:** same hook, with "📖 Frostwood Express · link to buy in bio" and #traintracks #logicpuzzle #brainteaser #puzzlebook #booktok

### Promo 3: `frostwood-winter-trio`: a Frostwood series roundup for Dec 26–Jan 10
This one covers the post-Christmas "what now" gap that holiday.md sets aside for Frostwood. It uses the existing lodge and fire scenes and the end-card cover. It links to Thief as the entry point, and mentions Express, Bridges, Stars and Tents.

**Narration**
1. (lodge, big text "Finished your Christmas puzzles?") "Finished your Christmas puzzles? There's a whole snowy village of them."
2. (hall) "In The Thief Stayed the Night, twelve cozy cases unfold in a snowbound lodge. Cross suspects off the register, clue by clue. No violence, ever."
3. (fire) "Then ride the Frostwood Express through two hundred Train Tracks puzzles, and try Bridges, Stars and Tents in Frostwood."
4. (end card "A Frostwood Puzzle Book · start with Book 1") "Start with The Thief Stayed the Night, Book 1 of A Frostwood Puzzle Book. The link is in the bio and the description."

**YouTube title:** Finished your Christmas puzzles? Welcome to Frostwood ❄️
**YouTube description:**
> Cozy winter logic puzzles and snowed-in mysteries, set in the Frostwood. Start with Book 1.
>
> 📖 The Thief Stayed the Night: https://www.amazon.com/dp/B0HLMMS675
> 🚂 Frostwood Express: https://www.amazon.com/dp/B0HLMB966Q
> 🌉 Bridges of Frostwood: https://www.amazon.com/dp/B0HN6JKQQV
>
> Cozy puzzles and mysteries from Blake La Pierre. #shorts #puzzle #cozy

**TikTok caption:** "Finished your Christmas puzzles? There's a whole snowy village of them. ❄️" with "📖 A Frostwood Puzzle Book · link in bio" and #cozygames #logicpuzzle #puzzlebook #wintervibes #booktok

### Also free, for Blake to post himself if he wants
- Repin the existing Pinterest pins [the-thief-stayed-the-night-pin-1/2](social/pinterest/) and [frostwood-express-pin-1/2](social/pinterest/) to the *Cozy Winter Puzzle Books* board, using the text in [pins.md](social/pinterest/pins.md).
- Share the Frostwood gift-guide lines from [holiday.md §3](holiday.md#3-gift-guide-copy).
