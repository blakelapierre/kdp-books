"""Hitori generator: fill a random Latin square, frost a random maximal set of squares (never side by
side, clear squares always joined, and no clear square left that could also be frosted), then give
each frosted square the number of a clear square in its row or column. If SAT finds a second
solution, re-number frosted squares where the two solutions differ (a few rounds), else start over.
Keep only puzzles solvable at the band's logic tier that fail one tier lower (where the band says so),
whose what-if count is in range, and that SAT finds exactly one solution for."""
import random
from hitori import solve, sat_solutions, check_solution, check_puzzle

BANDS = {
    # n, logic tier needed, must fail at tier, what-if range, count
    "Easy":   dict(n=6,  tier=2, fail=None, trials=(0, 0),  count=40),
    "Medium": dict(n=8,  tier=3, fail=2,    trials=(1, 2),  count=40),
    "Hard":   dict(n=10, tier=3, fail=2,    trials=(3, 6),  count=40),
    "Expert": dict(n=12, tier=3, fail=2,    trials=(7, 25), count=40),
}


def latin(n, rnd):
    base = [[(r + c) % n + 1 for c in range(n)] for r in range(n)]
    rows = list(range(n)); cols = list(range(n)); sym = list(range(1, n + 1))
    rnd.shuffle(rows); rnd.shuffle(cols); rnd.shuffle(sym)
    g = [[sym[base[rows[r]][cols[c]] - 1] for c in range(n)] for r in range(n)]
    # a few random intercalate-free shuffles: swap symbols along random 2-cycles to break the cyclic look
    for _ in range(n * n * 4):
        r1, r2 = rnd.sample(range(n), 2)
        # cycle swap between rows r1 and r2 starting at a random column
        c = rnd.randrange(n); start = g[r1][c]; cols_done = []
        while True:
            cols_done.append(c)
            v = g[r2][c]
            if v == start: break
            c = g[r1].index(v)
        for c in cols_done: g[r1][c], g[r2][c] = g[r2][c], g[r1][c]
    return g


def joined(n, sh):
    clear = [(r, c) for r in range(n) for c in range(n) if not sh[r][c]]
    seen = {clear[0]}; todo = [clear[0]]
    while todo:
        r, c = todo.pop()
        for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= y < n and 0 <= x < n and not sh[y][x] and (y, x) not in seen: seen.add((y, x)); todo.append((y, x))
    return len(seen) == len(clear)


def can_frost(n, sh, r, c):
    if sh[r][c]: return False
    for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if 0 <= y < n and 0 <= x < n and sh[y][x]: return False
    sh[r][c] = 1; ok = joined(n, sh); sh[r][c] = 0
    return ok


def frost_pattern(n, rnd):
    sh = [[0] * n for _ in range(n)]
    cells = [(r, c) for r in range(n) for c in range(n)]
    while True:
        rnd.shuffle(cells); did = False
        for r, c in cells:
            if can_frost(n, sh, r, c): sh[r][c] = 1; did = True
        if not did: return sh


def number(n, L, sh, r, c, rnd):
    opts = [L[r][x] for x in range(n) if x != c and not sh[r][x]] + [L[y][c] for y in range(n) if y != r and not sh[y][c]]
    return rnd.choice(opts)


def trials_needed(p):
    """0 if the basic and pair rules finish it, the what-if count if one-step trials do, None otherwise."""
    if solve(p, 2): return 0
    ok, st = solve(p, 3, return_state=True)
    return st.stats.get("trial", 0) if ok else None


ATTEMPTS = 4
REPAIRS = 12
SWEEPS = 3


def options(n, L, sh, r, c):
    return sorted(set([L[r][x] for x in range(n) if x != c and not sh[r][x]] + [L[y][c] for y in range(n) if y != r and not sh[y][c]]))


def make(args):
    band, seed = args
    B = BANDS[band]; n = B["n"]; lo, hi = B["trials"]; rnd = random.Random(seed)
    for attempt in range(ATTEMPTS):
        L = latin(n, rnd); sh = frost_pattern(n, rnd)
        g = [row[:] for row in L]
        for r in range(n):
            for c in range(n):
                if sh[r][c]: g[r][c] = number(n, L, sh, r, c, rnd)
        p = dict(n=n, grid=g, sol=sh)
        unique = False
        for rep in range(REPAIRS):
            sols = sat_solutions(p, 2)
            if len(sols) == 1: unique = True; break
            other = sols[0] if sols[0] != sh else sols[1]
            diff = [(r, c) for r in range(n) for c in range(n) if sh[r][c] and not other[r][c]]
            if not diff: break
            r, c = rnd.choice(diff); g[r][c] = number(n, L, sh, r, c, rnd)
        if not unique: continue
        cur = trials_needed(p)
        # harden: re-number frosted squares one at a time (puzzle kept unique) until the what-if count reaches the band
        for sweep in range(SWEEPS):
            if cur is not None and cur >= lo: break
            cells = [(r, c) for r in range(n) for c in range(n) if sh[r][c]]; rnd.shuffle(cells)
            for r, c in cells:
                if cur is not None and cur >= lo: break
                old = g[r][c]
                for v in options(n, L, sh, r, c):
                    if v == old: continue
                    g[r][c] = v
                    if len(sat_solutions(p, 2)) == 1:
                        t = trials_needed(p)
                        if t is not None and (cur is None or t > cur) and t <= hi: cur = t; old = v; break
                    g[r][c] = old
        if cur is None or not lo <= cur <= hi: continue
        if sat_solutions(p, 2) != [sh]: continue
        try: check_puzzle(p); check_solution(p)
        except AssertionError: continue
        ok, st = solve(p, B["tier"], return_state=True)
        if not ok or st.solution != sh: continue
        if B["fail"] is not None and solve(p, B["fail"]): continue
        tr = st.stats.get("trial", 0)
        if not lo <= tr <= hi: continue
        s2 = st.stats
        p["grid"] = [row[:] for row in g]
        p.update(band=band, seed=seed, k=sum(map(sum, sh)),
                 grade=dict(tier=B["tier"], trials=tr, t2=s2.get("between-twins", 0) + s2.get("twin-pair", 0),
                            steps=sum(s2.values())))
        return p
    return None


if __name__ == "__main__":
    import sys, time
    band = sys.argv[1] if len(sys.argv) > 1 else "Easy"
    t = time.time(); ok = 0; n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    for s in range(n):
        r = make((band, s)); ok += bool(r)
        if r and ok == 1: print(r["grid"], r["grade"])
    print(band, ok, "/", n, "ok", round(time.time() - t, 1), "s")
