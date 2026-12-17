"""Lantern Walks (Masyu): the step-by-step logic solver used by the generator to grade puzzles.

A puzzle: n x n grid of squares, some holding lanterns (pearls): "w" = white (glowing) lantern,
"b" = black (iron) lantern. Draw one closed walk through the centres of the squares, moving
up/down/left/right, that never crosses or touches itself and passes through every lantern:
  - white: the walk goes straight through it and turns in at least one of the two squares next to it
    along the walk;
  - black: the walk turns on it and goes straight through the next square on both sides.

Edges: ("h", r, c) joins (r,c)-(r,c+1); ("v", r, c) joins (r,c)-(r+1,c). State: -1 unknown, 0 cross, 1 line.

Logic tiers:
  T1 local rules: square degree (0 or 2), lantern patterns (every edge that is the same in all of a
     lantern's still-possible patterns is set), and "the walk is closed through every lantern, so
     everything else is empty".
  T2 + no early loop: never join the two ends of one path if that would close a small loop leaving
     lanterns or other path pieces outside it.
  T3 + what-if: try one edge, follow T2 to a contradiction, take the other choice (counted).
"""
TIERS = {1: "square degree + lantern patterns + finished-walk rule", 2: "T1 + no early loop", 3: "T2 + what-if steps"}
DIRS = ((0, 1), (1, 0), (0, -1), (-1, 0))   # R D L U


class Contradiction(Exception):
    pass


class Board:
    def __init__(s, n, pearls):
        s.n = n
        s.pearls = [tuple(p) for p in pearls]
        s.eid = {}; s.ends = []
        for r in range(n):
            for c in range(n - 1):
                s.eid[("h", r, c)] = len(s.ends); s.ends.append(((r, c), (r, c + 1)))
        for r in range(n - 1):
            for c in range(n):
                s.eid[("v", r, c)] = len(s.ends); s.ends.append(((r, c), (r + 1, c)))
        s.E = len(s.ends)
        # cell -> edge id in each direction (None at border)
        s.ce = {}
        for r in range(n):
            for c in range(n):
                s.ce[(r, c)] = [s.edge(r, c, d) for d in range(4)]
        s.cells = [(r, c) for r in range(n) for c in range(n)]
        s.pats = [s.patterns(p) for p in s.pearls]
        s.pcell = {(r, c) for r, c, _ in s.pearls}

    def edge(s, r, c, d):
        n = s.n; dr, dc = DIRS[d]; rr, cc = r + dr, c + dc
        if not (0 <= rr < n and 0 <= cc < n): return None
        if d == 0: return s.eid[("h", r, c)]
        if d == 2: return s.eid[("h", r, c - 1)]
        if d == 1: return s.eid[("v", r, c)]
        return s.eid[("v", r - 1, c)]

    def patterns(s, p):
        """All local patterns of one lantern, each a dict edge -> 0/1 (partial assignment)."""
        r, c, kind = p; out = []
        E = lambda rr, cc, d: s.edge(rr, cc, d) if (0 <= rr < s.n and 0 <= cc < s.n) else None
        if kind == "b":
            for d1 in range(4):
                for d2 in ((d1 + 1) % 4,):
                    a = {}; ok = True
                    for d in (d1, d2):
                        dr, dc = DIRS[d]
                        e1 = E(r, c, d); e2 = E(r + dr, c + dc, d)
                        if e1 is None or e2 is None: ok = False; break
                        a[e1] = 1; a[e2] = 1
                    if not ok: continue
                    for d in range(4):
                        if d not in (d1, d2):
                            e = E(r, c, d)
                            if e is not None: a[e] = 0
                    out.append(a)
        else:
            for d in (0, 1):            # 0: left-right, 1: up-down
                da, db = d, d + 2
                ea, eb = E(r, c, da), E(r, c, db)
                if ea is None or eb is None: continue
                base = {ea: 1, eb: 1}
                for x in (d + 1) % 4, (d + 3) % 4:
                    e = E(r, c, x)
                    if e is not None: base[e] = 0
                # at least one neighbour along the walk turns: its far straight edge is empty
                for dd in (da, db):
                    dr, dc = DIRS[dd]; far = E(r + dr, c + dc, dd)
                    a = dict(base)
                    if far is not None: a[far] = 0
                    out.append(a)
        return out


def comps(B, st):
    """Union-find over line edges: returns (root per cell, degree per cell)."""
    par = {x: x for x in B.cells}
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    deg = {x: 0 for x in B.cells}
    for e in range(B.E):
        if st[e] == 1:
            a, b = B.ends[e]; deg[a] += 1; deg[b] += 1
            ra, rb = f(a), f(b)
            if ra != rb: par[ra] = rb
    return f, deg


