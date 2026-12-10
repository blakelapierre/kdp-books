# Verification: The Scales of Frostwood

Independent verifier `src/verify.py` (does not import the generator). Seed 20261210, PYTHONHASHSEED=0.

For every puzzle the scales are parsed back from the printed English text, then: exact fraction
Gauss-Jordan solve (full rank, so exactly one solution over all numbers, equal to the printed answer);
brute force over every whole weight 1–30 oz for every item (exactly one fit); a breadth-first
search for the fewest combine moves (two scales added or taken away, either may be doubled) with
peeling (one unknown kind left on a scale) always allowed; band rules; walk-through arithmetic;
hint scale numbers; pan and brass limits; duplicates; banned-word scan.

**Result: 120 of 120 puzzles pass. Failures: 0. Duplicates: 0.**

| Band | Puzzles | Items (= scales) | Fewest combine moves | Pass |
|---|---|---|---|---|
| Easy | 30 | 2 | 0: 30 | 30/30 |
| Medium | 30 | 3 | 0: 30 | 30/30 |
| Hard | 30 | 4 | 1: 30 | 30/30 |
| Expert | 30 | 5 | 2: 27, 3: 3 | 30/30 |

| No. | Band | Items | One-kind scales at start | Fewest combines | Brute-force fits (1–30 oz) | Result |
|---|---|---|---|---|---|---|
| 1 | Easy | 2 | 1 | 0 | 1 | PASS |
| 2 | Easy | 2 | 1 | 0 | 1 | PASS |
| 3 | Easy | 2 | 1 | 0 | 1 | PASS |
| 4 | Easy | 2 | 1 | 0 | 1 | PASS |
| 5 | Easy | 2 | 1 | 0 | 1 | PASS |
| 6 | Easy | 2 | 1 | 0 | 1 | PASS |
| 7 | Easy | 2 | 1 | 0 | 1 | PASS |
| 8 | Easy | 2 | 1 | 0 | 1 | PASS |
| 9 | Easy | 2 | 1 | 0 | 1 | PASS |
| 10 | Easy | 2 | 1 | 0 | 1 | PASS |
| 11 | Easy | 2 | 1 | 0 | 1 | PASS |
| 12 | Easy | 2 | 1 | 0 | 1 | PASS |
| 13 | Easy | 2 | 1 | 0 | 1 | PASS |
| 14 | Easy | 2 | 1 | 0 | 1 | PASS |
| 15 | Easy | 2 | 1 | 0 | 1 | PASS |
| 16 | Easy | 2 | 1 | 0 | 1 | PASS |
| 17 | Easy | 2 | 1 | 0 | 1 | PASS |
| 18 | Easy | 2 | 1 | 0 | 1 | PASS |
| 19 | Easy | 2 | 1 | 0 | 1 | PASS |
| 20 | Easy | 2 | 1 | 0 | 1 | PASS |
| 21 | Easy | 2 | 1 | 0 | 1 | PASS |
| 22 | Easy | 2 | 1 | 0 | 1 | PASS |
| 23 | Easy | 2 | 1 | 0 | 1 | PASS |
| 24 | Easy | 2 | 1 | 0 | 1 | PASS |
| 25 | Easy | 2 | 1 | 0 | 1 | PASS |
| 26 | Easy | 2 | 1 | 0 | 1 | PASS |
| 27 | Easy | 2 | 1 | 0 | 1 | PASS |
| 28 | Easy | 2 | 1 | 0 | 1 | PASS |
| 29 | Easy | 2 | 1 | 0 | 1 | PASS |
| 30 | Easy | 2 | 1 | 0 | 1 | PASS |
| 31 | Medium | 3 | 1 | 0 | 1 | PASS |
| 32 | Medium | 3 | 1 | 0 | 1 | PASS |
| 33 | Medium | 3 | 1 | 0 | 1 | PASS |
| 34 | Medium | 3 | 1 | 0 | 1 | PASS |
| 35 | Medium | 3 | 1 | 0 | 1 | PASS |
| 36 | Medium | 3 | 1 | 0 | 1 | PASS |
| 37 | Medium | 3 | 1 | 0 | 1 | PASS |
| 38 | Medium | 3 | 1 | 0 | 1 | PASS |
| 39 | Medium | 3 | 1 | 0 | 1 | PASS |
| 40 | Medium | 3 | 1 | 0 | 1 | PASS |
| 41 | Medium | 3 | 1 | 0 | 1 | PASS |
| 42 | Medium | 3 | 1 | 0 | 1 | PASS |
| 43 | Medium | 3 | 1 | 0 | 1 | PASS |
| 44 | Medium | 3 | 1 | 0 | 1 | PASS |
| 45 | Medium | 3 | 1 | 0 | 1 | PASS |
| 46 | Medium | 3 | 1 | 0 | 1 | PASS |
| 47 | Medium | 3 | 1 | 0 | 1 | PASS |
| 48 | Medium | 3 | 1 | 0 | 1 | PASS |
| 49 | Medium | 3 | 1 | 0 | 1 | PASS |
| 50 | Medium | 3 | 1 | 0 | 1 | PASS |
| 51 | Medium | 3 | 1 | 0 | 1 | PASS |
| 52 | Medium | 3 | 1 | 0 | 1 | PASS |
| 53 | Medium | 3 | 1 | 0 | 1 | PASS |
| 54 | Medium | 3 | 1 | 0 | 1 | PASS |
| 55 | Medium | 3 | 1 | 0 | 1 | PASS |
| 56 | Medium | 3 | 1 | 0 | 1 | PASS |
| 57 | Medium | 3 | 1 | 0 | 1 | PASS |
| 58 | Medium | 3 | 1 | 0 | 1 | PASS |
| 59 | Medium | 3 | 1 | 0 | 1 | PASS |
| 60 | Medium | 3 | 1 | 0 | 1 | PASS |
| 61 | Hard | 4 | 0 | 1 | 1 | PASS |
| 62 | Hard | 4 | 0 | 1 | 1 | PASS |
| 63 | Hard | 4 | 0 | 1 | 1 | PASS |
| 64 | Hard | 4 | 0 | 1 | 1 | PASS |
| 65 | Hard | 4 | 0 | 1 | 1 | PASS |
| 66 | Hard | 4 | 0 | 1 | 1 | PASS |
| 67 | Hard | 4 | 0 | 1 | 1 | PASS |
| 68 | Hard | 4 | 0 | 1 | 1 | PASS |
| 69 | Hard | 4 | 0 | 1 | 1 | PASS |
| 70 | Hard | 4 | 0 | 1 | 1 | PASS |
| 71 | Hard | 4 | 0 | 1 | 1 | PASS |
| 72 | Hard | 4 | 0 | 1 | 1 | PASS |
| 73 | Hard | 4 | 0 | 1 | 1 | PASS |
| 74 | Hard | 4 | 0 | 1 | 1 | PASS |
| 75 | Hard | 4 | 0 | 1 | 1 | PASS |
| 76 | Hard | 4 | 0 | 1 | 1 | PASS |
| 77 | Hard | 4 | 0 | 1 | 1 | PASS |
| 78 | Hard | 4 | 0 | 1 | 1 | PASS |
| 79 | Hard | 4 | 0 | 1 | 1 | PASS |
| 80 | Hard | 4 | 0 | 1 | 1 | PASS |
| 81 | Hard | 4 | 0 | 1 | 1 | PASS |
| 82 | Hard | 4 | 0 | 1 | 1 | PASS |
| 83 | Hard | 4 | 0 | 1 | 1 | PASS |
| 84 | Hard | 4 | 0 | 1 | 1 | PASS |
| 85 | Hard | 4 | 0 | 1 | 1 | PASS |
| 86 | Hard | 4 | 0 | 1 | 1 | PASS |
| 87 | Hard | 4 | 0 | 1 | 1 | PASS |
| 88 | Hard | 4 | 0 | 1 | 1 | PASS |
| 89 | Hard | 4 | 0 | 1 | 1 | PASS |
| 90 | Hard | 4 | 0 | 1 | 1 | PASS |
| 91 | Expert | 5 | 0 | 3 | 1 | PASS |
| 92 | Expert | 5 | 0 | 2 | 1 | PASS |
| 93 | Expert | 5 | 0 | 2 | 1 | PASS |
| 94 | Expert | 5 | 0 | 2 | 1 | PASS |
| 95 | Expert | 5 | 0 | 2 | 1 | PASS |
| 96 | Expert | 5 | 0 | 2 | 1 | PASS |
| 97 | Expert | 5 | 0 | 2 | 1 | PASS |
| 98 | Expert | 5 | 0 | 2 | 1 | PASS |
| 99 | Expert | 5 | 0 | 2 | 1 | PASS |
| 100 | Expert | 5 | 0 | 2 | 1 | PASS |
| 101 | Expert | 5 | 0 | 3 | 1 | PASS |
| 102 | Expert | 5 | 0 | 2 | 1 | PASS |
| 103 | Expert | 5 | 0 | 2 | 1 | PASS |
| 104 | Expert | 5 | 0 | 2 | 1 | PASS |
| 105 | Expert | 5 | 0 | 2 | 1 | PASS |
| 106 | Expert | 5 | 0 | 3 | 1 | PASS |
| 107 | Expert | 5 | 0 | 2 | 1 | PASS |
| 108 | Expert | 5 | 0 | 2 | 1 | PASS |
| 109 | Expert | 5 | 0 | 2 | 1 | PASS |
| 110 | Expert | 5 | 0 | 2 | 1 | PASS |
| 111 | Expert | 5 | 0 | 2 | 1 | PASS |
| 112 | Expert | 5 | 0 | 2 | 1 | PASS |
| 113 | Expert | 5 | 0 | 2 | 1 | PASS |
| 114 | Expert | 5 | 0 | 2 | 1 | PASS |
| 115 | Expert | 5 | 0 | 2 | 1 | PASS |
| 116 | Expert | 5 | 0 | 2 | 1 | PASS |
| 117 | Expert | 5 | 0 | 2 | 1 | PASS |
| 118 | Expert | 5 | 0 | 2 | 1 | PASS |
| 119 | Expert | 5 | 0 | 2 | 1 | PASS |
| 120 | Expert | 5 | 0 | 2 | 1 | PASS |
