# Verification: The Quiet Hour Acrostics

Run `python3 src/verify.py`. This script does not use the generator's code. For every puzzle it writes each answer letter into its numbered square and checks the result against the passage.

Checks: numbers 1..N each used once; the filled diagram matches the passage exactly; first letters spell the title; every answer is in the ENABLE word list, is not a word of its own passage, and appears once in the book; no banned words in answers or clues; every answer has a clue that does not contain the answer.

Because every square takes its letter from exactly one answer box, a correct set of answers gives exactly one filled diagram.

| No. | Title | Letters | Clues | Result |
|---|---|---|---|---|
| 1 | The Fireside Chair | 82 | 16 | PASS |
| 2 | The Corner Tea Shop | 88 | 16 | PASS |
| 3 | Snowed In Together | 89 | 16 | PASS |
| 4 | Lamplight Reading | 90 | 16 | PASS |
| 5 | Patchwork Blanket | 90 | 16 | PASS |
| 6 | Fresh Bakery Bread | 93 | 16 | PASS |
| 7 | Grandpa's Workshop | 93 | 16 | PASS |
| 8 | The Village Green | 88 | 15 | PASS |
| 9 | Warm Wool Socks | 77 | 13 | PASS |
| 10 | Goodnight House | 83 | 14 | PASS |
| 11 | Library Thursday | 89 | 15 | PASS |
| 12 | Birthday Candles | 89 | 15 | PASS |
| 13 | Knitting Night | 78 | 13 | PASS |
| 14 | The Jigsaw Table | 84 | 14 | PASS |
| 15 | Board Game Night | 84 | 14 | PASS |
| 16 | Morning Fog Lifts | 91 | 15 | PASS |
| 17 | Secondhand Books | 91 | 15 | PASS |
| 18 | Soup on the Stove | 85 | 14 | PASS |
| 19 | Shooting Stars | 79 | 13 | PASS |
| 20 | Farmers Market | 81 | 13 | PASS |
| 21 | Rain on the Roof | 82 | 13 | PASS |
| 22 | Moonlit Garden | 83 | 13 | PASS |
| 23 | The Lemon Tart | 77 | 12 | PASS |
| 24 | Sunday Pancakes | 90 | 14 | PASS |
| 25 | Morning Kettle | 84 | 13 | PASS |
| 26 | The Cat's Chair | 80 | 12 | PASS |
| 27 | Red Geraniums | 81 | 12 | PASS |
| 28 | Hot Cocoa Day | 76 | 11 | PASS |
| 29 | Reading Nook | 92 | 11 | PASS |
| 30 | Family Photos | 84 | 12 | PASS |
| 31 | Spring Cleaning | 98 | 14 | PASS |
| 32 | The Bird Feeder | 93 | 13 | PASS |
| 33 | Puzzle Sunday | 86 | 12 | PASS |
| 34 | The Letter Tin | 87 | 12 | PASS |
| 35 | Sewing Basket | 87 | 12 | PASS |
| 36 | Sleepy Harbor | 87 | 12 | PASS |
| 37 | Flower Press | 80 | 11 | PASS |
| 38 | First Snowfall | 95 | 13 | PASS |
| 39 | Picnic Blanket | 95 | 13 | PASS |
| 40 | Baking Cookies | 96 | 13 | PASS |
| 41 | Garden Gloves | 91 | 12 | PASS |
| 42 | Country Lane | 84 | 11 | PASS |
| 43 | The Last Page | 84 | 11 | PASS |
| 44 | Beach Cottage | 92 | 12 | PASS |
| 45 | The Old Piano | 85 | 11 | PASS |
| 46 | Homemade Jam | 85 | 11 | PASS |
| 47 | Train Window | 88 | 11 | PASS |
| 48 | Autumn Walks | 90 | 11 | PASS |
| 49 | Apple Picking | 102 | 12 | PASS |
| 50 | Porch Light | 85 | 10 | PASS |
| 0 | Tea | 20 | 3 | PASS |

**Result: 50 of 50 puzzles pass (plus the worked example).**
