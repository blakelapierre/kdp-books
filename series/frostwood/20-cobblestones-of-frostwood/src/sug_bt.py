"""Independent Suguru solution counter: plain backtracking, no SAT and no code shared with the
generator or with suguru.py. Counts solutions up to `limit`.

Rules re-implemented from scratch here: regions (orthogonally connected groups of 1..5 cells) each hold
1..N once, and cells that touch, including corner to corner, never hold the same digit."""


def bt_solutions(p, limit=2):
    n = p["n"]; reg = p["reg"]; given = p["given"]
    # region membership by scanning the id grid
    members = {}
    for r in range(n):
        for c in range(n):
            members.setdefault(reg[r][c], []).append((r, c))
    size = {cell: len(members[reg[cell[0]][cell[1]]]) for cell in ((r, c) for r in range(n) for c in range(n))}
    grid = [[given[r][c] for c in range(n)] for r in range(n)]
    cells = [(r, c) for r in range(n) for c in range(n)]
    found = []

    def ok(r, c, d):
        if d > size[(r, c)]: return False
        for (a, b) in members[reg[r][c]]:
            if (a, b) != (r, c) and grid[a][b] == d: return False
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0: continue
                a, b = r + dr, c + dc
                if 0 <= a < n and 0 <= b < n and grid[a][b] == d: return False
        return True

    def rec(i):
        if len(found) >= limit: return
        if i == len(cells):
            found.append([row[:] for row in grid]); return
        r, c = cells[i]
        if grid[r][c]:
            # a given: it must be consistent with the givens placed before it
            d = grid[r][c]; grid[r][c] = 0
            good = ok(r, c, d); grid[r][c] = d
            if good: rec(i + 1)
            return
        for d in range(1, size[(r, c)] + 1):
            if ok(r, c, d):
                grid[r][c] = d; rec(i + 1); grid[r][c] = 0
                if len(found) >= limit: return

    rec(0)
    return found


def valid_partition(p):
    n = p["n"]; reg = p["reg"]
    if len(reg) != n or any(len(row) != n for row in reg): return False
    groups = {}
    for r in range(n):
        for c in range(n):
            groups.setdefault(reg[r][c], []).append((r, c))
    for cells in groups.values():
        if not 1 <= len(cells) <= 5: return False
        seen = [cells[0]]; i = 0
        while i < len(seen):
            r, c = seen[i]; i += 1
            for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (a, b) in cells and (a, b) not in seen: seen.append((a, b))
        if len(seen) != len(cells): return False
    return True


def valid_solution(p, sol):
    """Check a grid against the rules and the givens, independently."""
    n = p["n"]; reg = p["reg"]
    if not valid_partition(p): return False
    groups = {}
    for r in range(n):
        for c in range(n):
            groups.setdefault(reg[r][c], []).append((r, c))
            if p["given"][r][c] and p["given"][r][c] != sol[r][c]: return False
    for cells in groups.values():
        if sorted(sol[r][c] for r, c in cells) != list(range(1, len(cells) + 1)): return False
    for r in range(n):
        for c in range(n):
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0: continue
                    a, b = r + dr, c + dc
                    if 0 <= a < n and 0 <= b < n and (a, b) > (r, c) and sol[a][b] == sol[r][c]: return False
    return True
