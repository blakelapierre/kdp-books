"""Suguru generator: split the grid into random polyomino regions (sizes 2-5, mostly 3-5), fill it with
a random valid solution by backtracking, then dig out clues. Speed-ups added when finishing the book: a SAT solvability check before the
backtracking fill, and a node budget on the fill (see FILL_BUDGET). Clues are removed in random order while the
SAT solver still finds exactly one solution; then clues are added back until the puzzle fits the band's
logic grade. Deterministic for a given (band, seed)."""
import random
from suguru import sat_solutions, grade, DIRS4, DIRS8, neighbours, regions_of
from satutil import CNF
from pysat.solvers import Cadical153

BANDS = {
    # n, count
    "Easy":   dict(n=6, count=40),
    "Medium": dict(n=7, count=40),
    "Hard":   dict(n=8, count=40),
    "Expert": dict(n=9, count=40),
}


class UniqueChecker:
    """Fast uniqueness test for clue sets of one partition + target solution.
    One CaDiCaL solver holds the Suguru rules plus a blocking clause that forbids the target solution.
    With the clue cells assumed to equal the target, UNSAT means no other solution exists (unique)."""
    def __init__(s, p):
        n = p["n"]; regs = regions_of(p); nb = neighbours(n); sol = p["sol"]
        size = {cell: len(cells) for cells in regs.values() for cell in cells}
        f = CNF()
        for r in range(n):
            for c in range(n):
                f.eq([f.v(r, c, d) for d in range(1, size[(r, c)] + 1)], 1)
        for cells in regs.values():
            for d in range(1, len(cells) + 1):
                f.eq([f.v(r, c, d) for r, c in cells], 1)
        for (r, c), ns in nb.items():
            for (a, b) in ns:
                if (a, b) > (r, c):
                    for d in range(1, min(size[(r, c)], size[(a, b)]) + 1):
                        f.add([-f.v(r, c, d), -f.v(a, b, d)])
        f.add([-f.v(r, c, sol[r][c]) for r in range(n) for c in range(n)])
        s.f = f; s.S = Cadical153(bootstrap_with=f.cls); s.sol = sol

    def unique(s, given):
        n = len(given)
        asm = [s.f.v(r, c, given[r][c]) for r in range(n) for c in range(n) if given[r][c]]
        return not s.S.solve(assumptions=asm)

    def close(s): s.S.delete()


def partition(n, rnd):
    """Random polyomino regions, each of size 2..5 (restart if a leftover single cell cannot be absorbed)."""
    for _ in range(500):
        regs = _partition_once(n, rnd)
        if regs is not None: return regs
    raise RuntimeError("partition failed")


def _partition_once(n, rnd):
    free = {(r, c) for r in range(n) for c in range(n)}
    regs = []
    while free:
        start = rnd.choice(sorted(free)); free.remove(start)
        reg = [start]
        target = rnd.choices([2, 3, 4, 5], weights=[2, 4, 5, 4])[0]
        while len(reg) < target:
            fr = sorted({(r + dr, c + dc) for r, c in reg for dr, dc in DIRS4} & free)
            if not fr: break
            q = rnd.choice(fr); free.remove(q); reg.append(q)
        regs.append(reg)
    changed = True
    while changed:
        changed = False
        for reg in list(regs):
            if len(reg) == 1:
                (r, c) = reg[0]
                opts = [o for o in regs if o is not reg and len(o) < 5 and any((r + dr, c + dc) in o for dr, dc in DIRS4)]
                if opts:
                    rnd.choice(opts).append((r, c)); regs.remove(reg); changed = True
    for reg in list(regs):
        if len(reg) == 1:
            (r, c) = reg[0]
            opts = [o for o in regs if o is not reg and any((r + dr, c + dc) in o for dr, dc in DIRS4)]
            rnd.shuffle(opts)
            done = False
            for o in opts:
                if try_split(o + [(r, c)], regs, o, rnd):
                    regs.remove(reg); done = True; break
            if not done: return None
    assert all(2 <= len(o) <= 5 for o in regs), [len(o) for o in regs]
    return regs


def connected(cells):
    cells = set(cells)
    if not cells: return False
    s0 = next(iter(cells)); seen = {s0}; st = [s0]
    while st:
        r, c = st.pop()
        for dr, dc in DIRS4:
            q = (r + dr, c + dc)
            if q in cells and q not in seen: seen.add(q); st.append(q)
    return len(seen) == len(cells)


def try_split(cells6, regs, o, rnd):
    """Split a 6-cell region (a size-5 region plus an adjacent single) into two connected pieces of 2..4."""
    cells = set(cells6)
    seeds = sorted(cells); rnd.shuffle(seeds)
    for seed in seeds:
        for size in (3, 2, 4):
            part = {seed}
            while len(part) < size:
                fr = sorted({(r + dr, c + dc) for r, c in part for dr, dc in DIRS4} & (cells - part))
                if not fr: break
                part.add(rnd.choice(fr))
            rest = cells - part
            if len(part) == size and connected(rest) and 2 <= len(rest) <= 4:
                regs.remove(o); regs.append(sorted(part)); regs.append(sorted(rest)); return True
    return False


