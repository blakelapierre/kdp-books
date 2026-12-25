# Verification report: Cobblestones of Frostwood

Generated 2026-12-24 17:31 PST by `src/verify.py` in 17.1 s.

- Puzzles checked: **160** (+ the worked example: unique, solved with basic singles alone)
- Well formed (patches of 2-5 connected stones) and the stored solution obeys every rule and keeps every given: **160/160**
- Exactly one solution (SAT solver CaDiCaL via python-sat, `suguru.sat_solutions`), equal to the stored solution: **160/160**
- Independent backtracking counter (`sug_bt.py`, no SAT, no shared code) finds exactly one solution, the same one: **160/160**
- Meet their difficulty band (grid size and recomputed logic grade fit the band rule), and the stored grade matches the recomputed one: **160/160**
- Counter cross-check on mutated copies (one given removed, one number added): SAT and backtracking agree in **160/160** cases (mutations gave 0 solutions: 107, exactly 1: 12, 2+: 41)
- No duplicate puzzles: **True**; numbered 1..160 in order: **True**

Logic tiers (the step-by-step solver in `suguru.py`): T1 = naked singles, hidden singles and patch completion; T2 = + pointing (locked candidates) and naked/hidden pairs inside a patch; T3 = + one-step trial (what if?). "Patch steps" counts the T2 eliminations; "what-if steps" counts the T3 eliminations.

| Band | Grid | Puzzles | Nos. | Band rule | Given stones | Tier | Patch steps (range) | What-if steps (range) |
|---|---|---|---|---|---|---|---|---|
| Easy | 6×6 | 40 | 1-40 | basic singles only (T1), at least 36% of stones given | 13-26 | T1 | 0-0 | 0-0 |
| Medium | 7×7 | 40 | 41-80 | needs patch-following steps (T2), at least 2 of them, no what-if | 2-12 | T2 | 2-43 | 0-0 |
| Hard | 8×8 | 40 | 81-120 | needs patch-following steps (T2), at least 6 of them, no what-if | 5-15 | T2 | 13-50 | 0-0 |
| Expert | 9×9 | 40 | 121-160 | T2 with at least 12 patch-following steps, or 1-4 what-if steps (T3) | 4-13 | T2, T3 | 19-72 | 0-4 |

## Per-puzzle results

