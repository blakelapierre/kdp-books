"""Draws the black-and-white ink illustrations for Cobblestones of Frostwood -> ../illustrations/*.png
(300 DPI grayscale, pure black line art on white, same inkart house style as the other Frostwood books).
Subjects: the cobbled streets and yards of Frostwood in winter: rounded cobblestones laid in patches,
the village lanes, the lodge courtyard, the station yard and the mountain paths, with snow in the gaps
between the stones. No people. Deterministic: same seeds -> same images. Run from src/: python3 illustrations.py"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, Wt, K, lerp
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")


# ----------------------------------------------------------------------------- local helpers
def stone(k, x, y, rx, ry, shade=False):
    """One rounded cobblestone centred on (x, y)."""
    pts = k.arcpts(x, y, rx, ry, 0, 360, 22)
    k.shape(pts, lw=0.55, fill=Wt, amp=0.25)
    # a small highlight arc on the upper left, and hatching on the lower right for a few stones
    k.line(k.arcpts(x - rx * 0.15, y + ry * 0.1, rx * 0.5, ry * 0.45, 60, 170, 8), lw=0.3, amp=0)
    if shade:
        k.line(k.arcpts(x, y, rx * 0.7, ry * 0.65, 230, 330, 8), lw=0.3, amp=0)


def cobbles(k, x0, x1, y0, y1, rows, rnd, snow=0.0, persp=0.0):
    """A patch of cobblestones filling the band y0..y1 between x0 and x1, laid in rows.
    persp > 0 makes the far rows (top) smaller, as if the street runs away from the viewer."""
    for j in range(rows):
        t0 = j / rows; t1 = (j + 1) / rows
        ya = lerp(y0, y1, t0); yb = lerp(y0, y1, t1)
        yc = (ya + yb) / 2
        depth = 1 - persp * (1 - (yc - y0) / max(1e-6, y1 - y0))   # near (bottom) = 1
        ry = (yb - ya) * 0.40
        rx = ry * 1.35
        step = rx * 2.25
        off = (step / 2) if j % 2 else 0
        x = x0 - step + off
        while x < x1 + step:
            if x0 - rx < x < x1 + rx:
                stone(k, x + rnd.uniform(-0.4, 0.4), yc + rnd.uniform(-0.3, 0.3), rx * rnd.uniform(0.9, 1.05), ry * rnd.uniform(0.9, 1.05),
                      shade=rnd.random() < 0.3)
            x += step


def snow_caps(k, x0, x1, y, rnd, n=14):
    """Little drifts of snow settled between cobbles along a line."""
    for i in range(n):
        x = lerp(x0, x1, (i + rnd.random()) / n)
        k.line(k.arcpts(x, y, rnd.uniform(2, 4), rnd.uniform(0.8, 1.4), 0, 180, 8), lw=0.35, amp=0)


def stone_pile(k, x, y, w):
    """A small heap of spare cobblestones, as left by the village pavers."""
    rnd = random.Random(int(x * 7 + y))
    rows = [(0.0, 4), (0.32, 3), (0.62, 2)]
    for (fy, cnt) in rows:
        for i in range(cnt):
            cx = x + w * (i + 0.5 + (0.5 if fy else 0)) / (cnt + (0.5 if fy else 0))
            stone(k, cx, y + w * fy * 0.55 + w * 0.1, w * 0.11, w * 0.075, shade=rnd.random() < 0.5)


def number_stones(k, x, y, b, grid, regs):
    """A small cobblestone puzzle drawn flat: rounded stones in a grid, thick outlines around patches,
    and a number on the stones that are given. grid: rows of digits (0 = blank); regs: rows of region ids."""
    n = len(grid)
    for r in range(n):
        for c in range(n):
            cx = x + (c + 0.5) * b; cy = y - (r + 0.5) * b
            stone(k, cx, cy, b * 0.42, b * 0.40)
            if grid[r][c]:
                k.text(cx, cy - b * 0.15, str(grid[r][c]), size=b * 0.46)
    # patch borders
    for r in range(n):
        for c in range(n):
            x0 = x + c * b; y1 = y - r * b; x1 = x0 + b; y0 = y1 - b
            if c == n - 1 or regs[r][c] != regs[r][c + 1]:
                k.line([(x1, y0), (x1, y1)], lw=1.3, amp=0)
            if r == n - 1 or regs[r][c] != regs[r + 1][c]:
                k.line([(x0, y0), (x1, y0)], lw=1.3, amp=0)
            if c == 0: k.line([(x0, y0), (x0, y1)], lw=1.3, amp=0)
            if r == 0: k.line([(x0, y1), (x1, y1)], lw=1.3, amp=0)


SAMPLE_G = [[0, 0, 1, 0], [2, 0, 0, 0], [0, 0, 3, 0], [0, 1, 0, 0]]
SAMPLE_R = [[0, 0, 1, 1], [0, 2, 2, 1], [3, 2, 4, 4], [3, 3, 3, 4]]


# ----------------------------------------------------------------------------- scenes
def frontispiece(k, w, h):
    """The cobbled lane through the village on a snowy evening, seen from above: stones laid in patches,
    cottages and lamp posts either side."""
    m = 9; k.frame(m, m, w - m, h - m)
    k.clip_rect(m + 4, m + 4, w - m - 4, h - m - 4)
    rnd = random.Random(5)
    # sky and rooftops at the top
    k.stars(m + 6, h * 0.86, w - m - 6, h - m - 6, n=14); k.moon(w * 0.82, h * 0.92, 9)
    k.cottage(w * 0.06, h * 0.74, w * 0.26, h * 0.14)
    k.cottage(w * 0.68, h * 0.74, w * 0.26, h * 0.14)
    # the lane, narrowing toward the top
    top = h * 0.74; bot = m + 4
    L = [(w * 0.36, top), (w * 0.08, bot)]; R = [(w * 0.64, top), (w * 0.92, bot)]
    k.line(L, lw=1.1, amp=0.2); k.line(R, lw=1.1, amp=0.2)
    rows = 22
    for j in range(rows):
        t = (j + 0.5) / rows
        yy = lerp(top, bot, t)
        xl = lerp(L[0][0], L[1][0], t); xr = lerp(R[0][0], R[1][0], t)
        ry = lerp(2.2, 6.2, t); rx = ry * 1.35; step = rx * 2.3
        off = step / 2 if j % 2 else 0
        x = xl + rx * 0.9 + off * 0.6
        while x < xr - rx * 0.6:
            stone(k, x, yy, rx, ry, shade=rnd.random() < 0.3)
            x += step
    # lamp posts beside the lane
    k.lamppost(w * 0.2, h * 0.62, h * 0.1)
    k.lamppost(w * 0.8, h * 0.56, h * 0.11)
    # snow along the edges
    k.snowfall(m + 6, h * 0.3, w - m - 6, h * 0.84, n=26)
    k.unclip()


def title(k, w, h):
    """A cobbled village street at night, cottages either side, lamp posts, snow on the stones."""
    rnd = random.Random(3)
    k.stars(w * 0.06, h * 0.74, w * 0.94, h - 4, n=14); k.moon(w * 0.9, h * 0.86, 8)
    k.mountains(0, w, h * 0.62, [(w * 0.25, h * 0.8), (w * 0.62, h * 0.86), (w * 0.88, h * 0.76)])
    k.cottage(w * 0.02, h * 0.5, w * 0.22, h * 0.3)
    k.cottage(w * 0.76, h * 0.5, w * 0.22, h * 0.3)
    k.lamppost(w * 0.3, h * 0.48, h * 0.34); k.lamppost(w * 0.7, h * 0.48, h * 0.34)
    cobbles(k, 0, w, 0, h * 0.48, 6, rnd, persp=0.45)
    k.snowfall(w * 0.04, h * 0.55, w * 0.96, h, n=18)


def op_village(k, w, h):
    """Part One: the cobbled village lanes, cottages, a lamp post and a heap of spare stones."""
    rnd = random.Random(11)
    k.snowfall(0, h * 0.55, w, h, n=26); k.stars(6, h * 0.8, w - 6, h - 4, n=10)
    k.cottage(w * 0.02, h * 0.42, w * 0.26, h * 0.42)
    k.cottage(w * 0.72, h * 0.42, w * 0.26, h * 0.42)
    k.cottage(w * 0.38, h * 0.46, w * 0.22, h * 0.34)
    k.lamppost(w * 0.32, h * 0.42, h * 0.46)
    cobbles(k, 0, w, 0, h * 0.42, 5, rnd, persp=0.4)


def op_lodge(k, w, h):
    """Part Two: the lodge courtyard, cobbled in front of the lodge door."""
    rnd = random.Random(12)
    k.stars(6, h * 0.8, w - 6, h - 4, n=12); k.moon(w * 0.1, h * 0.88, 8)
    k.mountains(0, w, h * 0.62, [(w * 0.3, h * 0.82), (w * 0.75, h * 0.9)])
    k.lodge(w * 0.3, h * 0.5, w * 0.4, h * 0.32)
    k.forest(0, w * 0.2, h * 0.5, 14, 28, 5); k.forest(w * 0.82, w, h * 0.5, 14, 28, 4)
    cobbles(k, 0, w, 0, h * 0.5, 6, rnd, persp=0.45)
    k.lamppost(w * 0.2, h * 0.4, h * 0.36); k.lamppost(w * 0.8, h * 0.4, h * 0.36)


def op_station(k, w, h):
    """Part Three: the station yard, cobbles beside the rails of the Frostwood Express."""
    rnd = random.Random(13)
    k.snowfall(0, h * 0.55, w, h, n=30); k.stars(6, h * 0.8, w - 6, h - 4, n=10)
    k.mountains(0, w, h * 0.52, [(w * 0.2, h * 0.76), (w * 0.6, h * 0.84), (w * 0.9, h * 0.74)])
    k.station(w * 0.62, h * 0.5, w * 0.32, h * 0.26)
    k.carriage(w * 0.02, h * 0.5, w * 0.26, n_win=4)
    k.locomotive(w * 0.29, h * 0.5, w * 0.28, facing=1, smoke=True)
    k.rails(0, w, h * 0.44)
    cobbles(k, 0, w, 0, h * 0.4, 5, rnd, persp=0.35)
    k.lamppost(w * 0.92, h * 0.4, h * 0.42)


def op_mountain(k, w, h):
    """Part Four: the old cobbled mountain path climbing past a hut to the peaks."""
    rnd = random.Random(14)
    k.snowfall(0, h * 0.5, w, h, n=36); k.stars(6, h * 0.8, w - 6, h - 4, n=14); k.moon(w * 0.86, h * 0.88, 9)
    k.mountains(0, w, h * 0.5, [(w * 0.15, h * 0.88), (w * 0.5, h * 0.76), (w * 0.8, h * 0.92)])
    k.cabin(w * 0.66, h * 0.5, w * 0.22, h * 0.28)
    k.forest(0, w * 0.22, h * 0.48, 14, 30, 6)
    cobbles(k, 0, w, 0, h * 0.46, 6, rnd, persp=0.5)


def v_cobbles(k, w, h):
    rnd = random.Random(80)
    cobbles(k, w * 0.08, w * 0.92, h * 0.08, h * 0.9, 3, rnd)


def v_pile(k, w, h):
    k.ground(0, w, h * 0.14, depth=h * 0.14, drifts=0, ticks=False)
    stone_pile(k, w * 0.3, h * 0.14, w * 0.4)
    k.pine(w * 0.12, h * 0.12, h * 0.6); k.pine(w * 0.88, h * 0.12, h * 0.55)


def v_lamppost(k, w, h):
    rnd = random.Random(82)
    k.lamppost(w * 0.5, h * 0.3, h * 0.66)
    k.cottage(w * 0.06, h * 0.3, w * 0.26, h * 0.5, chimney=True)
    cobbles(k, 0, w, 0, h * 0.3, 2, rnd)


def v_mug(k, w, h):
    k.line([(w * 0.15, h * 0.08), (w * 0.85, h * 0.08)], lw=0.8, amp=0)
    k.mug(w * 0.5, h * 0.08, h * 0.6)
    stone(k, w * 0.2, h * 0.14, 7, 5); stone(k, w * 0.8, h * 0.14, 7, 5, shade=True)


def v_lane(k, w, h):
    rnd = random.Random(84)
    k.cottage(w * 0.04, h * 0.36, w * 0.24, h * 0.5)
    k.cottage(w * 0.72, h * 0.36, w * 0.24, h * 0.5)
    cobbles(k, w * 0.2, w * 0.8, 0, h * 0.36, 3, rnd, persp=0.4)


def v_moon(k, w, h):
    rnd = random.Random(90)
    k.stars(4, h * 0.55, w - 4, h - 4, n=12); k.moon(w * 0.8, h * 0.78, h * 0.13)
    cobbles(k, 0, w, 0, h * 0.42, 2, rnd)
    k.pine(w * 0.14, h * 0.4, h * 0.45)


def thanks(k, w, h):
    rnd = random.Random(21)
    k.line([(w * 0.05, h * 0.12), (w * 0.95, h * 0.12)], lw=0.8, amp=0)
    k.armchair(w * 0.3, h * 0.12, h * 0.72, facing=1)
    k.side_table(w * 0.56, h * 0.12, h * 0.3); k.mug(w * 0.52, h * 0.12 + h * 0.3 * 0.95, h * 0.14)
    k.cat(w * 0.82, h * 0.12, h * 0.36)
    k.stars(w * 0.6, h * 0.78, w * 0.95, h - 3, n=6)


VIGNETTES = ["v_cobbles", "v_pile", "v_lamppost", "v_mug", "v_lane"]
SPECS = {  # name: (width in, height in, function, seed)
    "frontispiece": (4.7, 7.0, frontispiece, 61),
    "title": (4.7, 2.5, title, 3),
    "opener-easy": (4.7, 2.4, op_village, 11), "opener-medium": (4.7, 2.4, op_lodge, 12),
    "opener-hard": (4.7, 2.4, op_station, 13), "opener-expert": (4.7, 2.4, op_mountain, 14),
    "thanks": (3.4, 1.5, thanks, 21),
    "v_moon": (1.9, 0.85, v_moon, 90),
    **{n: (1.9, 0.85, globals()[n], 80 + i) for i, n in enumerate(VIGNETTES)},
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    for name, (wi, hi, fn, seed) in SPECS.items():
        if only and name not in only: continue
        render(os.path.join(OUT, name + ".png"), wi, hi, fn, seed=seed); print("drew", name)
