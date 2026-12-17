# Verification report: Lantern Walks of Frostwood

Generated 2026-12-17 09:51 PST by `src/verify.py` in 225.4 s (puzzles made by `PYTHONHASHSEED=0 python3 master.py`, fixed seeds).

- Puzzles checked: **100** (+ the worked example: unique, solvable with the T1 rules alone)
- Well formed (the stored walk is one closed loop with every square on it used exactly twice, passing every lantern and obeying every lantern rule): **100/100**
- Exactly one solution (SAT solver CaDiCaL via python-sat, `mz_sat.py`, single-loop rule added lazily), equal to the stored answer: **100/100**
- Independent backtracking counter (`mz_bt.py`, no SAT, no shared code) finds exactly one solution, the same one: **100/100**
- Solvable by logic alone (the step-by-step solver in `masyu.py` finishes with no more what-ifs than its band allows) and inside their difficulty band: **100/100**
- Counter cross-check on copies with three lanterns removed: SAT and backtracking agree in **100/100** cases (copies with exactly 1 solution: 1, 2+: 99, 0: 0)
- No duplicate puzzles: **True**; numbered 1..100 in order: **True**

Logic tiers (the generator's own step-by-step solver): T1 = square degree + lantern patterns + finished-walk rule; T2 = T1 + no early loop; T3 = T2 + what-if steps.

| Band | Grid | Lanterns | White / black | Walk length (squares) | Puzzles | Nos. | Band rule | No-early-loop steps | What-if steps |
|---|---|---|---|---|---|---|---|---|---|
| Easy | 6×6 | 5–11 | 105 / 51 | 16–32 | 20 | 1–20 | needs exactly T1, no what-ifs | 0–0 | 0–0 |
| Medium | 8×8 | 11–19 | 335 / 124 | 30–60 | 30 | 21–50 | needs exactly T2, no what-ifs | 1–8 | 0–0 |
| Hard | 10×10 | 19–29 | 520 / 218 | 56–100 | 30 | 51–80 | needs exactly T3, 1–3 what-ifs | 3–18 | 1–3 |
| Expert | 12×12 | 32–45 | 488 / 234 | 108–128 | 20 | 81–100 | needs exactly T3, 4–10 what-ifs | 11–20 | 6–10 |

## Per-puzzle results

| # | Band | Grid | Lanterns | Walk | SAT solutions | Unique | Backtracking agrees | Tier | No-early-loop steps | What-ifs |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Easy | 6×6 | 11 | 32 | 1 | yes | yes | T1 | 0 | 0 |
| 2 | Easy | 6×6 | 10 | 32 | 1 | yes | yes | T1 | 0 | 0 |
| 3 | Easy | 6×6 | 9 | 24 | 1 | yes | yes | T1 | 0 | 0 |
| 4 | Easy | 6×6 | 9 | 22 | 1 | yes | yes | T1 | 0 | 0 |
| 5 | Easy | 6×6 | 9 | 24 | 1 | yes | yes | T1 | 0 | 0 |
| 6 | Easy | 6×6 | 9 | 22 | 1 | yes | yes | T1 | 0 | 0 |
| 7 | Easy | 6×6 | 9 | 32 | 1 | yes | yes | T1 | 0 | 0 |
| 8 | Easy | 6×6 | 8 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 9 | Easy | 6×6 | 8 | 24 | 1 | yes | yes | T1 | 0 | 0 |
| 10 | Easy | 6×6 | 8 | 28 | 1 | yes | yes | T1 | 0 | 0 |
| 11 | Easy | 6×6 | 8 | 18 | 1 | yes | yes | T1 | 0 | 0 |
| 12 | Easy | 6×6 | 8 | 32 | 1 | yes | yes | T1 | 0 | 0 |
| 13 | Easy | 6×6 | 7 | 22 | 1 | yes | yes | T1 | 0 | 0 |
| 14 | Easy | 6×6 | 7 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 15 | Easy | 6×6 | 7 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 16 | Easy | 6×6 | 6 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 17 | Easy | 6×6 | 6 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 18 | Easy | 6×6 | 6 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 19 | Easy | 6×6 | 6 | 20 | 1 | yes | yes | T1 | 0 | 0 |
| 20 | Easy | 6×6 | 5 | 16 | 1 | yes | yes | T1 | 0 | 0 |
| 21 | Medium | 8×8 | 19 | 56 | 1 | yes | yes | T2 | 1 | 0 |
| 22 | Medium | 8×8 | 17 | 60 | 1 | yes | yes | T2 | 1 | 0 |
| 23 | Medium | 8×8 | 16 | 40 | 1 | yes | yes | T2 | 1 | 0 |
| 24 | Medium | 8×8 | 15 | 46 | 1 | yes | yes | T2 | 1 | 0 |
| 25 | Medium | 8×8 | 15 | 46 | 1 | yes | yes | T2 | 1 | 0 |
| 26 | Medium | 8×8 | 15 | 46 | 1 | yes | yes | T2 | 1 | 0 |
| 27 | Medium | 8×8 | 12 | 40 | 1 | yes | yes | T2 | 1 | 0 |
| 28 | Medium | 8×8 | 18 | 56 | 1 | yes | yes | T2 | 2 | 0 |
| 29 | Medium | 8×8 | 16 | 44 | 1 | yes | yes | T2 | 2 | 0 |
| 30 | Medium | 8×8 | 16 | 46 | 1 | yes | yes | T2 | 2 | 0 |
| 31 | Medium | 8×8 | 16 | 52 | 1 | yes | yes | T2 | 2 | 0 |
| 32 | Medium | 8×8 | 15 | 40 | 1 | yes | yes | T2 | 2 | 0 |
| 33 | Medium | 8×8 | 14 | 52 | 1 | yes | yes | T2 | 2 | 0 |
| 34 | Medium | 8×8 | 13 | 48 | 1 | yes | yes | T2 | 2 | 0 |
| 35 | Medium | 8×8 | 12 | 42 | 1 | yes | yes | T2 | 2 | 0 |
| 36 | Medium | 8×8 | 11 | 30 | 1 | yes | yes | T2 | 2 | 0 |
| 37 | Medium | 8×8 | 18 | 54 | 1 | yes | yes | T2 | 3 | 0 |
| 38 | Medium | 8×8 | 16 | 48 | 1 | yes | yes | T2 | 3 | 0 |
| 39 | Medium | 8×8 | 15 | 58 | 1 | yes | yes | T2 | 3 | 0 |
| 40 | Medium | 8×8 | 14 | 58 | 1 | yes | yes | T2 | 3 | 0 |
| 41 | Medium | 8×8 | 17 | 54 | 1 | yes | yes | T2 | 4 | 0 |
| 42 | Medium | 8×8 | 16 | 60 | 1 | yes | yes | T2 | 4 | 0 |
| 43 | Medium | 8×8 | 15 | 56 | 1 | yes | yes | T2 | 4 | 0 |
| 44 | Medium | 8×8 | 15 | 56 | 1 | yes | yes | T2 | 4 | 0 |
| 45 | Medium | 8×8 | 14 | 52 | 1 | yes | yes | T2 | 4 | 0 |
| 46 | Medium | 8×8 | 13 | 50 | 1 | yes | yes | T2 | 4 | 0 |
| 47 | Medium | 8×8 | 18 | 58 | 1 | yes | yes | T2 | 5 | 0 |
| 48 | Medium | 8×8 | 15 | 54 | 1 | yes | yes | T2 | 6 | 0 |
| 49 | Medium | 8×8 | 17 | 58 | 1 | yes | yes | T2 | 7 | 0 |
| 50 | Medium | 8×8 | 16 | 58 | 1 | yes | yes | T2 | 8 | 0 |
| 51 | Hard | 10×10 | 24 | 68 | 1 | yes | yes | T3 | 3 | 1 |
| 52 | Hard | 10×10 | 24 | 68 | 1 | yes | yes | T3 | 6 | 1 |
| 53 | Hard | 10×10 | 23 | 76 | 1 | yes | yes | T3 | 5 | 2 |
| 54 | Hard | 10×10 | 24 | 86 | 1 | yes | yes | T3 | 6 | 2 |
| 55 | Hard | 10×10 | 27 | 90 | 1 | yes | yes | T3 | 8 | 2 |
| 56 | Hard | 10×10 | 24 | 82 | 1 | yes | yes | T3 | 4 | 3 |
| 57 | Hard | 10×10 | 22 | 80 | 1 | yes | yes | T3 | 4 | 3 |
| 58 | Hard | 10×10 | 28 | 78 | 1 | yes | yes | T3 | 5 | 3 |
| 59 | Hard | 10×10 | 27 | 72 | 1 | yes | yes | T3 | 5 | 3 |
| 60 | Hard | 10×10 | 26 | 76 | 1 | yes | yes | T3 | 5 | 3 |
| 61 | Hard | 10×10 | 25 | 80 | 1 | yes | yes | T3 | 5 | 3 |
| 62 | Hard | 10×10 | 25 | 74 | 1 | yes | yes | T3 | 5 | 3 |
| 63 | Hard | 10×10 | 24 | 70 | 1 | yes | yes | T3 | 5 | 3 |
| 64 | Hard | 10×10 | 22 | 56 | 1 | yes | yes | T3 | 5 | 3 |
| 65 | Hard | 10×10 | 29 | 86 | 1 | yes | yes | T3 | 6 | 3 |
| 66 | Hard | 10×10 | 25 | 86 | 1 | yes | yes | T3 | 6 | 3 |
| 67 | Hard | 10×10 | 24 | 82 | 1 | yes | yes | T3 | 6 | 3 |
| 68 | Hard | 10×10 | 22 | 84 | 1 | yes | yes | T3 | 6 | 3 |
| 69 | Hard | 10×10 | 21 | 68 | 1 | yes | yes | T3 | 6 | 3 |
| 70 | Hard | 10×10 | 29 | 86 | 1 | yes | yes | T3 | 7 | 3 |
| 71 | Hard | 10×10 | 27 | 84 | 1 | yes | yes | T3 | 7 | 3 |
| 72 | Hard | 10×10 | 25 | 76 | 1 | yes | yes | T3 | 7 | 3 |
| 73 | Hard | 10×10 | 23 | 72 | 1 | yes | yes | T3 | 7 | 3 |
| 74 | Hard | 10×10 | 19 | 68 | 1 | yes | yes | T3 | 7 | 3 |
| 75 | Hard | 10×10 | 27 | 92 | 1 | yes | yes | T3 | 8 | 3 |
| 76 | Hard | 10×10 | 26 | 82 | 1 | yes | yes | T3 | 8 | 3 |
| 77 | Hard | 10×10 | 24 | 82 | 1 | yes | yes | T3 | 8 | 3 |
| 78 | Hard | 10×10 | 24 | 98 | 1 | yes | yes | T3 | 9 | 3 |
| 79 | Hard | 10×10 | 24 | 76 | 1 | yes | yes | T3 | 11 | 3 |
| 80 | Hard | 10×10 | 24 | 100 | 1 | yes | yes | T3 | 18 | 3 |
| 81 | Expert | 12×12 | 35 | 120 | 1 | yes | yes | T3 | 12 | 6 |
| 82 | Expert | 12×12 | 34 | 112 | 1 | yes | yes | T3 | 13 | 8 |
| 83 | Expert | 12×12 | 33 | 124 | 1 | yes | yes | T3 | 19 | 8 |
| 84 | Expert | 12×12 | 33 | 108 | 1 | yes | yes | T3 | 11 | 9 |
| 85 | Expert | 12×12 | 34 | 118 | 1 | yes | yes | T3 | 14 | 9 |
| 86 | Expert | 12×12 | 35 | 128 | 1 | yes | yes | T3 | 16 | 9 |
| 87 | Expert | 12×12 | 36 | 114 | 1 | yes | yes | T3 | 11 | 10 |
| 88 | Expert | 12×12 | 38 | 108 | 1 | yes | yes | T3 | 12 | 10 |
| 89 | Expert | 12×12 | 45 | 112 | 1 | yes | yes | T3 | 13 | 10 |
| 90 | Expert | 12×12 | 39 | 116 | 1 | yes | yes | T3 | 13 | 10 |
| 91 | Expert | 12×12 | 36 | 120 | 1 | yes | yes | T3 | 13 | 10 |
| 92 | Expert | 12×12 | 35 | 120 | 1 | yes | yes | T3 | 13 | 10 |
| 93 | Expert | 12×12 | 36 | 118 | 1 | yes | yes | T3 | 14 | 10 |
| 94 | Expert | 12×12 | 39 | 126 | 1 | yes | yes | T3 | 15 | 10 |
| 95 | Expert | 12×12 | 36 | 114 | 1 | yes | yes | T3 | 15 | 10 |
| 96 | Expert | 12×12 | 36 | 124 | 1 | yes | yes | T3 | 16 | 10 |
| 97 | Expert | 12×12 | 36 | 124 | 1 | yes | yes | T3 | 17 | 10 |
| 98 | Expert | 12×12 | 32 | 124 | 1 | yes | yes | T3 | 17 | 10 |
| 99 | Expert | 12×12 | 38 | 126 | 1 | yes | yes | T3 | 19 | 10 |
| 100 | Expert | 12×12 | 36 | 110 | 1 | yes | yes | T3 | 20 | 10 |

## Reproducibility

A second run of `PYTHONHASHSEED=0 python3 master.py` on 2026-12-17 produced a byte-identical `data.json` (`cmp` reports no difference).
