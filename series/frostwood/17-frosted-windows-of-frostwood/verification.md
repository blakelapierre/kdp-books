# Verification report: Frosted Windows of Frostwood

Generated 2026-12-03 09:42 PST by `src/verify.py` in 0.5 s.

- Puzzles checked: **160** (+ the worked example: unique, solvable with the basic and pair rules alone)
- Well formed and the stored solution obeys every rule (no number twice among the clear squares of a row or column, no two frosted squares side by side, all clear squares joined): **160/160**
- Exactly one solution under the full rules (SAT solver CaDiCaL via python-sat, any square may be frosted), equal to the stored solution: **160/160**
- Independent backtracking counter (`hit_bt.py`, no SAT, no shared code) finds exactly one solution, the same one: **160/160**
- Meet their difficulty band (grid size, logic tier needed, number of what-if steps): **160/160**
- Counter cross-check on mutated copies (two numbers changed): SAT and backtracking agree in **160/160** cases (mutations gave 0 solutions: 131, exactly 1: 15, 2+: 14)
- No duplicate puzzles: **True**; numbered 1..160 in order: **True**

Logic tiers (the generator's own step-by-step solver, `hitori.py`): T1 = basic rules (a number seen once in its row and column stays clear; squares beside a frosted square are clear; a clear square frosts its twins in that row and column; a square whose frosting would cut the clear squares in two stays clear); T2 = + pair rules (of two twins in a line at least one is frosted, so a square between them stays clear; twins side by side mean every other twin in that line is frosted); T3 = + one-step trial (what if?).

| Band | Grid | Puzzles | Nos. | Band rule | Frosted squares | What-if steps (range) |
|---|---|---|---|---|---|---|
| Easy | 6×6 | 40 | 1–40 | basic and pair rules only (T1–T2) | 9–12 | 0–0 |
| Medium | 8×8 | 40 | 41–80 | needs T3, 1–2 what-ifs | 17–20 | 1–2 |
| Hard | 10×10 | 40 | 81–120 | needs T3, 3–6 what-ifs | 27–31 | 3–5 |
| Expert | 12×12 | 40 | 121–160 | needs T3, 7–25 what-ifs | 39–44 | 7–9 |

## Per-puzzle results

| # | Band | Grid | Frosted | SAT solutions | Unique | Backtracking agrees | Tier | What-if steps |
|---|---|---|---|---|---|---|---|---|
| 1 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 2 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 3 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 4 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 5 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 6 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 7 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 8 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 9 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 10 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 11 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 12 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 13 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 14 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 15 | Easy | 6×6 | 12 | 1 | yes | yes | T2 | 0 |
| 16 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 17 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 18 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 19 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 20 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 21 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 22 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 23 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 24 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 25 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 26 | Easy | 6×6 | 9 | 1 | yes | yes | T2 | 0 |
| 27 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 28 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 29 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 30 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 31 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 32 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 33 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 34 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 35 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 36 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 37 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 38 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 39 | Easy | 6×6 | 11 | 1 | yes | yes | T2 | 0 |
| 40 | Easy | 6×6 | 10 | 1 | yes | yes | T2 | 0 |
| 41 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 42 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 43 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 44 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 45 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 46 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 47 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 48 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 49 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 50 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 51 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 52 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 53 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 54 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 55 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 56 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 57 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 58 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 59 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 60 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 61 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 62 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 63 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 64 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 65 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 66 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 1 |
| 67 | Medium | 8×8 | 20 | 1 | yes | yes | T3 | 1 |
| 68 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 69 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 70 | Medium | 8×8 | 19 | 1 | yes | yes | T3 | 1 |
| 71 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 1 |
| 72 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 2 |
| 73 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 2 |
| 74 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 2 |
| 75 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 2 |
| 76 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 2 |
| 77 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 2 |
| 78 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 2 |
| 79 | Medium | 8×8 | 17 | 1 | yes | yes | T3 | 2 |
| 80 | Medium | 8×8 | 18 | 1 | yes | yes | T3 | 2 |
| 81 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 82 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 83 | Hard | 10×10 | 27 | 1 | yes | yes | T3 | 3 |
| 84 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 85 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 86 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 87 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 88 | Hard | 10×10 | 27 | 1 | yes | yes | T3 | 3 |
| 89 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 90 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 91 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 92 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 93 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 94 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 95 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 96 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 97 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 98 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 99 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 100 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 101 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 102 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 103 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 104 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 105 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 106 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 107 | Hard | 10×10 | 31 | 1 | yes | yes | T3 | 3 |
| 108 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 109 | Hard | 10×10 | 27 | 1 | yes | yes | T3 | 3 |
| 110 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 111 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 112 | Hard | 10×10 | 30 | 1 | yes | yes | T3 | 3 |
| 113 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 114 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 3 |
| 115 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 116 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 3 |
| 117 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 4 |
| 118 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 4 |
| 119 | Hard | 10×10 | 29 | 1 | yes | yes | T3 | 4 |
| 120 | Hard | 10×10 | 28 | 1 | yes | yes | T3 | 5 |
| 121 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 122 | Expert | 12×12 | 39 | 1 | yes | yes | T3 | 7 |
| 123 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 124 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 125 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 7 |
| 126 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 127 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 128 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 129 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 130 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 131 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 7 |
| 132 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 133 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 134 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 135 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 136 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 137 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 138 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 139 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 140 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 141 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 142 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 143 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 144 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 145 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 7 |
| 146 | Expert | 12×12 | 44 | 1 | yes | yes | T3 | 7 |
| 147 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 148 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 149 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 7 |
| 150 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 151 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 7 |
| 152 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 153 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 7 |
| 154 | Expert | 12×12 | 42 | 1 | yes | yes | T3 | 7 |
| 155 | Expert | 12×12 | 40 | 1 | yes | yes | T3 | 7 |
| 156 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 7 |
| 157 | Expert | 12×12 | 43 | 1 | yes | yes | T3 | 8 |
| 158 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 8 |
| 159 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 9 |
| 160 | Expert | 12×12 | 41 | 1 | yes | yes | T3 | 9 |

**Result: ALL CHECKS PASSED**