| # | Band | Grid | Given | SAT solutions | Unique | Backtracking agrees | Tier | Patch steps | What-if steps | Band ok |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Easy | 6×6 | 26 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 2 | Easy | 6×6 | 22 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 3 | Easy | 6×6 | 20 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 4 | Easy | 6×6 | 19 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 5 | Easy | 6×6 | 18 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 6 | Easy | 6×6 | 18 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 7 | Easy | 6×6 | 16 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 8 | Easy | 6×6 | 15 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 9 | Easy | 6×6 | 15 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 10 | Easy | 6×6 | 14 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 11 | Easy | 6×6 | 14 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 12 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 13 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 14 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 15 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 16 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 17 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 18 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 19 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 20 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 21 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 22 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 23 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 24 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 25 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 26 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 27 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 28 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 29 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 30 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 31 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 32 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 33 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 34 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 35 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 36 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 37 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 38 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 39 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 40 | Easy | 6×6 | 13 | 1 | yes | yes | T1 | 0 | 0 | yes |
| 41 | Medium | 7×7 | 10 | 1 | yes | yes | T2 | 2 | 0 | yes |
| 42 | Medium | 7×7 | 10 | 1 | yes | yes | T2 | 5 | 0 | yes |
| 43 | Medium | 7×7 | 12 | 1 | yes | yes | T2 | 8 | 0 | yes |
| 44 | Medium | 7×7 | 12 | 1 | yes | yes | T2 | 9 | 0 | yes |
| 45 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 13 | 0 | yes |
| 46 | Medium | 7×7 | 10 | 1 | yes | yes | T2 | 15 | 0 | yes |
| 47 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 15 | 0 | yes |
| 48 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 15 | 0 | yes |
| 49 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 16 | 0 | yes |
| 50 | Medium | 7×7 | 8 | 1 | yes | yes | T2 | 17 | 0 | yes |
| 51 | Medium | 7×7 | 8 | 1 | yes | yes | T2 | 17 | 0 | yes |
| 52 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 17 | 0 | yes |
| 53 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 17 | 0 | yes |
| 54 | Medium | 7×7 | 9 | 1 | yes | yes | T2 | 18 | 0 | yes |
| 55 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 19 | 0 | yes |
| 56 | Medium | 7×7 | 9 | 1 | yes | yes | T2 | 20 | 0 | yes |
| 57 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 20 | 0 | yes |
| 58 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 21 | 0 | yes |
| 59 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 21 | 0 | yes |
| 60 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 22 | 0 | yes |
| 61 | Medium | 7×7 | 8 | 1 | yes | yes | T2 | 25 | 0 | yes |
| 62 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 25 | 0 | yes |
| 63 | Medium | 7×7 | 5 | 1 | yes | yes | T2 | 25 | 0 | yes |
| 64 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 26 | 0 | yes |
| 65 | Medium | 7×7 | 8 | 1 | yes | yes | T2 | 28 | 0 | yes |
| 66 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 28 | 0 | yes |
| 67 | Medium | 7×7 | 2 | 1 | yes | yes | T2 | 28 | 0 | yes |
| 68 | Medium | 7×7 | 9 | 1 | yes | yes | T2 | 29 | 0 | yes |
| 69 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 29 | 0 | yes |
| 70 | Medium | 7×7 | 8 | 1 | yes | yes | T2 | 30 | 0 | yes |
| 71 | Medium | 7×7 | 7 | 1 | yes | yes | T2 | 30 | 0 | yes |
| 72 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 31 | 0 | yes |
| 73 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 31 | 0 | yes |
| 74 | Medium | 7×7 | 4 | 1 | yes | yes | T2 | 33 | 0 | yes |
| 75 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 34 | 0 | yes |
| 76 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 34 | 0 | yes |
| 77 | Medium | 7×7 | 6 | 1 | yes | yes | T2 | 35 | 0 | yes |
| 78 | Medium | 7×7 | 5 | 1 | yes | yes | T2 | 35 | 0 | yes |
| 79 | Medium | 7×7 | 5 | 1 | yes | yes | T2 | 38 | 0 | yes |
| 80 | Medium | 7×7 | 4 | 1 | yes | yes | T2 | 43 | 0 | yes |
| 81 | Hard | 8×8 | 11 | 1 | yes | yes | T2 | 13 | 0 | yes |
| 82 | Hard | 8×8 | 12 | 1 | yes | yes | T2 | 16 | 0 | yes |
| 83 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 16 | 0 | yes |
| 84 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 17 | 0 | yes |
| 85 | Hard | 8×8 | 11 | 1 | yes | yes | T2 | 20 | 0 | yes |
| 86 | Hard | 8×8 | 6 | 1 | yes | yes | T2 | 20 | 0 | yes |
| 87 | Hard | 8×8 | 12 | 1 | yes | yes | T2 | 21 | 0 | yes |
| 88 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 22 | 0 | yes |
| 89 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 22 | 0 | yes |
| 90 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 24 | 0 | yes |
| 91 | Hard | 8×8 | 8 | 1 | yes | yes | T2 | 24 | 0 | yes |
| 92 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 25 | 0 | yes |
| 93 | Hard | 8×8 | 6 | 1 | yes | yes | T2 | 25 | 0 | yes |
| 94 | Hard | 8×8 | 15 | 1 | yes | yes | T2 | 26 | 0 | yes |
| 95 | Hard | 8×8 | 14 | 1 | yes | yes | T2 | 27 | 0 | yes |
| 96 | Hard | 8×8 | 11 | 1 | yes | yes | T2 | 27 | 0 | yes |
| 97 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 28 | 0 | yes |
| 98 | Hard | 8×8 | 7 | 1 | yes | yes | T2 | 28 | 0 | yes |
| 99 | Hard | 8×8 | 7 | 1 | yes | yes | T2 | 28 | 0 | yes |
| 100 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 29 | 0 | yes |
| 101 | Hard | 8×8 | 11 | 1 | yes | yes | T2 | 30 | 0 | yes |
| 102 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 30 | 0 | yes |
| 103 | Hard | 8×8 | 5 | 1 | yes | yes | T2 | 30 | 0 | yes |
| 104 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 31 | 0 | yes |
| 105 | Hard | 8×8 | 6 | 1 | yes | yes | T2 | 32 | 0 | yes |
| 106 | Hard | 8×8 | 5 | 1 | yes | yes | T2 | 32 | 0 | yes |
| 107 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 34 | 0 | yes |
| 108 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 34 | 0 | yes |
| 109 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 35 | 0 | yes |
| 110 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 37 | 0 | yes |
| 111 | Hard | 8×8 | 8 | 1 | yes | yes | T2 | 37 | 0 | yes |
| 112 | Hard | 8×8 | 10 | 1 | yes | yes | T2 | 38 | 0 | yes |
| 113 | Hard | 8×8 | 9 | 1 | yes | yes | T2 | 38 | 0 | yes |
| 114 | Hard | 8×8 | 8 | 1 | yes | yes | T2 | 40 | 0 | yes |
| 115 | Hard | 8×8 | 7 | 1 | yes | yes | T2 | 41 | 0 | yes |
| 116 | Hard | 8×8 | 8 | 1 | yes | yes | T2 | 42 | 0 | yes |
| 117 | Hard | 8×8 | 7 | 1 | yes | yes | T2 | 45 | 0 | yes |
| 118 | Hard | 8×8 | 8 | 1 | yes | yes | T2 | 47 | 0 | yes |
| 119 | Hard | 8×8 | 5 | 1 | yes | yes | T2 | 49 | 0 | yes |
| 120 | Hard | 8×8 | 7 | 1 | yes | yes | T2 | 50 | 0 | yes |
| 121 | Expert | 9×9 | 11 | 1 | yes | yes | T2 | 19 | 0 | yes |
| 122 | Expert | 9×9 | 9 | 1 | yes | yes | T2 | 19 | 0 | yes |
| 123 | Expert | 9×9 | 10 | 1 | yes | yes | T2 | 24 | 0 | yes |
| 124 | Expert | 9×9 | 13 | 1 | yes | yes | T2 | 32 | 0 | yes |
| 125 | Expert | 9×9 | 12 | 1 | yes | yes | T2 | 37 | 0 | yes |
| 126 | Expert | 9×9 | 8 | 1 | yes | yes | T2 | 38 | 0 | yes |
| 127 | Expert | 9×9 | 8 | 1 | yes | yes | T2 | 38 | 0 | yes |
| 128 | Expert | 9×9 | 10 | 1 | yes | yes | T2 | 40 | 0 | yes |
| 129 | Expert | 9×9 | 8 | 1 | yes | yes | T2 | 41 | 0 | yes |
| 130 | Expert | 9×9 | 7 | 1 | yes | yes | T2 | 44 | 0 | yes |
| 131 | Expert | 9×9 | 12 | 1 | yes | yes | T2 | 45 | 0 | yes |
| 132 | Expert | 9×9 | 11 | 1 | yes | yes | T2 | 46 | 0 | yes |
| 133 | Expert | 9×9 | 9 | 1 | yes | yes | T2 | 46 | 0 | yes |
| 134 | Expert | 9×9 | 7 | 1 | yes | yes | T2 | 49 | 0 | yes |
| 135 | Expert | 9×9 | 8 | 1 | yes | yes | T2 | 51 | 0 | yes |
| 136 | Expert | 9×9 | 11 | 1 | yes | yes | T2 | 52 | 0 | yes |
| 137 | Expert | 9×9 | 7 | 1 | yes | yes | T2 | 52 | 0 | yes |
| 138 | Expert | 9×9 | 9 | 1 | yes | yes | T2 | 53 | 0 | yes |
| 139 | Expert | 9×9 | 6 | 1 | yes | yes | T2 | 53 | 0 | yes |
| 140 | Expert | 9×9 | 12 | 1 | yes | yes | T2 | 56 | 0 | yes |
| 141 | Expert | 9×9 | 8 | 1 | yes | yes | T2 | 59 | 0 | yes |
| 142 | Expert | 9×9 | 4 | 1 | yes | yes | T2 | 59 | 0 | yes |
| 143 | Expert | 9×9 | 9 | 1 | yes | yes | T2 | 64 | 0 | yes |
| 144 | Expert | 9×9 | 7 | 1 | yes | yes | T2 | 72 | 0 | yes |
| 145 | Expert | 9×9 | 11 | 1 | yes | yes | T3 | 26 | 1 | yes |
| 146 | Expert | 9×9 | 10 | 1 | yes | yes | T3 | 37 | 1 | yes |
| 147 | Expert | 9×9 | 7 | 1 | yes | yes | T3 | 39 | 1 | yes |
| 148 | Expert | 9×9 | 7 | 1 | yes | yes | T3 | 44 | 1 | yes |
| 149 | Expert | 9×9 | 10 | 1 | yes | yes | T3 | 54 | 1 | yes |
| 150 | Expert | 9×9 | 5 | 1 | yes | yes | T3 | 56 | 1 | yes |
| 151 | Expert | 9×9 | 5 | 1 | yes | yes | T3 | 61 | 1 | yes |
| 152 | Expert | 9×9 | 9 | 1 | yes | yes | T3 | 63 | 1 | yes |
| 153 | Expert | 9×9 | 8 | 1 | yes | yes | T3 | 65 | 1 | yes |
| 154 | Expert | 9×9 | 9 | 1 | yes | yes | T3 | 47 | 2 | yes |
| 155 | Expert | 9×9 | 7 | 1 | yes | yes | T3 | 47 | 2 | yes |
| 156 | Expert | 9×9 | 9 | 1 | yes | yes | T3 | 48 | 2 | yes |
| 157 | Expert | 9×9 | 9 | 1 | yes | yes | T3 | 53 | 2 | yes |
| 158 | Expert | 9×9 | 7 | 1 | yes | yes | T3 | 63 | 2 | yes |
| 159 | Expert | 9×9 | 5 | 1 | yes | yes | T3 | 72 | 3 | yes |
| 160 | Expert | 9×9 | 9 | 1 | yes | yes | T3 | 55 | 4 | yes |

**Result: ALL CHECKS PASSED**