FILL_BUDGET = 20000    # backtracking nodes per attempt before this filling is abandoned
NODE_CAP = 150000      # backtracking nodes per seed before the seed is given up


def fill(n, regs, rnd, budget=None, nodes=None):
    regid = {}; size = {}
    for i, cells in enumerate(regs):
        for q in cells: regid[q] = i; size[i] = len(cells)
    val = {}; used = {i: set() for i in range(len(regs))}
    nb = {(r, c): [(r + dr, c + dc) for dr, dc in DIRS8 if 0 <= r + dr < n and 0 <= c + dc < n] for r in range(n) for c in range(n)}
    order = [(r, c) for r in range(n) for c in range(n)]
    used_nodes = [0]

    def ok(q, d):
        if d in used[regid[q]]: return False
        return all(val.get(x) != d for x in nb[q])

    def rec(todo):
        if not todo: return True
        used_nodes[0] += 1
        if budget is not None and used_nodes[0] > budget: raise OverflowError
        # MRV: the unfilled cell with the fewest options
        best = None
        for q in todo:
            opts = [d for d in range(1, size[regid[q]] + 1) if ok(q, d)]
            if best is None or len(opts) < len(best[1]): best = (q, opts)
            if len(opts) <= 1: break
        q, opts = best
        if not opts: return False
        rest = [x for x in todo if x != q]
        rnd.shuffle(opts)
        for d in opts:
            val[q] = d; used[regid[q]].add(d)
            if rec(rest): return True
            del val[q]; used[regid[q]].discard(d)
        return False

    try:
        if not rec(order): return None
    except OverflowError:
        if nodes is not None: nodes[0] += used_nodes[0]
        return None
    if nodes is not None: nodes[0] += used_nodes[0]
    return [[val[(r, c)] for c in range(n)] for r in range(n)]


def fits(band, g, clues, cells):
    if g is None: return False
    frac = clues / cells
    if band == "Easy": return g["tier"] == 1 and frac >= 0.36
    if band == "Medium": return g["tier"] == 2 and g["t2"] >= 2 and g["trials"] == 0
    if band == "Hard": return g["tier"] == 2 and g["t2"] >= 6 and g["trials"] == 0
    if band == "Expert": return (g["tier"] == 2 and g["t2"] >= 12) or (g["tier"] == 3 and 1 <= g["trials"] <= 4)
    if band == "Example": return g["tier"] == 1
    return False


def make(arg):
    band, seed = arg
    n = 5 if band == "Example" else BANDS[band]["n"]
    rnd = random.Random(seed * 7919 + n)
    regs = sol = None
    nodes = [0]
    for att in range(400):   # random partitions are often unsolvable: redraw until one has a solution
        regs = partition(n, rnd)
        reg0 = [[0] * n for _ in range(n)]
        for i, cells in enumerate(regs):
            for r, c in cells: reg0[r][c] = i
        # cheap SAT check first: most random partitions have no valid filling at all, and proving that
        # by backtracking is slow on the larger grids
        if not sat_solutions(dict(n=n, reg=reg0, given=[[0] * n for _ in range(n)]), 1):
            continue
        sol = fill(n, regs, rnd, budget=FILL_BUDGET, nodes=nodes)
        if sol is not None: break
        if nodes[0] > NODE_CAP: break
    if sol is None: return None
    reg = [[0] * n for _ in range(n)]
    for i, cells in enumerate(regs):
        for r, c in cells: reg[r][c] = i
    given = [row[:] for row in sol]
    p = dict(n=n, reg=reg, given=given, sol=sol)
    cells = [(r, c) for r in range(n) for c in range(n)]
    rnd.shuffle(cells)
    removed = []
    uc = UniqueChecker(p)
    for (r, c) in cells:
        v = given[r][c]; given[r][c] = 0
        if not uc.unique(given):
            given[r][c] = v
        else:
            removed.append((r, c, v))
    uc.close()
    g = grade(p)
    # add clues back (last removed first) until the band fits
    while not fits(band, g, sum(1 for row in given for v in row if v), n * n) and removed:
        r, c, v = removed.pop(); given[r][c] = v
        g = grade(p)
    if not fits(band, g, sum(1 for row in given for v in row if v), n * n): return None
    sizes = sorted(len(x) for x in regs)
    return dict(band=band, seed=seed, n=n, reg=reg, given=[row[:] for row in given], sol=sol, grade=g,
                clues=sum(1 for row in given for v in row if v), rsizes=sizes)
