"""Verifies every puzzle in ../data.json:
 1. well formed: regions are orthogonally connected groups of 2..5 cells, and the stored solution obeys
    every rule (each region of N cells holds 1..N once; cells that touch, even at a corner, differ) and keeps the givens
 2. the generator/SAT check (CaDiCaL via python-sat, suguru.sat_solutions) finds exactly one solution, equal to the stored one
 3. the independent backtracking counter (sug_bt.py, no SAT, no shared code) agrees: exactly one, the same
 4. difficulty band: grid size and the logic grade (recomputed with suguru.grade) fit the band rule in gen.fits
 5. the two counters also agree on a mutated copy of each puzzle (so they are not trivially both "1")
Writes ../verification.md and exits non-zero on any failure."""
import json, sys, time, random, copy, os
os.environ.setdefault("PYTHONHASHSEED", "0")
from multiprocessing import Pool
from suguru import sat_solutions, check_solution, grade, regions_of
from sug_bt import bt_solutions, valid_solution
from gen import BANDS, fits

BANDS = dict(BANDS); BANDS["Example"] = dict(n=5, count=1)
RULE = {"Easy": "basic singles only (T1), at least 36% of stones given",
        "Medium": "needs patch-following steps (T2), at least 2 of them, no what-if",
        "Hard": "needs patch-following steps (T2), at least 6 of them, no what-if",
        "Expert": "T2 with at least 12 patch-following steps, or 1-4 what-if steps (T3)",
        "Example": "basic singles only (T1)"}


def mutate(p, seed):
    """Remove one given and put a legal number (1 up to its patch size) on one random empty stone, so the puzzle changes."""
    rnd = random.Random(seed); q = copy.deepcopy(p); n = q["n"]
    givens = [(r, c) for r in range(n) for c in range(n) if q["given"][r][c]]
    empt = [(r, c) for r in range(n) for c in range(n) if not q["given"][r][c]]
    if givens:
        r, c = rnd.choice(givens); q["given"][r][c] = 0
    if empt:
        r, c = rnd.choice(empt)
        q["given"][r][c] = rnd.randint(1, len(regions_of(q)[q["reg"][r][c]]))   # a number the stone could legally hold
    return q


def one(p):
    regs = regions_of(p)
    wellformed = all(2 <= len(v) <= 5 for v in regs.values())
    try:
        check_solution(p); stored_ok = True
    except AssertionError:
        stored_ok = False
    stored_ok = stored_ok and valid_solution(p, p["sol"])
    sols = sat_solutions(p, 2)
    bts = bt_solutions(p, 2)
    g = grade(p)
    clues = sum(1 for row in p["given"] for v in row if v)
    band_ok = p["n"] == BANDS[p["band"]]["n"] and fits(p["band"], g, clues, p["n"] ** 2) and g == p["grade"]
    q = mutate(p, p.get("num", 0) + 7)
    ms, mb = sat_solutions(q, 3), bt_solutions(q, 3)
    return dict(num=p.get("num"), band=p["band"], size="%d×%d" % (p["n"], p["n"]), clues=clues, wellformed=wellformed and stored_ok,
                sat=len(sols), unique=len(sols) == 1 and sols[0] == p["sol"],
                bt=len(bts) == 1 and bts[0] == p["sol"], g=g, band_ok=band_ok,
                mut_agree=(len(ms) == len(mb) and (len(ms) != 1 or ms == mb)), mut=len(ms))


