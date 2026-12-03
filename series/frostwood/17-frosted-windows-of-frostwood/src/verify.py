"""Verifies every puzzle in ../data.json:
 1. well formed (numbers 1..n), and the stored solution obeys every rule (no repeated number among the
    clear squares of any row or column, no two frosted squares side by side, all clear squares joined)
 2. independent SAT solver (CaDiCaL via python-sat, lazy connectivity cuts) finds exactly one solution,
    equal to the stored one, under the full rules (any square may be frosted)
 3. independent backtracking counter (hit_bt.py, no SAT, no shared code) agrees: exactly one, the same
 4. difficulty band: grid size, logic tier needed is exactly the band's tier, and the number of
    one-step trials is inside the band's range
 5. the two counters also agree on a mutated copy of each puzzle (so they are not trivially both "1")
Writes ../verification.md and exits non-zero on any failure."""
import json, sys, time, random, copy, os
os.environ.setdefault("PYTHONHASHSEED", "0")
from multiprocessing import Pool
from hitori import sat_solutions, check_puzzle, check_solution, solve, need_tier
from hit_bt import bt_solutions
from gen import BANDS

BANDS["Example"] = dict(n=5, tier=2, fail=None, trials=(0, 0))


def mutate(p, seed):
    """Change the numbers of two random squares to other random numbers."""
    rnd = random.Random(seed); q = copy.deepcopy(p); n = q["n"]
    for _ in range(2):
        r, c = rnd.randrange(n), rnd.randrange(n)
        q["grid"][r][c] = rnd.choice([v for v in range(1, n + 1) if v != q["grid"][r][c]])
    return q


def one(p):
    check_puzzle(p); check_solution(p)
    sols = sat_solutions(p, 2)
    bts = bt_solutions(p, 2)
    t = need_tier(p)
    ok3, st = solve(p, 3, return_state=True)
    trials = st.stats.get("trial", 0) if t == 3 else 0
    q = mutate(p, p["num"] + 7)
    ms, mb = sat_solutions(q, 2), bt_solutions(q, 2)
    B = BANDS[p["band"]]
    band_ok = (p["n"] == B["n"] and
               (t == B["tier"] if B["fail"] is not None else t is not None and t <= B["tier"]) and
               B["trials"][0] <= trials <= B["trials"][1])
    return dict(num=p["num"], band=p["band"], size=f"{p['n']}×{p['n']}", k=sum(map(sum, p["sol"])),
                sat=len(sols), unique=len(sols) == 1 and sols[0] == p["sol"],
                bt=len(bts) == 1 and bts[0] == p["sol"], tier=t, trials=trials, band_ok=band_ok,
                mut_agree=(len(ms) == len(mb) and (len(ms) != 1 or ms == mb)), mut=len(ms))


if __name__ == "__main__":
    t0 = time.time()
    D = json.load(open("../data.json"))
    ps = D["Example"] + [p for b in ("Easy", "Medium", "Hard", "Expert") for p in D[b]]
    with Pool(6) as pool: R = pool.map(one, ps, chunksize=1)
    ex, R = R[0], R[1:]
    nums = [r["num"] for r in R]
    keys = [(p["n"], tuple(map(tuple, p["grid"]))) for p in ps[1:]]
    nodup = len(set(keys)) == len(keys)
    allok = all(r["unique"] and r["bt"] and r["band_ok"] and r["mut_agree"] for r in R) and ex["unique"] and ex["bt"] and ex["tier"] is not None and ex["tier"] <= 2 and nodup and nums == list(range(1, len(R) + 1))
    mut = [r["mut"] for r in R]
    L = ["# Verification report: Frosted Windows of Frostwood", "",
         f"Generated {time.strftime('%Y-%m-%d %H:%M %Z')} by `src/verify.py` in {round(time.time() - t0, 1)} s.", "",
         f"- Puzzles checked: **{len(R)}** (+ the worked example: unique, {'solvable with the basic and pair rules alone' if ex['tier'] and ex['tier'] <= 2 else 'tier ' + str(ex['tier'])})",
         f"- Well formed and the stored solution obeys every rule (no number twice among the clear squares of a row or column, no two frosted squares side by side, all clear squares joined): **{len(R)}/{len(R)}**",
         f"- Exactly one solution under the full rules (SAT solver CaDiCaL via python-sat, any square may be frosted), equal to the stored solution: **{sum(r['unique'] for r in R)}/{len(R)}**",
         f"- Independent backtracking counter (`hit_bt.py`, no SAT, no shared code) finds exactly one solution, the same one: **{sum(r['bt'] for r in R)}/{len(R)}**",
         f"- Meet their difficulty band (grid size, logic tier needed, number of what-if steps): **{sum(r['band_ok'] for r in R)}/{len(R)}**",
         f"- Counter cross-check on mutated copies (two numbers changed): SAT and backtracking agree in **{sum(r['mut_agree'] for r in R)}/{len(R)}** cases (mutations gave 0 solutions: {mut.count(0)}, exactly 1: {mut.count(1)}, 2+: {mut.count(2)})",
         f"- No duplicate puzzles: **{nodup}**; numbered 1..{len(R)} in order: **{nums == list(range(1, len(R) + 1))}**", "",
         "Logic tiers (the generator's own step-by-step solver, `hitori.py`): T1 = basic rules (a number seen once in its row and column stays clear; squares beside a frosted square are clear; a clear square frosts its twins in that row and column; a square whose frosting would cut the clear squares in two stays clear); "
         "T2 = + pair rules (of two twins in a line at least one is frosted, so a square between them stays clear; twins side by side mean every other twin in that line is frosted); T3 = + one-step trial (what if?).", "",
         "| Band | Grid | Puzzles | Nos. | Band rule | Frosted squares | What-if steps (range) |",
         "|---|---|---|---|---|---|---|"]
    for b in ("Easy", "Medium", "Hard", "Expert"):
        rs = [r for r in R if r["band"] == b]; B = BANDS[b]
        rule = {"Easy": "basic and pair rules only (T1–T2)", "Medium": "needs T3, 1–2 what-ifs", "Hard": "needs T3, 3–6 what-ifs", "Expert": "needs T3, 7–25 what-ifs"}[b]
        L.append(f"| {b} | {B['n']}×{B['n']} | {len(rs)} | {rs[0]['num']}–{rs[-1]['num']} | {rule} | {min(r['k'] for r in rs)}–{max(r['k'] for r in rs)} | {min(r['trials'] for r in rs)}–{max(r['trials'] for r in rs)} |")
    L += ["", "## Per-puzzle results", "",
          "| # | Band | Grid | Frosted | SAT solutions | Unique | Backtracking agrees | Tier | What-if steps |",
          "|---|---|---|---|---|---|---|---|---|"]
    for r in R:
        L.append(f"| {r['num']} | {r['band']} | {r['size']} | {r['k']} | {r['sat']} | {'yes' if r['unique'] else 'NO'} | {'yes' if r['bt'] else 'NO'} | T{r['tier']} | {r['trials']} |")
    L += ["", f"**Result: {'ALL CHECKS PASSED' if allok else 'FAILURES FOUND'}**", ""]
    open("../verification.md", "w").write("\n".join(L))
    print("ok" if allok else "FAIL", round(time.time() - t0, 1), "s")
    sys.exit(0 if allok else 1)
