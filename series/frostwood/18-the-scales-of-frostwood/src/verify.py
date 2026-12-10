"""Independent verifier for The Scales of Frostwood -> ../verification.md
It does NOT import the generator (gen.py / scales.py). For every puzzle it re-reads each
scale from its printed English sentence (regex parser), then:
  1. solves the scales exactly (fraction Gauss-Jordan): the system must have full rank, so
     exactly one set of weights fits (over all numbers, not just whole ones), and that set
     must be the printed answer, in whole ounces inside the band's weight range;
  2. brute-forces every whole-number weight from 1 to 30 oz for every item (numpy) and
     requires exactly one fit (a second, method-independent uniqueness check);
  3. re-measures difficulty with its own breadth-first search over what is known:
     peel = a scale with one unknown kind left; combine = two scales added or subtracted
     (either may be doubled) leaving one unknown kind. Band rules: Easy 2 items / Medium 3
     items with no combine needed and exactly one one-kind scale to start; Hard 4 items,
     exactly 1 combine and no one-kind scale; Expert 5 items, 2-3 combines, no one-kind scale;
  4. checks the printed walk-through (every "N things = C oz" line and every "weighs W oz"
     matches the answer, and every item is found once), that the hint names real scales,
     pan sizes and brass limits, duplicates, and a no-Christmas / no-violence word scan.
Run from src/: PYTHONHASHSEED=0 python3 verify.py
"""
import json, os, re, sys
from fractions import Fraction
from collections import Counter
from itertools import product
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
D = json.load(open(os.path.join(ROOT, "data.json")))
RULES = {"Easy": (2, 0, 0, 1, 30, (2, 9)), "Medium": (3, 0, 0, 1, 45, (2, 12)),
         "Hard": (4, 1, 1, 0, 55, (2, 15)), "Expert": (5, 2, 3, 0, 60, (2, 18))}
BANNED = ["christmas", "santa", "xmas", "kill", "murder", "dead", "death", "blood", "gun", "knife", "stab", "poison", "weapon", "axe"]

def parse_side(s, names):
    counts = [0] * len(names); brass = 0
    for part in s.split(" + "):
        m = re.fullmatch(r"(\d+) oz", part)
        if m: brass += int(m[1]); continue
        m = re.fullmatch(r"(\d+) ([a-z' -]+)", part)
        if not m: raise ValueError("term? " + part)
        k, word = int(m[1]), m[2]
        hit = [i for i, (sg, pl) in enumerate(names) if word == (sg if k == 1 else pl)]
        if len(hit) != 1: raise ValueError("noun? " + part)
        counts[hit[0]] += k
    return counts, brass

def parse_scale(t, names):
    m = re.fullmatch(r"(.+) (balances|balance) (.+)\.", t)
    L, Lb = parse_side(m[1], names); R, Rb = parse_side(m[3], names)
    single_left = sum(L) == 1 and Lb == 0
    if (m[2] == "balances") != single_left: raise ValueError("verb agreement: " + t)
    return [l - r for l, r in zip(L, R)], Rb - Lb, L, R, Lb, Rb

