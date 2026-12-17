"""Lantern Walks (Masyu) generator.
 1. a seeded random closed walk L (the outline of a random hole-free blob of the dual grid);
 2. a seeded random half of the lanterns that L allows are placed;
 3. while the lanterns still allow two different walks (SAT, mz_sat.py), a lantern is added that the
    first walk allows and the second one breaks (so the puzzle always keeps a solution);
 4. once unique, more lanterns of that walk are added until the step-by-step logic solver (masyu.py)
    finishes it inside the band's tier;
 5. lanterns are removed one at a time in seeded random order while the logic solver still finishes it.
A puzzle the logic solver finishes has exactly one solution; verify.py re-checks that with the SAT
model and a separate backtracking counter."""
import random
from masyu import Board, solve, need_tier, check, to_sol, from_sol, valid, comps, DIRS
from mz_sat import sat_solutions

BANDS = {
    # n: grid size; need: logic tier needed (exactly); whatif: accepted range of what-if steps
    "Easy":   dict(n=6, need=1, whatif=(0, 0), count=20, fill=(0.5, 0.7), minpearls=5, mincover=0.40),
    "Medium": dict(n=8, need=2, whatif=(0, 0), count=30, fill=(0.5, 0.7), minpearls=8, mincover=0.45),
    "Hard":   dict(n=10, need=3, whatif=(1, 3), count=30, fill=(0.5, 0.7), minpearls=12, mincover=0.45),
    "Expert": dict(n=12, need=3, whatif=(4, 10), count=20, fill=(0.5, 0.7), minpearls=16, mincover=0.45),
}


def loop_from_faces(n, S):
    """Edge state (list) of the outline of face set S, or None if it is not one simple closed walk."""
    B = Board(n, [])
    st = [0] * B.E
    for (kind, r, c), e in B.eid.items():
        if kind == "h": a, b = (r - 1, c), (r, c)
        else: a, b = (r, c - 1), (r, c)
        if (a in S) != (b in S): st[e] = 1
    return B, st


def ok_loop(B, st):
    f, deg = comps(B, st)
    if any(d not in (0, 2) for d in deg.values()): return False
    return len({f(x) for x in B.cells if deg[x] == 2}) == 1


def random_loop(n, rnd, fill):
    """Grow a hole-free blob of dual faces from random small rectangles (long straight runs make
    room for lanterns); its outline is the walk."""
    m = n - 1
    target = int(m * m * rnd.uniform(*fill))
    S = set()
    h, w = rnd.randint(1, 3), rnd.randint(1, 3); i0, j0 = rnd.randrange(m - h + 1), rnd.randrange(m - w + 1)
    S = {(i, j) for i in range(i0, i0 + h) for j in range(j0, j0 + w)}
    stuck = 0
    while len(S) < target and stuck < 300:
        h, w = rnd.randint(1, 3), rnd.randint(1, 3)
        i0, j0 = rnd.randrange(m - h + 1), rnd.randrange(m - w + 1)
        R = {(i, j) for i in range(i0, i0 + h) for j in range(j0, j0 + w)}
        if R <= S: stuck += 1; continue
        T = S | R
        if len(T) > target * 1.15: stuck += 1; continue
        B, st = loop_from_faces(n, T)
        if ok_loop(B, st) and no_holes(m, T): S = T; stuck = 0
        else: stuck += 1
    B, st = loop_from_faces(n, S)
    return B, st


def no_holes(m, T):
    seen = set(); stack = [(i, j) for i in range(m) for j in range(m) if (i in (0, m - 1) or j in (0, m - 1)) and (i, j) not in T]
    seen.update(stack)
    while stack:
        i, j = stack.pop()
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            x = (i + di, j + dj)
            if 0 <= x[0] < m and 0 <= x[1] < m and x not in T and x not in seen: seen.add(x); stack.append(x)
    return len(seen) + len(T) == m * m


