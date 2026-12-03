"""Hitori engine used by the generator: a step-by-step logic solver with three tiers, plus a SAT
uniqueness check (CaDiCaL via python-sat, with lazily added connectivity cuts).
Puzzle: dict(n, grid=[[v]], sol=[[0/1]]) where sol 1 = shaded (frosted) square.
Rules: no number appears twice in a row or column among the clear squares; frosted squares never
touch side by side; all clear squares join up into one area (side by side).
Tiers: T1 = basic rules (a number seen only once in its row and column stays clear; next to a
frosted square is clear; a clear square frosts its twins in that row and column; a square that would
cut the clear area in two stays clear); T2 = + pair rules (of two twins in a line at least one is
frosted, so a square between them stays clear, and with twins side by side every other twin in that
line is frosted); T3 = + one-step trial (what if?) with T2 inside."""
from satutil import CNF

U, W, S = 0, 1, 2   # undecided, white (clear), shaded (frosted)


class Contra(Exception): pass


class State:
    def __init__(s, p):
        s.n = n = p["n"]; s.g = p["grid"]
        s.st = [[U] * n for _ in range(n)]; s.stats = {}
        # lines: for each cell, the cells in its row and column with the same number
        s.twins = {}
        for r in range(n):
            for c in range(n):
                v = s.g[r][c]
                s.twins[(r, c)] = [(r, x) for x in range(n) if x != c and s.g[r][x] == v] + \
                                  [(y, c) for y in range(n) if y != r and s.g[y][c] == v]
        s.nb = {(r, c): [(y, x) for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)) if 0 <= y < n and 0 <= x < n]
                for r in range(n) for c in range(n)}
        # pairs of twins in a line (for T2)
        s.pairs = []
        for (r, c), tw in s.twins.items():
            for (y, x) in tw:
                if (y, x) > (r, c): s.pairs.append(((r, c), (y, x)))
    def copy(s):
        t = State.__new__(State); t.__dict__.update(s.__dict__); t.st = [row[:] for row in s.st]; t.stats = {}; return t
    def bump(s, k): s.stats[k] = s.stats.get(k, 0) + 1
    def set(s, x, v, rule):
        cur = s.st[x[0]][x[1]]
        if cur == v: return False
        if cur != U: raise Contra()
        s.st[x[0]][x[1]] = v; s.bump(rule); return True
    def solved(s): return all(v != U for row in s.st for v in row)
    def sol(s): return [[1 if v == S else 0 for v in row] for row in s.st]


def critical(s):
    """Undecided squares that must stay clear because frosting them would split the clear squares,
    found with one articulation-point pass over the not-frosted squares. Raises Contra when the
    clear squares are already split."""
    n = s.n; st = s.st
    nodes = [(r, c) for r in range(n) for c in range(n) if st[r][c] != S]
    whites = sum(1 for (r, c) in nodes if st[r][c] == W)
    if whites == 0: return []
    disc = {}; low = {}; wsub = {}; out = []
    t = 0; seen_whites = None
    for root in nodes:
        if root in disc: continue
        # iterative DFS
        disc[root] = low[root] = t; t += 1; wsub[root] = 1 if st[root[0]][root[1]] == W else 0
        stack = [(root, None, iter(s.nb[root]))]
        sep = {root: []}
        while stack:
            u, parent, it = stack[-1]
            adv = False
            for v in it:
                if st[v[0]][v[1]] == S: continue
                if v not in disc:
                    disc[v] = low[v] = t; t += 1; wsub[v] = 1 if st[v[0]][v[1]] == W else 0
                    sep[v] = []
                    stack.append((v, u, iter(s.nb[v]))); adv = True; break
                elif v != parent:
                    low[u] = min(low[u], disc[v])
            if adv: continue
            stack.pop()
            if parent is not None:
                low[parent] = min(low[parent], low[u]); wsub[parent] += wsub[u]
                if low[u] >= disc[parent]: sep[parent].append(wsub[u])
        comp_w = wsub[root]
        if comp_w:
            if seen_whites is not None: raise Contra()   # clear squares in two separate areas
            seen_whites = comp_w
            for u in sep:
                if st[u[0]][u[1]] != U: continue
                pieces = sep[u] if u == root else sep[u] + [comp_w - sum(sep[u])]
                if sum(1 for w in pieces if w > 0) >= 2: out.append(u)
    return out


def step_t1(s):
    ch = False; n = s.n; st = s.st
    for r in range(n):
        for c in range(n):
            x = (r, c); v = st[r][c]
            if v == S:
                for y in s.nb[x]: ch |= s.set(y, W, "beside-frost")
            elif v == W:
                for y in s.twins[x]: ch |= s.set(y, S, "twin")
            else:
                if all(st[y][z] == S for y, z in s.twins[x]): ch |= s.set(x, W, "only-one")
    for x in critical(s): ch |= s.set(x, W, "joined")
    return ch


