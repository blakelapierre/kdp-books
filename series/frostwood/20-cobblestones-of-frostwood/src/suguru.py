"""Suguru (Tectonic / Number Blocks) rules, the SAT uniqueness checker and the human-style deductive
solver used to grade puzzles.

Rules: the grid is split into orthogonally connected regions of 1 to 5 cells. A region of N cells holds
each of the digits 1..N exactly once. No two cells that touch (side by side OR corner to corner, the
8-neighbourhood) hold the same digit.

A puzzle is a dict with: n, reg (n rows of region ids), given (n rows, 0 = empty), sol (n rows).

Deduction techniques (graded by the highest tier needed):
  T1  naked single (an empty cell with one candidate left), hidden single (a digit that fits in only one
      cell of its region), region completion (all but one cell of a region filled -> the last cell gets
      the missing digit; a special case of the hidden single)
  T2  pointing / locked candidates: if every cell of region R that can still hold digit d is a neighbour
      (8-neighbourhood) of an empty cell c outside R, then c cannot hold d
      pairs in a region: naked pair (two cells of a region whose candidates are the same two digits ->
      those digits leave the region's other cells); hidden pair (two digits of a region that fit in only
      the same two cells -> the other candidates leave those two cells)
  T3  one-step trial: put a candidate digit in a cell, follow T1+T2 to the end; if that breaks a rule,
      the digit is ruled out (a what-if step)
"""
from satutil import CNF

DIRS8 = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]
DIRS4 = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def regions_of(p):
    regs = {}
    for r in range(p["n"]):
        for c in range(p["n"]):
            regs.setdefault(p["reg"][r][c], []).append((r, c))
    return regs


def neighbours(n):
    nb = {}
    for r in range(n):
        for c in range(n):
            nb[(r, c)] = [(r + dr, c + dc) for dr, dc in DIRS8 if 0 <= r + dr < n and 0 <= c + dc < n]
    return nb


def check_partition(p):
    n = p["n"]; regs = regions_of(p)
    assert len(p["reg"]) == n and all(len(row) == n for row in p["reg"])
    for rid, cells in regs.items():
        assert 1 <= len(cells) <= 5, (rid, len(cells))
        seen = {cells[0]}; st = [cells[0]]
        while st:
            r, c = st.pop()
            for dr, dc in DIRS4:
                q = (r + dr, c + dc)
                if q in cells and q not in seen: seen.add(q); st.append(q)
        assert len(seen) == len(cells), ("region not connected", rid)
    return regs


def check_solution(p):
    """The stored solution obeys every rule and keeps every given."""
    n = p["n"]; regs = check_partition(p); sol = p["sol"]; nb = neighbours(n)
    for cells in regs.values():
        assert sorted(sol[r][c] for r, c in cells) == list(range(1, len(cells) + 1)), cells
    for (r, c), ns in nb.items():
        for (a, b) in ns:
            assert sol[r][c] != sol[a][b], ((r, c), (a, b))
    for r in range(n):
        for c in range(n):
            assert p["given"][r][c] in (0, sol[r][c])
    return True


# ------------------------------------------------------------------------------------ SAT
def sat_solutions(p, limit=2):
    """All solutions (up to limit) as grids, found by CaDiCaL. Variables x(r,c,d)."""
    n = p["n"]; regs = regions_of(p); nb = neighbours(n)
    size = {cell: len(cells) for cells in regs.values() for cell in cells}
    f = CNF()
    keys = [(r, c, d) for r in range(n) for c in range(n) for d in range(1, size[(r, c)] + 1)]
    for r in range(n):
        for c in range(n):
            f.eq([f.v(r, c, d) for d in range(1, size[(r, c)] + 1)], 1)
            if p["given"][r][c]: f.add([f.v(r, c, p["given"][r][c])])
    for cells in regs.values():
        for d in range(1, len(cells) + 1):
            f.eq([f.v(r, c, d) for r, c in cells], 1)
    for (r, c), ns in nb.items():
        for (a, b) in ns:
            if (a, b) > (r, c):
                for d in range(1, min(size[(r, c)], size[(a, b)]) + 1):
                    f.add([-f.v(r, c, d), -f.v(a, b, d)])
    out = []
    for s in f.solutions(keys, limit=limit):
        g = [[0] * n for _ in range(n)]
        for (r, c, d) in s: g[r][c] = d
        out.append(g)
    return out


# ------------------------------------------------------------------------------------ human solver
class Contradiction(Exception):
    pass