def candidates(B, st):
    """Every lantern the walk allows: black where it turns with straight legs, white where it goes straight next to a turn."""
    n = B.n; out = []
    def on(r, c, d):
        e = B.edge(r, c, d); return e is not None and st[e] == 1
    def straight(r, c): return (on(r, c, 0) and on(r, c, 2)) or (on(r, c, 1) and on(r, c, 3))
    for r in range(n):
        for c in range(n):
            ds = [d for d in range(4) if on(r, c, d)]
            if len(ds) != 2: continue
            if (ds[0] + 2) % 4 == ds[1]:
                nb = [(r + DIRS[d][0], c + DIRS[d][1]) for d in ds]
                if any(not straight(*x) for x in nb): out.append((r, c, "w"))
            else:
                if all(on(r + DIRS[d][0], c + DIRS[d][1], d) for d in ds): out.append((r, c, "b"))
    return out


def allows(B, st, pearl):
    """Does walk st obey this lantern?"""
    B2 = Board(B.n, [pearl])
    return any(all(st[e] == v for e, v in a.items()) for a in B2.pats[0])


def make(args):
    band, seed = args
    Bd = BANDS[band]; n = Bd["n"]; rnd = random.Random(seed)
    tier = Bd["need"]; cap = Bd["whatif"][1]
    Bx = Board(n, [])
    for attempt in range(6):
        B, L = random_loop(n, rnd, Bd["fill"])
        c = candidates(B, L); rnd.shuffle(c)
        pearls = [tuple(x) for x in c[:max(2, len(c) // 2)]]
        for it in range(200):
            sols = sat_solutions(dict(n=n, pearls=pearls), 2)
            assert sols
            if len(sols) == 1: break
            s1 = from_sol(Bx, sols[0]); s2 = from_sol(Bx, sols[1])
            cs = [x for x in candidates(Bx, s1) if x not in pearls and not allows(Bx, s2, x)]
            if not cs:
                s1, s2 = s2, s1
                cs = [x for x in candidates(Bx, s1) if x not in pearls and not allows(Bx, s2, x)]
            if not cs: break
            pearls.append(rnd.choice(sorted(cs)))
        if len(sols) != 1: continue
        sol = sols[0]; st = from_sol(Bx, sol)
        extra = [x for x in candidates(Bx, st) if x not in pearls]; rnd.shuffle(extra)
        P = lambda ps: dict(n=n, pearls=[list(x) for x in sorted(ps)], sol=sol)
        while not solve(P(pearls), tier, cap) and extra: pearls.append(extra.pop())
        if not solve(P(pearls), tier, cap): continue
        order = list(pearls); rnd.shuffle(order); keep = set(pearls)
        for x in order:
            if len(keep) > 2 and solve(P(keep - {x}), tier, cap): keep.discard(x)
        p = P(keep)
        if len(p["pearls"]) < Bd["minpearls"]: continue
        loop = sum(map(sum, sol["h"])) + sum(map(sum, sol["v"]))
        if loop < Bd["mincover"] * n * n: continue
        need = need_tier(p, cap)
        if need != tier: continue
        ok, stt, got = solve(p, need, cap, return_state=True)
        assert ok and got == sol
        if not (Bd["whatif"][0] <= stt["whatif"] <= Bd["whatif"][1]): continue
        p.update(band=band, seed=seed, nclues=len(p["pearls"]), loop=loop,
                 white=sum(1 for x in p["pearls"] if x[2] == "w"), black=sum(1 for x in p["pearls"] if x[2] == "b"),
                 grade=dict(tier=need, whatif=stt["whatif"], steps=stt["t1"] + stt["t2"], t2=stt["t2"]))
        check(p)
        return p
    return None


if __name__ == "__main__":
    import sys, time
    band = sys.argv[1] if len(sys.argv) > 1 else "Easy"
    t = time.time(); ok = 0
    for s in range(int(sys.argv[2]) if len(sys.argv) > 2 else 10):
        t1 = time.time(); r = make((band, s)); ok += bool(r)
        print(s, bool(r), r and r["nclues"], r and r["loop"], r and r["grade"], round(time.time() - t1, 2), flush=True)
    print(band, ok, "ok", round(time.time() - t, 1), "s")
