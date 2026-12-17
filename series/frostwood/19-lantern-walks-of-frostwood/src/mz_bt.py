"""Independent backtracking counter for Lantern Walks (Masyu). No SAT and no code shared with the
generator or masyu.py: squares are visited in reading order and each one chooses its right and down
edges (its left and up edges are already known), so that it has 0 or 2 walk edges (2 on a lantern).
Lantern rules are checked as soon as the edges they mention are known, and a closed loop is only
allowed when it is the whole walk. Counts solutions up to a limit."""
import sys
sys.setrecursionlimit(10000)


def bt_solutions(p, limit=2):
    n = p["n"]
    H = [[None] * (n - 1) for _ in range(n)]       # H[r][c]: (r,c)-(r,c+1)
    V = [[None] * n for _ in range(n - 1)]          # V[r][c]: (r,c)-(r+1,c)
    kind = {(r, c): k for r, c, k in p["pearls"]}
    near = {}
    for (pr, pc) in kind:
        for dr in range(-2, 3):
            for dc in range(-2, 3):
                near.setdefault((pr + dr, pc + dc), []).append((pr, pc))

    def e(r, c, d):
        """edge state from (r,c) in direction d (0 R, 1 D, 2 L, 3 U); 0 when off the grid."""
        if d == 0: return H[r][c] if c < n - 1 else 0
        if d == 2: return H[r][c - 1] if c > 0 else 0
        if d == 1: return V[r][c] if r < n - 1 else 0
        return V[r - 1][c] if r > 0 else 0

    STEP = ((0, 1), (1, 0), (0, -1), (-1, 0))

    def leg(r, c, d):
        dr, dc = STEP[d]; rr, cc = r + dr, c + dc
        if not (0 <= rr < n and 0 <= cc < n): return 0
        return e(rr, cc, d)

    def pearl_ok(r, c):
        k = kind[(r, c)]; es = [e(r, c, d) for d in range(4)]
        if k == "b":
            for d in (0, 1):
                if es[d] == 1 and es[d + 2] == 1: return False
            for d in range(4):
                if es[d] == 1 and leg(r, c, d) == 0: return False
            return True
        for d in range(4):
            if es[d] == 1 and es[(d + 2) % 4] == 0: return False
        for d in (0, 1):
            if es[d] == 1 and es[d + 2] == 1 and leg(r, c, d) == 1 and leg(r, c, d + 2) == 1: return False
        return True

    # union-find with rollback
    par = {}; size = {}
    def find(x):
        while par[x] != x: x = par[x]
        return x
    for r in range(n):
        for c in range(n): par[(r, c)] = (r, c); size[(r, c)] = 1
    hist = []
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb: return False
        if size[ra] < size[rb]: ra, rb = rb, ra
        par[rb] = ra; size[ra] += size[rb]; hist.append((rb, ra)); return True
    def undo(k):
        while len(hist) > k:
            rb, ra = hist.pop(); par[rb] = rb; size[ra] -= size[rb]

    out = []; edges_on = [0]

    def finish_after(idx):
        """A loop just closed while placing square idx: every later edge must be empty; check everything."""
        saved = []
        for j in range(idx + 1, n * n):
            r, c = divmod(j, n)
            if c < n - 1: saved.append(("h", r, c)); H[r][c] = 0
            if r < n - 1: saved.append(("v", r, c)); V[r][c] = 0
        if idx < n * n:
            r, c = divmod(idx, n)
        ok = True
        cells = [(r, c) for r in range(n) for c in range(n)]
        degs = {x: sum(1 for d in range(4) if e(x[0], x[1], d) == 1) for x in cells}
        if any(v not in (0, 2) for v in degs.values()): ok = False
        if ok and any(degs[x] != 2 for x in kind): ok = False
        if ok and any(not pearl_ok(*x) for x in kind): ok = False
        if ok:
            # one single loop: walk it
            start = next(x for x in cells if degs[x] == 2); seen = {start}; stack = [start]
            while stack:
                x = stack.pop()
                for d in range(4):
                    if e(x[0], x[1], d) == 1:
                        y = (x[0] + STEP[d][0], x[1] + STEP[d][1])
                        if y not in seen: seen.add(y); stack.append(y)
            if len(seen) != sum(1 for v in degs.values() if v == 2): ok = False
        if ok:
            out.append(dict(h=[[H[r][c] for c in range(n - 1)] for r in range(n)], v=[[V[r][c] for c in range(n)] for r in range(n - 1)]))
        for t, r, c in saved:
            if t == "h": H[r][c] = None
            else: V[r][c] = None

    def go(idx):
        if len(out) >= limit: return
        if idx == n * n: return            # finished without ever closing a loop: no walk
        r, c = divmod(idx, n)
        have = (e(r, c, 2) == 1) + (e(r, c, 3) == 1)
        for a in (0, 1):
            if c == n - 1 and a: continue
            for b in (0, 1):
                if r == n - 1 and b: continue
                deg = have + a + b
                if deg not in (0, 2): continue
                if (r, c) in kind and deg != 2: continue
                if c < n - 1: H[r][c] = a
                if r < n - 1: V[r][c] = b
                ok = all(pearl_ok(*x) for x in near.get((r, c), []) if x in kind)
                if ok:
                    k = len(hist); closed = False
                    if a and not union((r, c), (r, c + 1)): closed = True
                    if b and not union((r, c), (r + 1, c)): closed = True
                    if closed: finish_after(idx)
                    else: go(idx + 1)
                    undo(k)
                if c < n - 1: H[r][c] = None
                if r < n - 1: V[r][c] = None
                if len(out) >= limit: return
    go(0)
    return out