class State:
    def __init__(s, p):
        s.n = n = p["n"]; s.regs = regions_of(p)
        s.cellreg = {(r, c): p["reg"][r][c] for r in range(n) for c in range(n)}
        s.nb = neighbours(n)
        s.val = {(r, c): p["given"][r][c] for r in range(n) for c in range(n)}
        s.cand = {}
        for cell in s.val:
            N = len(s.regs[s.cellreg[cell]])
            s.cand[cell] = set(range(1, N + 1)) if not s.val[cell] else set()
        for cell, v in s.val.items():
            if v: s._propagate_placed(cell, v)
        s.log = []   # (technique, cell, digit)

    def copy(s):
        t = object.__new__(State)
        t.n, t.regs, t.cellreg, t.nb = s.n, s.regs, s.cellreg, s.nb
        t.val = dict(s.val); t.cand = {k: set(v) for k, v in s.cand.items()}; t.log = list(s.log)
        return t

    def _propagate_placed(s, cell, v):
        rid = s.cellreg[cell]
        for q in s.regs[rid]:
            if q != cell and not s.val[q]:
                s.cand[q].discard(v)
                if not s.cand[q]: raise Contradiction()
        for q in s.nb[cell]:
            if not s.val[q]:
                s.cand[q].discard(v)
                if not s.cand[q]: raise Contradiction()

    def place(s, cell, v, how):
        if v not in s.cand[cell]: raise Contradiction()
        s.val[cell] = v; s.cand[cell] = set(); s.log.append((how, cell, v))
        s._propagate_placed(cell, v)

    def elim(s, cell, d, how):
        if d in s.cand[cell]:
            s.cand[cell].discard(d); s.log.append((how, cell, -d))
            if not s.cand[cell]: raise Contradiction()
            return True
        return False

    def done(s): return all(s.val.values())

    # ---- tier 1
    def singles(s):
        changed = False
        for cell in s.val:
            if not s.val[cell] and len(s.cand[cell]) == 1:
                s.place(cell, next(iter(s.cand[cell])), "naked"); changed = True
        for rid, cells in s.regs.items():
            N = len(cells)
            for d in range(1, N + 1):
                if any(s.val[q] == d for q in cells): continue
                spots = [q for q in cells if not s.val[q] and d in s.cand[q]]
                if not spots: raise Contradiction()
                if len(spots) == 1:
                    empty = sum(1 for q in cells if not s.val[q])
                    s.place(spots[0], d, "complete" if empty == 1 else "hidden"); changed = True
        return changed

    # ---- tier 2
    def pointing(s):
        changed = False
        for rid, cells in s.regs.items():
            N = len(cells)
            for d in range(1, N + 1):
                if any(s.val[q] == d for q in cells): continue
                spots = [q for q in cells if not s.val[q] and d in s.cand[q]]
                if not spots: continue
                common = None
                for q in spots:
                    ns = set(s.nb[q]); common = ns if common is None else common & ns
                for c in sorted(common or ()):
                    if s.cellreg[c] != rid and not s.val[c] and d in s.cand[c]:
                        if s.elim(c, d, "pointing"): changed = True
        return changed

    def pairs(s):
        changed = False
        for rid, cells in s.regs.items():
            N = len(cells)
            empt = [q for q in cells if not s.val[q]]
            # naked pair
            for i in range(len(empt)):
                for j in range(i + 1, len(empt)):
                    a, b = empt[i], empt[j]
                    u = s.cand[a] | s.cand[b]
                    if len(u) == 2 and len(s.cand[a]) == 2 and len(s.cand[b]) == 2:
                        for q in empt:
                            if q not in (a, b):
                                for d in sorted(u):
                                    if s.elim(q, d, "npair"): changed = True
            # hidden pair
            left = [d for d in range(1, N + 1) if not any(s.val[q] == d for q in cells)]
            where = {d: {q for q in empt if d in s.cand[q]} for d in left}
            for i in range(len(left)):
                for j in range(i + 1, len(left)):
                    d1, d2 = left[i], left[j]
                    u = where[d1] | where[d2]
                    if len(u) == 2 and len(where[d1]) == 2 and len(where[d2]) == 2:
                        for q in u:
                            for d in sorted(s.cand[q] - {d1, d2}):
                                if s.elim(q, d, "hpair"): changed = True
        return changed


def solve_logic(p, tier=3, stats=None):
    """Run the human solver up to the given tier. Returns (solved, state)."""
    st = State(p)
    try:
        while not st.done():
            if st.singles(): continue
            if tier >= 2 and (st.pointing() or st.pairs()): continue
            if tier >= 3 and trial(st): continue
            break
    except Contradiction:
        return False, st
    return st.done(), st


def trial(st):
    """One-step what-if: for each empty cell and candidate, assume it and run tier 1+2. If that
    contradicts, the candidate is ruled out."""
    cells = sorted((c for c in st.val if not st.val[c]), key=lambda c: (len(st.cand[c]), c))
    for cell in cells:
        for d in sorted(st.cand[cell]):
            t = st.copy()
            bad = False
            try:
                t.place(cell, d, "assume")
                while not t.done():
                    if t.singles(): continue
                    if t.pointing() or t.pairs(): continue
                    break
            except Contradiction:
                bad = True
            if bad:
                st.elim(cell, d, "trial"); return True
    return False


def grade(p):
    """Grade dict: tier (1, 2, 3 or None if not solved by tier 3), step counts by technique."""
    for tier in (1, 2, 3):
        ok, st = solve_logic(p, tier)
        if ok:
            cnt = {}
            for how, _, _ in st.log: cnt[how] = cnt.get(how, 0) + 1
            return dict(tier=tier, naked=cnt.get("naked", 0), hidden=cnt.get("hidden", 0), complete=cnt.get("complete", 0),
                        pointing=cnt.get("pointing", 0), npair=cnt.get("npair", 0), hpair=cnt.get("hpair", 0),
                        trial=cnt.get("trial", 0), steps=len(st.log), t2=cnt.get("pointing", 0) + cnt.get("npair", 0) + cnt.get("hpair", 0),
                        trials=cnt.get("trial", 0))
    return None