class Solver:
    def __init__(s, B, tier):
        s.B = B; s.tier = tier; s.t1 = 0; s.t2 = 0; s.whatif = 0

    def setv(s, st, e, v, kind):
        if st[e] == v: return False
        if st[e] != -1: raise Contradiction()
        st[e] = v
        if kind == 1: s.t1 += 1
        else: s.t2 += 1
        return True

    def sweep_local(s, st):
        B = s.B; ch = False
        for cell in B.cells:
            es = [e for e in B.ce[cell] if e is not None]
            L = sum(1 for e in es if st[e] == 1); U = [e for e in es if st[e] == -1]
            if L > 2: raise Contradiction()
            if L == 2:
                for e in U: ch |= s.setv(st, e, 0, 1)
            elif L == 1:
                if not U: raise Contradiction()
                if len(U) == 1: ch |= s.setv(st, U[0], 1, 1)
            else:
                if cell in B.pcell:
                    if len(U) < 2: raise Contradiction()
                    if len(U) == 2:
                        for e in U: ch |= s.setv(st, e, 1, 1)
                elif len(U) == 1: ch |= s.setv(st, U[0], 0, 1)
        for pats in B.pats:
            ok = [a for a in pats if all(st[e] == -1 or st[e] == v for e, v in a.items())]
            if not ok: raise Contradiction()
            common = dict(ok[0])
            for a in ok[1:]:
                for e in list(common):
                    if a.get(e) != common[e]: del common[e]
            for e, v in common.items():
                if st[e] == -1: ch |= s.setv(st, e, v, 1)
        return ch

    def loop_check(s, st, use_t2):
        """Detect closed loops; finished-walk rule (T1); no-early-loop rule (T2)."""
        B = s.B; f, deg = comps(B, st); ch = False
        total = sum(1 for e in range(B.E) if st[e] == 1)
        if total == 0: return False
        # component sizes (edges) and whether closed
        csize = {}; open_ = set()
        for e in range(B.E):
            if st[e] == 1:
                r = f(B.ends[e][0]); csize[r] = csize.get(r, 0) + 1
        for x in B.cells:
            if deg[x] == 1: open_.add(f(x))
        closed = [r for r in csize if r not in open_]
        if closed:
            r = closed[0]
            if len(csize) > 1 or any(f((pr, pc)) != r or deg[(pr, pc)] == 0 for pr, pc, _ in B.pearls):
                raise Contradiction()
            for e in range(B.E):
                if st[e] == -1: ch |= s.setv(st, e, 0, 1)
            return ch
        if use_t2:
            for e in range(B.E):
                if st[e] != -1: continue
                a, b = B.ends[e]
                if deg[a] == 1 and deg[b] == 1 and f(a) == f(b):
                    r = f(a)
                    full = len(csize) == 1 and all(deg[(pr, pc)] > 0 and f((pr, pc)) == r for pr, pc, _ in B.pearls)
                    if not full: ch |= s.setv(st, e, 0, 2)
        return ch

    def propagate(s, st, tier):
        while True:
            ch = s.sweep_local(st)
            ch |= s.loop_check(st, tier >= 2)
            if not ch: return

    def solve(s, st, cap):
        s.propagate(st, s.tier)
        while s.tier >= 3 and -1 in st:
            found = False
            for e in range(s.B.E):
                if st[e] != -1: continue
                for v in (1, 0):
                    t = list(st); t[e] = v
                    sub = Solver(s.B, 2)
                    try:
                        sub.propagate(t, 2)
                    except Contradiction:
                        s.whatif += 1
                        if s.whatif > cap: return st
                        s.setv(st, e, 1 - v, 2)
                        s.propagate(st, s.tier)
                        found = True
                        break
                if found: break
            if not found: break
        return st


def solve(p, tier, cap=99, return_state=False):
    B = Board(p["n"], p["pearls"]); S = Solver(B, tier)
    st = [-1] * B.E
    try:
        st = S.solve(st, cap)
        ok = -1 not in st and valid(B, st)
    except Contradiction:
        ok = False
    if return_state:
        return ok, dict(t1=S.t1, t2=S.t2, whatif=S.whatif), to_sol(B, st) if ok else None
    return ok


def need_tier(p, cap=99):
    for t in (1, 2, 3):
        if solve(p, t, cap): return t
    return None


def valid(B, st):
    f, deg = comps(B, st)
    if any(d not in (0, 2) for d in deg.values()): return False
    roots = {f(x) for x in B.cells if deg[x] == 2}
    if len(roots) != 1: return False
    for pats in B.pats:
        if not any(all(st[e] == v for e, v in a.items()) for a in pats): return False
    return all(deg[(r, c)] == 2 for r, c, _ in B.pearls)


def to_sol(B, st):
    n = B.n
    return dict(h=[[st[B.eid[("h", r, c)]] for c in range(n - 1)] for r in range(n)],
                v=[[st[B.eid[("v", r, c)]] for c in range(n)] for r in range(n - 1)])


def from_sol(B, sol):
    st = [0] * B.E
    for r in range(B.n):
        for c in range(B.n - 1): st[B.eid[("h", r, c)]] = sol["h"][r][c]
    for r in range(B.n - 1):
        for c in range(B.n): st[B.eid[("v", r, c)]] = sol["v"][r][c]
    return st


def check(p):
    """The stored solution is one closed walk that obeys every lantern."""
    B = Board(p["n"], p["pearls"]); assert valid(B, from_sol(B, p["sol"])), p.get("num")
