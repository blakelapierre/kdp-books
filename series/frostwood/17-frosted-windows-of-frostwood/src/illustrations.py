"""Draws the black-and-white ink illustrations for Frosted Windows of Frostwood -> ../illustrations/*.png
(300 DPI grayscale, pure black line art on white, same inkart house style as the other Frostwood books).
Subjects: windows of the lodge, the village cottages, the Frostwood Express and the mountain huts,
some panes clear and some covered in fern frost. No people. Deterministic: same seeds -> same images.
Run from src/: python3 illustrations.py"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, Wt, K, lerp
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")


# ----------------------------------------------------------------------------- local helpers
def fern(k, x0, y0, x1, y1, density=1.0, lw=0.32):
    """Fern frost inside a pane: feathery branching ice crystals growing in from the corners and edges."""
    c = k.c; c.saveState(); p = c.beginPath(); p.rect(x0, y0, x1 - x0, y1 - y0); c.clipPath(p, stroke=0, fill=0)
    w, h = x1 - x0, y1 - y0; size = min(w, h)
    if size < 30:   # small panes: frosted glass as a fine diagonal hatch with a clear corner
        k.hatch([(x0, y0), (x1, y0), (x1, y1 - h * 0.35), (x0 + w * 0.35, y1), (x0, y1)], angle=-45, gap=1.1, lw=0.22, jitter=0.05)
        c.restoreState(); return
    def branch(x, y, ang, L, depth):
        if L < 1.2 or depth > 4: return
        ex, ey = x + L * math.cos(ang), y + L * math.sin(ang)
        mid = [(lerp(x, ex, t) + k.r.uniform(-0.25, 0.25), lerp(y, ey, t) + k.r.uniform(-0.25, 0.25)) for t in (0, 0.33, 0.66, 1)]
        k.line(mid, lw=max(0.18, lw * (1 - depth * 0.18)), amp=0)
        nb = max(2, int(L / 2.6))
        for i in range(1, nb):
            t = i / nb; bx, by = lerp(x, ex, t), lerp(y, ey, t)
            for sgn in (-1, 1):
                branch(bx, by, ang + sgn * k.r.uniform(0.75, 1.05), L * (1 - t) * k.r.uniform(0.35, 0.55), depth + 1)
    seeds = [(x0, y0, math.radians(45)), (x1, y0, math.radians(135)), (x0, y1, math.radians(-45)), (x1, y1, math.radians(-135))]
    n_edge = max(1, int(density * (w + h) / max(size * 0.55, 6)))
    for _ in range(n_edge):
        side = k.r.randrange(4); t = k.r.uniform(0.15, 0.85)
        seeds.append([(lerp(x0, x1, t), y0, math.radians(90 + k.r.uniform(-35, 35))), (lerp(x0, x1, t), y1, math.radians(-90 + k.r.uniform(-35, 35))),
                      (x0, lerp(y0, y1, t), math.radians(k.r.uniform(-35, 35))), (x1, lerp(y0, y1, t), math.radians(180 + k.r.uniform(-35, 35)))][side])
    for (x, y, a) in seeds:
        branch(x, y, a + k.r.uniform(-0.2, 0.2), size * k.r.uniform(0.38, 0.6) * density ** 0.3, 0)
    c.restoreState()


def big_window(k, x, y, w, h, cols, rows, frosted, scene=None, frame=4.0, sill=True):
    """A mullioned window seen from indoors: panes (c, r) in `frosted` (r counted from the top) are
    covered in fern frost; the others show `scene(k, x, y, w, h)` (the view outside, clipped)."""
    k.rect(x - frame, y - frame, w + 2 * frame, h + 2 * frame, lw=1.1)
    k.hatch([(x - frame, y - frame), (x + w + frame, y - frame), (x + w + frame, y + h + frame), (x - frame, y + h + frame)], angle=90, gap=1.6, lw=0.3, jitter=0.05)
    k.rect(x, y, w, h, lw=0.9)
    if scene:
        c = k.c; c.saveState(); p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
        scene(k, x, y, w, h); c.restoreState()
    pw, ph = w / cols, h / rows
    for (cc, rr) in frosted:
        px0, py1 = x + cc * pw, y + h - rr * ph
        k.c.setFillColor(Wt); k.c.rect(px0, py1 - ph, pw, ph, stroke=0, fill=1)
        fern(k, px0 + 0.6, py1 - ph + 0.6, px0 + pw - 0.6, py1 - 0.6)
    c = k.c; c.setStrokeColor(K); c.setLineWidth(max(1.2, min(w, h) * 0.012))
    for i in range(1, cols): c.line(x + pw * i, y, x + pw * i, y + h)
    for j in range(1, rows): c.line(x, y + ph * j, x + w, y + ph * j)
    k.rect(x, y, w, h, lw=1.0, fill=None)
    if sill:
        k.rect(x - frame - 5, y - frame - 5, w + 2 * frame + 10, 5, lw=0.9)


def night_view(k, x, y, w, h, lodge=False, cottages=True):
    """What you see through the clear panes: snowfall, stars, moon, mountains, pines and roofs."""
    k.snowfall(x, y + h * 0.3, x + w, y + h, n=int(w * h / 90)); k.stars(x + 4, y + h * 0.62, x + w - 4, y + h - 4, n=int(w / 6), big=0.2)
    k.moon(x + w * 0.78, y + h * 0.8, min(w, h) * 0.07)
    k.mountains(x, x + w, y + h * 0.42, [(x + w * 0.15, y + h * 0.62), (x + w * 0.45, y + h * 0.7), (x + w * 0.75, y + h * 0.6), (x + w * 0.95, y + h * 0.66)])
    k.forest(x, x + w, y + h * 0.36, h * 0.06, h * 0.14, int(w / 14))
    k.ground(x - 4, x + w + 4, y + h * 0.36, depth=h * 0.36 + 4, drifts=2, ticks=False)
    if lodge: k.lodge(x + w * 0.3, y + h * 0.36, w * 0.4, h * 0.14)
    if cottages:
        k.cottage(x + w * 0.08, y + h * 0.2, w * 0.12, h * 0.12); k.cottage(x + w * 0.76, y + h * 0.16, w * 0.13, h * 0.13)
    k.pine(x + w * 0.04, y + h * 0.02, h * 0.3); k.pine(x + w * 0.95, y + h * 0.05, h * 0.24)


def lit_frost_window(k, x, y, w, h, cols=2, rows=2, frosted=((0, 0), (1, 1))):
    """A small outside-view window: white panes, a few covered in frost, a dark frame and a snowy sill."""
    k.rect(x - 1.5, y - 1.5, w + 3, h + 3, lw=0.8)
    k.rect(x, y, w, h, lw=0.6)
    pw, ph = w / cols, h / rows
    for (cc, rr) in frosted:
        px0, py1 = x + cc * pw, y + h - rr * ph
        fern(k, px0 + 0.3, py1 - ph + 0.3, px0 + pw - 0.3, py1 - 0.3, density=0.8, lw=0.22)
    c = k.c; c.setStrokeColor(K); c.setLineWidth(0.8)
    for i in range(1, cols): c.line(x + pw * i, y, x + pw * i, y + h)
    for j in range(1, rows): c.line(x, y + ph * j, x + w, y + ph * j)
    k.shape([(x - 3, y - 1.5), (x + w + 3, y - 1.5), (x + w + 3, y + 0.8), (x + w * 0.7, y + 1.6), (x + w * 0.3, y + 1.2), (x - 3, y + 0.8)], lw=0.6, fill=Wt, amp=0.1)


def frost_cottage(k, x, y, w, h):
    k.cottage(x, y, w, h)
    lit_frost_window(k, x + w * 0.14, y + h * 0.2, w * 0.22, h * 0.2)


def drifts(k, x0, x1, y0, y1, n=6):
    for i in range(n):
        L = (x1 - x0) * k.r.uniform(0.12, 0.26); xa = k.r.uniform(x0, x1 - L); yy = lerp(y0, y1, (i + 0.5) / n) + k.r.uniform(-3, 3)
        arc = [(xa + L * t, yy + 2.2 * math.sin(math.pi * t)) for t in [j / 12 for j in range(13)]]
        k.line(arc, lw=0.5, amp=0.15)
        for j in range(3):
            tx = xa + L * (0.3 + 0.2 * j); k.line([(tx, yy - 0.8), (tx - 1.2, yy - 3.2)], lw=0.3, amp=0)


# ----------------------------------------------------------------------------- scenes
def frontispiece(k, w, h):
    """Indoors at the lodge: a tall window of 4 x 5 panes, some frosted over, the snowy night beyond;
    a window seat with a cushion, a mug, a book and a sleeping cat below."""
    m = 9; k.frame(m, m, w - m, h - m)
    k.clip_rect(m + 4, m + 4, w - m - 4, h - m - 4)
    # wall boards
    for i in range(1, 16):
        xx = m + 4 + (w - 2 * m - 8) * i / 16; k.line([(xx, h * 0.3), (xx, h - m - 4)], lw=0.3, amp=0.2)
    wx, wy, ww, wh = w * 0.16, h * 0.34, w * 0.68, h * 0.56
    frosted = [(0, 0), (3, 0), (1, 1), (0, 2), (2, 3), (3, 4), (1, 4)]
    big_window(k, wx, wy, ww, wh, 4, 5, frosted, scene=lambda k, x, y, ww, hh: night_view(k, x, y, ww, hh, lodge=False), frame=7)
    # curtains
    for sx in (-1, 1):
        ex = wx - 10 if sx < 0 else wx + ww + 10
        cur = [(ex, wy + wh + 16), (ex + sx * -26, wy + wh + 16), (ex + sx * -8, wy + wh * 0.45), (ex + sx * -18, wy - 12), (ex, wy - 12)]
        k.shape(cur, lw=0.9, fill=Wt, amp=0.2)
        for j in range(4):
            u = (j + 1) / 5
            k.line([(ex + sx * -26 * u, wy + wh + 15), (ex + sx * -6 * u - sx * 2, wy + wh * 0.45), (ex + sx * -16 * u, wy - 11)], lw=0.35, amp=0.2)
    k.rect(wx - 40, wy + wh + 16, ww + 80, 4, lw=0.9)
    # window seat
    sy = h * 0.2
    k.shape([(m + 4, sy), (w - m - 4, sy), (w - m - 4, sy + h * 0.1), (m + 4, sy + h * 0.1)], lw=1.0, fill=Wt, amp=0.1)
    k.hatch([(m + 4, m + 4), (w - m - 4, m + 4), (w - m - 4, sy), (m + 4, sy)], angle=90, gap=2.2, lw=0.35)
    for i in range(1, 4):
        xx = m + 4 + (w - 2 * m - 8) * i / 4; k.line([(xx, m + 4), (xx, sy)], lw=0.9, amp=0)
    k.shape([(w * 0.12, sy + h * 0.1), (w * 0.88, sy + h * 0.1), (w * 0.86, sy + h * 0.13), (w * 0.14, sy + h * 0.13)], lw=0.9, fill=Wt, amp=0.3)
    k.cat(w * 0.66, sy + h * 0.13, 58)
    k.mug(w * 0.26, sy + h * 0.13 + 0.5, 16)
    k.book(w * 0.4, sy + h * 0.13 + 0.5, 30)
    k.unclip()


def title(k, w, h):
    """A cottage window at night, half its panes frosted, a lantern on the sill, pines either side."""
    k.snowfall(w * 0.04, h * 0.2, w * 0.96, h * 0.96, n=40); k.stars(w * 0.06, h * 0.6, w * 0.94, h * 0.95, n=14)
    k.ground(w * 0.02, w * 0.98, h * 0.12, depth=h * 0.12, drifts=1, ticks=False)
    k.pine(w * 0.1, h * 0.1, h * 0.7); k.pine(w * 0.2, h * 0.1, h * 0.45); k.pine(w * 0.88, h * 0.1, h * 0.75); k.pine(w * 0.78, h * 0.1, h * 0.42)
    wx, wy, ww, wh = w * 0.34, h * 0.2, w * 0.32, h * 0.7
    k.wall(wx - 16, wy - 14, ww + 32, wh + 24, gap=2.8)
    big_window(k, wx, wy, ww, wh, 3, 3, [(0, 0), (2, 0), (1, 1), (0, 2)], scene=lambda k, x, y, a, b: (k.stars(x + 2, y + b * 0.4, x + a - 2, y + b - 2, n=8), k.moon(x + a * 0.82, y + b * 0.82, 4)), frame=4)
    k.lantern(wx + ww * 0.82, wy - 4 + 1, 16)


def op_lodge(k, w, h):
    """Part One: the lodge on a snowy evening, its many windows lit, frost on the lower panes."""
    k.snowfall(0, h * 0.4, w, h, n=40); k.stars(6, h * 0.75, w - 6, h - 4, n=14); k.moon(w * 0.1, h * 0.84, 9)
    k.forest(0, w, h * 0.3, 16, 34, 16)
    k.ground(0, w, h * 0.3, depth=h * 0.3, drifts=1, ticks=False)
    k.lodge(w * 0.3, h * 0.3, w * 0.4, h * 0.38)
    drifts(k, w * 0.04, w * 0.96, h * 0.04, h * 0.26, n=4)
    k.bench(w * 0.86, h * 0.04, 40); k.mug(w * 0.86, h * 0.04 + 16.5, 7)
    for x in (w * 0.06, w * 0.2):
        k.pine(x, h * 0.04, 50)


def op_village(k, w, h):
    """Part Two: the village lane at night, every cottage window glazed with frost."""
    k.snowfall(0, h * 0.35, w, h, n=40); k.stars(6, h * 0.72, w - 6, h - 4, n=14)
    k.forest(0, w, h * 0.55, 14, 26, 14)
    k.ground(0, w, h * 0.55, depth=h * 0.55, drifts=0, ticks=False)
    for (x, y, cw, ch) in ((w * 0.03, h * 0.5, 44, 42), (w * 0.2, h * 0.53, 36, 44), (w * 0.66, h * 0.52, 42, 40), (w * 0.84, h * 0.5, 36, 44)):
        frost_cottage(k, x, y, cw, ch)
    drifts(k, w * 0.04, w * 0.96, h * 0.05, h * 0.25, n=4)
    k.footprints([(w * (0.47 + 0.02 * (i % 2)), h * (0.04 + 0.05 * i)) for i in range(9)])
    k.lamppost(w * 0.36, h * 0.33, 40); k.lamppost(w * 0.64, h * 0.33, 40)
    k.signpost(w * 0.12, h * 0.05, 24, arrows=[("LODGE", 1)])
    k.sled(w * 0.82, h * 0.06, 34)


def op_train(k, w, h):
    """Part Three: the Frostwood Express waiting at the station, frost on its carriage windows."""
    k.snowfall(0, h * 0.3, w, h, n=40); k.stars(6, h * 0.66, w - 6, h - 4, n=12); k.moon(w * 0.88, h * 0.82, 9)
    k.mountains(0, w, h * 0.42, [(w * 0.2, h * 0.6), (w * 0.55, h * 0.7), (w * 0.85, h * 0.58)])
    k.forest(0, w, h * 0.4, 12, 22, 18)
    k.ground(0, w, h * 0.4, depth=h * 0.4, drifts=0, ticks=False)
    k.rails(0, w, h * 0.2)
    k.locomotive(w * 0.7, h * 0.22, w * 0.26, facing=1)
    L = w * 0.3
    k.carriage(w * 0.38, h * 0.22, L, facing=1, n_win=5)
    k.carriage(w * 0.06, h * 0.22, L, facing=1, n_win=5)
    for x0 in (w * 0.06, w * 0.38):
        Hc = L * 0.5
        for i in range(5):
            if i % 2 == 0:
                u = 0.1 + 0.8 * i / 4 - 0.05
                fern(k, x0 + u * L + 0.5, h * 0.22 + 0.45 * Hc + 0.5, x0 + (u + 0.1) * L - 0.5, h * 0.22 + 0.75 * Hc - 0.5, density=0.8, lw=0.2)
    drifts(k, w * 0.04, w * 0.96, h * 0.02, h * 0.14, n=3)
    k.signal(w * 0.03, h * 0.2, 34)


def op_huts(k, w, h):
    """Part Four: a mountain hut high in the snow, one big frosted window glowing, peaks behind."""
    k.snowfall(0, h * 0.4, w, h, n=36); k.stars(6, h * 0.7, w - 6, h - 4, n=40, big=0.25); k.moon(w * 0.86, h * 0.86, 12)
    k.mountains(0, w, h * 0.5, [(w * 0.1, h * 0.74), (w * 0.38, h * 0.86), (w * 0.66, h * 0.72), (w * 0.9, h * 0.8)])
    k.ground(0, w, h * 0.5, depth=h * 0.5, drifts=2, ticks=False)
    cx, cy, cw, ch = w * 0.34, h * 0.12, w * 0.32, h * 0.5
    k.cabin(cx, cy, cw, ch)
    lit_frost_window(k, cx + cw * 0.1, cy + ch * 0.12, cw * 0.36, ch * 0.32, 3, 2, ((0, 0), (2, 0), (1, 1)))
    k.firewood(cx + cw * 0.86, cy, 26)
    drifts(k, w * 0.04, w * 0.3, h * 0.04, h * 0.42, n=4); drifts(k, w * 0.72, w * 0.96, h * 0.04, h * 0.42, n=4)
    k.forest(w * 0.02, w * 0.2, h * 0.22, 14, 30, 5); k.forest(w * 0.8, w * 0.98, h * 0.18, 14, 30, 6)
    k.signpost(w * 0.76, h * 0.42, 20, arrows=[("HUT", -1)])


def v_window(k, w, h):
    big_window(k, w * 0.38, h * 0.14, w * 0.24, h * 0.76, 2, 3, [(0, 0), (1, 1), (0, 2)], frame=2.5)
    k.stars(4, h * 0.2, w * 0.3, h * 0.9, n=4); k.stars(w * 0.7, h * 0.2, w - 4, h * 0.9, n=4)


def v_lantern(k, w, h):
    k.ground(0, w, h * 0.14, depth=h * 0.14, drifts=0, ticks=False)
    k.stars(4, h * 0.62, w - 4, h - 4, n=8)
    k.lamppost(w * 0.4, h * 0.14, h * 0.8); k.pine(w * 0.16, h * 0.14, h * 0.6); k.pine(w * 0.82, h * 0.14, h * 0.5)


def v_mug(k, w, h):
    k.rect(w * 0.18, h * 0.1, w * 0.64, 3, lw=0.8)
    big_window(k, w * 0.3, h * 0.2, w * 0.4, h * 0.72, 3, 2, [(0, 0), (2, 0), (1, 1)], frame=2, sill=False)
    k.mug(w * 0.24, h * 0.1 + 3, h * 0.24)


def v_carriage(k, w, h):
    k.rails(0, w, h * 0.12)
    L = w * 0.62; x0 = w * 0.19; Hc = L * 0.5
    k.carriage(x0, h * 0.14, L, facing=1, n_win=4)
    for i in (0, 2):
        u = 0.1 + 0.8 * i / 3 - 0.05
        fern(k, x0 + u * L + 0.4, h * 0.14 + 0.45 * Hc + 0.4, x0 + (u + 0.1) * L - 0.4, h * 0.14 + 0.75 * Hc - 0.4, density=0.8, lw=0.2)


def v_cottage(k, w, h):
    k.ground(0, w, h * 0.12, depth=h * 0.12, drifts=0, ticks=False)
    cw = h * 0.85; x = w * 0.5 - cw / 2
    frost_cottage(k, x, h * 0.12, cw, h * 0.78)
    k.pine(w * 0.14, h * 0.12, h * 0.5); k.pine(w * 0.86, h * 0.12, h * 0.6)


def v_moon(k, w, h):
    k.stars(4, h * 0.3, w - 4, h * 0.9, n=10); k.moon(w * 0.2, h * 0.6, h * 0.1)
    k.ground(0, w, h * 0.14, depth=h * 0.14, drifts=0, ticks=False)
    k.pine(w * 0.7, h * 0.12, h * 0.5); k.pine(w * 0.82, h * 0.12, h * 0.38)
    frost_cottage(k, w * 0.38, h * 0.12, h * 0.5, h * 0.46)


def thanks(k, w, h):
    k.ground(0, w, h * 0.22, depth=h * 0.22, drifts=0, ticks=False)
    frost_cottage(k, w * 0.42, h * 0.22, 46, 40)
    k.pine(w * 0.12, h * 0.22, h * 0.6); k.pine(w * 0.9, h * 0.22, h * 0.6)
    k.mug(w * 0.24, h * 0.06, 12)
    k.stars(w * 0.1, h * 0.7, w * 0.9, h - 3, n=8)


def sample(k, w, h):
    """Cover art: one big window of 4 x 4 panes from indoors, some frosted, the lodge and night beyond."""
    big_window(k, w * 0.08, h * 0.08, w * 0.84, h * 0.84, 4, 4, [(0, 0), (2, 0), (1, 1), (3, 1), (0, 2), (2, 3)],
               scene=lambda k, x, y, a, b: night_view(k, x, y, a, b, lodge=True), frame=8)


VIGNETTES = ["v_window", "v_lantern", "v_mug", "v_carriage", "v_cottage"]
SPECS = {  # name: (width in, height in, function, seed)
    "frontispiece": (4.7, 7.0, frontispiece, 61),
    "title": (4.7, 2.5, title, 3),
    "opener-easy": (4.7, 2.4, op_lodge, 11), "opener-medium": (4.7, 2.4, op_village, 12),
    "opener-hard": (4.7, 2.4, op_train, 13), "opener-expert": (4.7, 2.4, op_huts, 14),
    "thanks": (3.4, 1.5, thanks, 21),
    "cover-window": (4.6, 4.6, sample, 31),
    "v_moon": (1.9, 0.85, v_moon, 90),
    **{n: (1.9, 0.85, globals()[n], 80 + i) for i, n in enumerate(VIGNETTES)},
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    for name, (wi, hi, fn, seed) in SPECS.items():
        if only and name not in only: continue
        render(os.path.join(OUT, name + ".png"), wi, hi, fn, seed=seed); print("drew", name)
