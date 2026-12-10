"""Balance-scale model and step rater for The Scales of Frostwood (generator side).
A scale is a vector of net item counts a (left pan minus right pan) and a brass total c
(right-pan brass minus left-pan brass), so that sum(a[i] * w[i]) == c.
Moves a solver may use (all by mental arithmetic, nothing to write):
  peel    - once known weights are swapped in, a scale holds only one kind of item;
  combine - take one scale away from another, or put two together (either may be doubled),
            so that only one unknown kind is left.
rate() returns the fewest combine moves needed (peeling is always done first, greedily).
"""
from fractions import Fraction
from itertools import product

MULTS = (1, 2)

def reduce_eq(a, c, known):
    a2 = list(a); c2 = c
    for i, v in known.items():
        c2 -= a2[i] * v; a2[i] = 0
    return a2, c2

def single(a):
    nz = [i for i, x in enumerate(a) if x != 0]
    return nz[0] if len(nz) == 1 else None

def peel(scales, known, steps):
    known = dict(known)
    while True:
        hit = False
        for si, (a, c) in enumerate(scales):
            a2, c2 = reduce_eq(a, c, known)
            i = single(a2)
            if i is not None and i not in known:
                v = Fraction(c2, a2[i])
                known[i] = v
                steps.append(("peel", si, None, None, i, a2[i], c2, v))
                hit = True
                break
        if not hit:
            return known

def combos(scales, known):
    out = []
    n = len(scales)
    for p in range(n):
        for q in range(n):
            if p == q: continue
            for m1, m2, sg in product(MULTS, MULTS, (-1, 1)):
                if sg == 1 and q < p: continue          # sums are symmetric
                if m1 == 2 and m2 == 2: continue
                a = [m1 * x + sg * m2 * y for x, y in zip(scales[p][0], scales[q][0])]
                c = m1 * scales[p][1] + sg * m2 * scales[q][1]
                a2, c2 = reduce_eq(a, c, known)
                i = single(a2)
                if i is not None and i not in known:
                    out.append((p, q, m1, m2, sg, i, a2[i], c2))
    return out

def rate(scales, nvars, limit=4):
    """Return (min combine moves, step list) or (None, None) if not solvable within limit."""
    best = [None, None]
    def dfs(known, steps, used):
        steps = list(steps)
        known = peel(scales, known, steps)
        if len(known) == nvars:
            if best[0] is None or used < best[0]:
                best[0], best[1] = used, steps
            return
        if used >= limit or (best[0] is not None and used + 1 >= best[0]):
            return
        seen = set()
        for (p, q, m1, m2, sg, i, coef, c2) in combos(scales, known):
            if i in seen: continue
            seen.add(i)
            k2 = dict(known); k2[i] = Fraction(c2, coef)
            dfs(k2, steps + [("combine", p, q, (m1, m2, sg), i, coef, c2, k2[i])], used + 1)
    dfs({}, [], 0)
    return best[0], best[1]

def rank(scales, n):
    M = [[Fraction(x) for x in a] + [Fraction(c)] for a, c in scales]
    r = 0
    for col in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r