if __name__ == "__main__":
    t0 = time.time()
    D = json.load(open("../data.json"))
    ps = D["Example"] + [p for b in ("Easy", "Medium", "Hard", "Expert") for p in D[b]]
    with Pool(6) as pool: R = pool.map(one, ps, chunksize=1)
    ex, R = R[0], R[1:]
    nums = [r["num"] for r in R]
    keys = [(p["n"], tuple(map(tuple, p["reg"])), tuple(map(tuple, p["given"]))) for p in ps[1:]]
    nodup = len(set(keys)) == len(keys)
    good = lambda r: r["unique"] and r["bt"] and r["band_ok"] and r["mut_agree"] and r["wellformed"]
    allok = all(good(r) for r in R) and ex["unique"] and ex["bt"] and ex["wellformed"] and nodup and nums == list(range(1, len(R) + 1))
    mut = [r["mut"] for r in R]
    N = len(R)
    exok = ex["unique"] and ex["bt"] and ex["g"] and ex["g"]["tier"] == 1
    L = ["# Verification report: Cobblestones of Frostwood", "",
         "Generated %s by `src/verify.py` in %s s." % (time.strftime("%Y-%m-%d %H:%M %Z"), round(time.time() - t0, 1)), "",
         "- Puzzles checked: **%d** (+ the worked example: %s)" % (N, "unique, solved with basic singles alone" if exok else "CHECK"),
         "- Well formed (patches of 2-5 connected stones) and the stored solution obeys every rule and keeps every given: **%d/%d**" % (sum(r["wellformed"] for r in R), N),
         "- Exactly one solution (SAT solver CaDiCaL via python-sat, `suguru.sat_solutions`), equal to the stored solution: **%d/%d**" % (sum(r["unique"] for r in R), N),
         "- Independent backtracking counter (`sug_bt.py`, no SAT, no shared code) finds exactly one solution, the same one: **%d/%d**" % (sum(r["bt"] for r in R), N),
         "- Meet their difficulty band (grid size and recomputed logic grade fit the band rule), and the stored grade matches the recomputed one: **%d/%d**" % (sum(r["band_ok"] for r in R), N),
         "- Counter cross-check on mutated copies (one given removed, one number added): SAT and backtracking agree in **%d/%d** cases (mutations gave 0 solutions: %d, exactly 1: %d, 2+: %d)" % (sum(r["mut_agree"] for r in R), N, mut.count(0), mut.count(1), sum(1 for m in mut if m >= 2)),
         "- No duplicate puzzles: **%s**; numbered 1..%d in order: **%s**" % (nodup, N, nums == list(range(1, N + 1))), "",
         "Logic tiers (the step-by-step solver in `suguru.py`): T1 = naked singles, hidden singles and patch completion; "
         "T2 = + pointing (locked candidates) and naked/hidden pairs inside a patch; T3 = + one-step trial (what if?). "
         "\"Patch steps\" counts the T2 eliminations; \"what-if steps\" counts the T3 eliminations.", "",
         "| Band | Grid | Puzzles | Nos. | Band rule | Given stones | Tier | Patch steps (range) | What-if steps (range) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for b in ("Easy", "Medium", "Hard", "Expert"):
        rs = [r for r in R if r["band"] == b]
        if not rs: continue
        tiers = sorted({r["g"]["tier"] for r in rs})
        L.append("| %s | %s | %d | %d-%d | %s | %d-%d | %s | %d-%d | %d-%d |" % (b, rs[0]["size"], len(rs), rs[0]["num"], rs[-1]["num"], RULE[b],
                 min(r["clues"] for r in rs), max(r["clues"] for r in rs), ", ".join("T%d" % t for t in tiers),
                 min(r["g"]["t2"] for r in rs), max(r["g"]["t2"] for r in rs), min(r["g"]["trials"] for r in rs), max(r["g"]["trials"] for r in rs)))
    L += ["", "## Per-puzzle results", "",
          "| # | Band | Grid | Given | SAT solutions | Unique | Backtracking agrees | Tier | Patch steps | What-if steps | Band ok |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in R:
        g = r["g"] or {}
        L.append("| %s | %s | %s | %d | %d | %s | %s | T%s | %s | %s | %s |" % (r["num"], r["band"], r["size"], r["clues"], r["sat"],
                 "yes" if r["unique"] else "NO", "yes" if r["bt"] else "NO", g.get("tier", "-"), g.get("t2", "-"), g.get("trials", "-"), "yes" if r["band_ok"] else "NO"))
    L += ["", "**Result: %s**" % ("ALL CHECKS PASSED" if allok else "FAILURES FOUND"), ""]
    open("../verification.md", "w").write("\n".join(L))
    print("ok" if allok else "FAIL", round(time.time() - t0, 1), "s")
    sys.exit(0 if allok else 1)
