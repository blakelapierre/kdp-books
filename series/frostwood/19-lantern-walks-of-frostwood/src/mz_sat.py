"""Independent SAT model for Lantern Walks (Masyu), CaDiCaL via python-sat. Shares no solving code
with the generator's logic solver (masyu.py): every edge between neighbouring squares is a variable,
every square has 0 or 2 walk edges, the lantern rules are clauses, and "one single walk" is enforced
lazily: whenever the SAT model is made of several separate loops, a loop that misses a lantern is
forbidden (a clause saying not all of its edges), a loop that passes every lantern is recorded as a
solution on its own (then forbidden exactly), and the solver is asked again."""
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool


def sat_solutions(p, limit=2):
    n = p["n"]; pool = IDPool(); cls = []
    H = lambda r, c: pool.id(("h", r, c)) if 0 <= r < n and 0 <= c < n - 1 else None
    V = lambda r, c: pool.id(("v", r, c)) if 0 <= r < n - 1 and 0 <= c < n else None
    def E(r, c, d):            # edge leaving square (r, c) to the right, down, left, up
        if not (0 <= r < n and 0 <= c < n): return None
        return (H(r, c), V(r, c), H(r, c - 1), V(r - 1, c))[d]
    allv = [H(r, c) for r in range(n) for c in range(n - 1)] + [V(r, c) for r in range(n - 1) for c in range(n)]
    for r in range(n):
        for c in range(n):
            es = [E(r, c, d) for d in range(4) if E(r, c, d) is not None]
            cls += CardEnc.atmost(es, bound=2, vpool=pool, encoding=EncType.seqcounter).clauses
            for e in es:                                   # degree is never exactly 1
                cls.append([-e] + [x for x in es if x != e])
    for r, c, kind in p["pearls"]:
        es = [E(r, c, d) for d in range(4)]
        present = [e for e in es if e is not None]
        cls.append(present)                                # the walk visits the lantern
        cls += [[x] for x in []]
        if kind == "b":
            for d in range(4):                             # turn: never straight
                a, b = es[d], es[(d + 2) % 4]
                if a is not None and b is not None and d < 2: cls.append([-a, -b])
            for d in range(4):                             # each leg goes straight through the next square
                e = es[d]
                if e is None: continue
                dr, dc = ((0, 1), (1, 0), (0, -1), (-1, 0))[d]
                f = E(r + dr, c + dc, d)
                cls.append([-e] + ([f] if f is not None else []))
        else:
            for d in range(4):                             # straight: an edge implies the opposite edge
                a, b = es[d], es[(d + 2) % 4]
                if a is not None: cls.append([-a] + ([b] if b is not None else []))
            for d in (0, 1):                               # and a turn on at least one side
                a, b = es[d], es[d + 2]
                if a is None or b is None: continue
                dr, dc = ((0, 1), (1, 0))[d]
                fa = E(r + dr, c + dc, d); fb = E(r - dr, c - dc, d + 2)
                cl = [-a]
                if fa is not None: cl.append(-fa)
                else: continue
                if fb is not None: cl.append(-fb)
                else: continue
                cls.append(cl)
    out = []
    with Cadical153(bootstrap_with=cls) as S:
        while len(out) < limit and S.solve():
            m = set(l for l in S.get_model() if l > 0)
            on = [v for v in allv if v in m]
            loops = components(n, pool, on)
            pcells = {(r, c) for r, c, _ in p["pearls"]}
            for lp in loops:
                cells = set()
                for v in lp:
                    kind, r, c = pool.obj(v); cells |= {(r, c), (r, c + 1) if kind == "h" else (r + 1, c)}
                if pcells <= cells:
                    # this loop alone passes every lantern, and dropping other loops never breaks a
                    # lantern rule, so it is a solution by itself: record it and forbid exactly it
                    sol = frozenset(lp)
                    if sol not in out: out.append(sol)
                    S.add_clause([-v for v in lp] + [v for v in allv if v not in sol])
                else:
                    # a single walk containing every edge of this closed loop would be this loop,
                    # which misses a lantern: forbid having all of its edges
                    S.add_clause([-v for v in lp])
    res = []
    for sol in out:
        h = [[1 if pool.id(("h", r, c)) in sol else 0 for c in range(n - 1)] for r in range(n)]
        v = [[1 if pool.id(("v", r, c)) in sol else 0 for c in range(n)] for r in range(n - 1)]
        res.append(dict(h=h, v=v))
    return res


def components(n, pool, on):
    adj = {}
    for v in on:
        kind, r, c = pool.obj(v)
        a, b = ((r, c), (r, c + 1)) if kind == "h" else ((r, c), (r + 1, c))
        adj.setdefault(a, []).append((b, v)); adj.setdefault(b, []).append((a, v))
    seen = set(); out = []
    for s in adj:
        if s in seen: continue
        stack = [s]; seen.add(s); es = set()
        while stack:
            x = stack.pop()
            for y, v in adj[x]:
                es.add(v)
                if y not in seen: seen.add(y); stack.append(y)
        out.append(sorted(es))
    return out