def solve_exact(rows, n):
    M = [[Fraction(x) for x in a] + [Fraction(c)] for a, c in rows]
    r = 0
    for col in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None: return None
        M[r], M[piv] = M[piv], M[r]
        M[r] = [x / M[r][col] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return [M[i][n] for i in range(n)]

def brute(rows, n, hi=30):
    rng = np.arange(1, hi + 1)
    grids = np.meshgrid(*([rng] * (n - 1)), indexing="ij")
    flat = [g.ravel() for g in grids]
    sols = []
    for last in range(1, hi + 1):
        ok = np.ones(flat[0].shape, dtype=bool)
        for a, c in rows:
            tot = sum(a[i] * flat[i] for i in range(n - 1)) + a[n - 1] * last
            ok &= tot == c
        for idx in np.nonzero(ok)[0]:
            sols.append(tuple(int(f[idx]) for f in flat) + (last,))
    return sols

def one_unknown(a, c, known):
    c = Fraction(c)
    rest = []
    for i, x in enumerate(a):
        if x == 0: continue
        if i in known: c -= x * known[i]
        else: rest.append(i)
    return (rest[0], c / a[rest[0]]) if len(rest) == 1 else None

def closure(rows, known):
    known = dict(known)
    while True:
        new = False
        for a, c in rows:
            r = one_unknown(a, c, known)
            if r and r[0] not in known: known[r[0]] = r[1]; new = True
        if not new: return known

def min_combines(rows, n, cap=5):
    frontier = [closure(rows, {})]
    for depth in range(cap + 1):
        if any(len(k) == n for k in frontier): return depth
        nxt, seen = [], set()
        for known in frontier:
            for (p, (a1, c1)), (q, (a2, c2)) in product(enumerate(rows), repeat=2):
                if p == q: continue
                for m1, m2, sg in ((1, 1, 1), (1, 1, -1), (2, 1, 1), (2, 1, -1), (1, 2, 1), (1, 2, -1)):
                    a = [m1 * x + sg * m2 * y for x, y in zip(a1, a2)]
                    r = one_unknown(a, m1 * c1 + sg * m2 * c2, known)
                    if r and r[0] not in known:
                        k2 = dict(known); k2[r[0]] = r[1]; k2 = closure(rows, k2)
                        key = frozenset(k2)
                        if key not in seen: seen.add(key); nxt.append(k2)
        frontier = nxt
    return None

def main():
    rows_out, fails, sigs = [], [], Counter()
    for p in D["puzzles"]:
        n, band = len(p["items"]), p["band"]
        names = [(it["name"], it["plural"]) for it in p["items"]]
        ans = [it["weight"] for it in p["items"]]
        nitems, cmin, cmax, singles_req, brass_max, (wlo, whi) = RULES[band]
        errs = []
        try:
            parsed = [parse_scale(s["text"], names) for s in p["scales"]]
        except Exception as e:
            fails.append((p["num"], f"parse: {e}")); continue
        rows = [(a, c) for a, c, *_ in parsed]
        if n != nitems or len(rows) != nitems: errs.append("item/scale count")
        sol = solve_exact(rows, n)
        if sol is None: errs.append("not full rank")
        elif [int(x) if x.denominator == 1 else None for x in sol] != ans: errs.append(f"exact solution {sol} != answer")
        if not all(wlo <= w <= whi for w in ans) or len(set(ans)) != n: errs.append("weight range / distinct")
        bf = brute(rows, n)
        if bf != [tuple(ans)]: errs.append(f"brute force found {len(bf)} solutions")
        singles = sum(1 for a, c in rows if sum(1 for x in a if x) == 1)
        if singles != singles_req: errs.append(f"one-kind scales {singles}")
        mc = min_combines(rows, n)
        if mc is None or not (cmin <= mc <= cmax): errs.append(f"combines {mc}")
        for a, c, L, R, Lb, Rb in parsed:
            if Lb and Rb: errs.append("brass on both pans")
            if max(Lb, Rb) > brass_max or sum(L) > 6 or sum(R) > 6: errs.append("pan limits")
        # walk-through
        found = {}
        for t in p["steps"]:
            m = re.search(r"it comes down to (\d+) ([a-z' -]+) = (\d+) oz, so an? ([a-z' -]+) weighs (\d+) oz\.$", t)
            if not m: errs.append("step text: " + t); continue
            k, word, c, sg, w = int(m[1]), m[2], int(m[3]), m[4], int(m[5])
            idx = [i for i, (s, pl) in enumerate(names) if s == sg]
            if len(idx) != 1 or word != (names[idx[0]][0] if k == 1 else names[idx[0]][1]): errs.append("step noun"); continue
            i = idx[0]
            if k * ans[i] != c or w != ans[i]: errs.append("step arithmetic")
            if i in found: errs.append("item found twice")
            found[i] = w
            for sc in re.findall(r"Scale (\d+)", t):
                if not 1 <= int(sc) <= n: errs.append("step scale number")
        if len(found) != n: errs.append("walk-through incomplete")
        for sc in re.findall(r"Scale (\d+)", p["hint"]):
            if not 1 <= int(sc) <= n: errs.append("hint scale number")
        blob = " ".join([p["hint"], p["setting"]] + p["steps"] + [s["text"] for s in p["scales"]]).lower()
        for wd in BANNED:
            if re.search(r"\b" + wd + r"\b", blob): errs.append("banned word " + wd)
        sig = tuple(sorted((tuple(a), c) for a, c in rows)) + (tuple(sorted(ans)),)
        sigs[sig] += 1
        if errs: fails.append((p["num"], "; ".join(errs)))
        rows_out.append((p["num"], band, n, singles, mc, len(bf), "PASS" if not errs else "FAIL"))
    dups = sum(v - 1 for v in sigs.values() if v > 1)
    if dups: fails.append((0, f"{dups} duplicate puzzles"))
    by = {}
    for r in rows_out:
        b = by.setdefault(r[1], {"n": 0, "items": set(), "comb": Counter(), "pass": 0})
        b["n"] += 1; b["items"].add(r[2]); b["comb"][r[4]] += 1; b["pass"] += r[6] == "PASS"
    md = ["# Verification: The Scales of Frostwood", "",
          f"Independent verifier `src/verify.py` (does not import the generator). Seed {D['seed']}, PYTHONHASHSEED=0.", "",
          "For every puzzle the scales are parsed back from the printed English text, then: exact fraction",
          "Gauss-Jordan solve (full rank, so exactly one solution over all numbers, equal to the printed answer);",
          "brute force over every whole weight 1–30 oz for every item (exactly one fit); a breadth-first",
          "search for the fewest combine moves (two scales added or taken away, either may be doubled) with",
          "peeling (one unknown kind left on a scale) always allowed; band rules; walk-through arithmetic;",
          "hint scale numbers; pan and brass limits; duplicates; banned-word scan.", "",
          f"**Result: {sum(1 for r in rows_out if r[6] == 'PASS')} of {len(D['puzzles'])} puzzles pass. Failures: {len(fails)}. Duplicates: {dups}.**", "",
          "| Band | Puzzles | Items (= scales) | Fewest combine moves | Pass |", "|---|---|---|---|---|"]
    for bd, b in by.items():
        md.append(f"| {bd} | {b['n']} | {', '.join(map(str, sorted(b['items'])))} | " + ", ".join(f"{k}: {v}" for k, v in sorted(b['comb'].items())) + f" | {b['pass']}/{b['n']} |")
    md += ["", "| No. | Band | Items | One-kind scales at start | Fewest combines | Brute-force fits (1–30 oz) | Result |", "|---|---|---|---|---|---|---|"]
    md += [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} |" for r in rows_out]
    if fails:
        md += ["", "## Failures", ""] + [f"- {a}: {b}" for a, b in fails]
    open(os.path.join(ROOT, "verification.md"), "w").write("\n".join(md) + "\n")
    print(md[11]); print("\n".join(md[13:18]))
    for f in fails[:20]: print("FAIL", f)
    if fails: sys.exit(1)

if __name__ == "__main__":
    main()