def step_t2(s):
    ch = False; st = s.st
    for a, b in s.pairs:
        if st[a[0]][a[1]] != U or st[b[0]][b[1]] != U: continue
        common = set(s.nb[a]) & set(s.nb[b])
        for y in common: ch |= s.set(y, W, "between-twins")
        if b in s.nb[a]:   # side by side: one of them is clear, so every other twin in that line is frosted
            line = [y for y in s.twins[a] if y != b and (y[0] == a[0] == b[0] or y[1] == a[1] == b[1])]
            for y in line: ch |= s.set(y, S, "twin-pair")
    return ch


def propagate(s, tier):
    while True:
        if step_t1(s): continue
        if tier >= 2 and step_t2(s): continue
        return


def solve(p, tier, return_state=False, max_trials=999):
    s = State(p)
    try:
        propagate(s, min(tier, 2))
        if tier >= 3:
            while not s.solved():
                found = False
                n = s.n
                for r in range(n):
                    for c in range(n):
                        if s.st[r][c] != U: continue
                        for v, other in ((S, W), (W, S)):
                            t = s.copy(); t.st[r][c] = v
                            try: propagate(t, 2); bad = False
                            except Contra: bad = True
                            if bad:
                                s.set((r, c), other, "trial"); found = True; break
                        if found: break
                    if found: break
                if not found: break
                if s.stats.get("trial", 0) > max_trials: break
                propagate(s, 2)
    except Contra:
        return (False, s) if return_state else False
    ok = s.solved()
    if ok:
        try: check_solution(p, s.sol())
        except AssertionError: ok = False
        s.solution = s.sol()
    return (ok, s) if return_state else ok


def need_tier(p):
    for t in (1, 2, 3):
        if solve(p, t): return t
    return None


def check_puzzle(p):
    n = p["n"]
    assert 4 <= n <= 15 and len(p["grid"]) == n and all(len(r) == n for r in p["grid"])
    assert all(1 <= v <= n for r in p["grid"] for v in r)


def check_solution(p, sol=None):
    sol = sol if sol is not None else p["sol"]; n = p["n"]; g = p["grid"]
    for r in range(n):
        for c in range(n):
            if sol[r][c]:
                assert not (r + 1 < n and sol[r + 1][c]) and not (c + 1 < n and sol[r][c + 1]), "frosted squares touch"
    for r in range(n):
        vals = [g[r][c] for c in range(n) if not sol[r][c]]; assert len(vals) == len(set(vals)), "repeat in row"
    for c in range(n):
        vals = [g[r][c] for r in range(n) if not sol[r][c]]; assert len(vals) == len(set(vals)), "repeat in column"
    clear = [(r, c) for r in range(n) for c in range(n) if not sol[r][c]]
    seen = {clear[0]}; todo = [clear[0]]
    while todo:
        r, c = todo.pop()
        for y, x in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= y < n and 0 <= x < n and not sol[y][x] and (y, x) not in seen: seen.add((y, x)); todo.append((y, x))
    assert len(seen) == len(clear), "clear squares not joined"


def _components(n, sol):
    clear = {(r, c) for r in range(n) for c in range(n) if not sol[r][c]}
    comps = []
    while clear:
        x = clear.pop(); comp = {x}; todo = [x]
        while todo:
            r, c = todo.pop()
            for y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if y in clear: clear.discard(y); comp.add(y); todo.append(y)
        comps.append(comp)
    return comps


def sat_solutions(p, limit=2):
    """Up to `limit` solutions. Base CNF: no two frosted side by side, no two clear twins in a line.
    Connectivity is added lazily: when a model's clear squares fall apart, add a cut clause for each
    small piece C (some square on its border must be clear, or a square of C or a square elsewhere
    frosted) and solve again."""
    from pysat.solvers import Cadical153
    n = p["n"]; g = p["grid"]
    X = lambda r, c: r * n + c + 1      # true = frosted
    cls = []
    for r in range(n):
        for c in range(n):
            if r + 1 < n: cls.append([-X(r, c), -X(r + 1, c)])
            if c + 1 < n: cls.append([-X(r, c), -X(r, c + 1)])
            for x in range(c + 1, n):
                if g[r][x] == g[r][c]: cls.append([X(r, c), X(r, x)])
            for y in range(r + 1, n):
                if g[y][c] == g[r][c]: cls.append([X(r, c), X(y, c)])
    out = []
    with Cadical153(bootstrap_with=cls) as SS:
        while len(out) < limit and SS.solve():
            m = set(l for l in SS.get_model() if l > 0)
            sol = [[1 if X(r, c) in m else 0 for c in range(n)] for r in range(n)]
            comps = _components(n, sol)
            if len(comps) > 1:
                comps.sort(key=len)
                big = comps[-1]; w0 = next(iter(big))
                for C in comps[:-1]:
                    border = {y for (r, c) in C for y in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
                              if 0 <= y[0] < n and 0 <= y[1] < n and y not in C}
                    c0 = next(iter(C))
                    SS.add_clause([X(*c0), X(*w0)] + [-X(*b) for b in border])
                continue
            out.append(sol)
            SS.add_clause([-X(r, c) if sol[r][c] else X(r, c) for r in range(n) for c in range(n)])
    return out
