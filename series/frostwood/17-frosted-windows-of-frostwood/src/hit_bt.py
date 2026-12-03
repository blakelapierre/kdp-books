"""Independent Hitori solution counter: depth-first search over every square (full rules, nothing assumed), deciding frosted / clear with forced-move propagation and a flood-fill check that the
clear squares can still join up. Shares no code with hitori.py or the SAT check."""
import sys
sys.setrecursionlimit(100000)


def bt_solutions(p, limit=2):
    n = p["n"]; g = p["grid"]
    N = n * n
    val = [g[i // n][i % n] for i in range(N)]
    nbrs = [[j for j in (i - n, i + n, i - 1 if i % n else -1, i + 1 if i % n != n - 1 else -1) if 0 <= j < N] for i in range(N)]
    same = [[j for j in range(N) if j != i and val[j] == val[i] and (j // n == i // n or j % n == i % n)] for i in range(N)]
    out = []

    def push(state, i, v, todo):
        if state[i] == v: return True
        if state[i] != 0: return False
        state[i] = v; todo.append(i); return True

    def settle(state, todo):
        while todo:
            i = todo.pop()
            if state[i] == 2:
                for j in nbrs[i]:
                    if not push(state, j, 1, todo): return False
            else:
                for j in same[i]:
                    if not push(state, j, 2, todo): return False
        return True

    def joinable(state):
        start = next((i for i in range(N) if state[i] == 1), None)
        if start is None: return True
        seen = bytearray(N); seen[start] = 1; stack = [start]; got = 0
        while stack:
            i = stack.pop()
            if state[i] == 1: got += 1
            for j in nbrs[i]:
                if not seen[j] and state[j] != 2: seen[j] = 1; stack.append(j)
        return got == sum(1 for i in range(N) if state[i] == 1)

    # full rules: any square may be frosted (no "shade only twins" shortcut), so the count is exact
    state = [0] * N

    def rec(state):
        if len(out) >= limit: return
        if not joinable(state): return
        free = [i for i in range(N) if state[i] == 0]
        if not free:
            out.append([[1 if state[r * n + c] == 2 else 0 for c in range(n)] for r in range(n)]); return
        # branch on the free square with the most free twins
        i = max(free, key=lambda k: (sum(1 for j in same[k] if state[j] == 0), -k))
        for v in (2, 1):
            t = state[:]; td = []
            if push(t, i, v, td) and settle(t, td): rec(t)
            if len(out) >= limit: return

    rec(state)
    return out
