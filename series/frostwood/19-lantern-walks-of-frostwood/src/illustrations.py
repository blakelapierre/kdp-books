"""Draws the black-and-white ink illustrations for Lantern Walks of Frostwood -> ../illustrations/*.png
(300 DPI grayscale, pure black line art on white, same inkart house style as the other Frostwood books).
Subjects: Frostwood's winter lantern walks: lanterns and lamp posts along snowy lanes, the lodge
grounds, the station platform and the mountain path, with footprints winding between them. No people.
Deterministic: same seeds -> same images. Run from src/: python3 illustrations.py"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, Wt, K, lerp
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")


# ----------------------------------------------------------------------------- local helpers
def glow(k, x, y, r, n=8):
    """Short ink rays around a lit lantern."""
    for i in range(n):
        a = 2 * math.pi * i / n + 0.2
        k.line([(x + r * math.cos(a), y + r * math.sin(a)), (x + r * 1.45 * math.cos(a), y + r * 1.45 * math.sin(a))], lw=0.45, amp=0)


def lit_lantern(k, x, y, h, rays=True):
    """A hand lantern standing at (x, y) (bottom centre), with a few rays of light."""
    k.lantern(x, y, h)
    if rays: glow(k, x, y + h * 0.38, h * 0.55)


def hanging_lantern(k, x, y, h, rays=True):
    """A lantern hanging from a short cord at (x, y) (the hook)."""
    k.line([(x, y), (x, y - h * 0.25)], lw=0.5, amp=0)
    k.lantern(x, y - h * 1.25, h)
    if rays: glow(k, x, y - h * 1.25 + h * 0.38, h * 0.55)


def lantern_pole(k, x, y, h):
    """A shepherd's-crook pole with a lantern hanging from it, as set out along a lantern walk."""
    k.line([(x, y), (x, y + h)], lw=1.1, amp=0.1)
    pts = [(x + h * 0.12 * (1 - math.cos(t)), y + h + h * 0.12 * math.sin(t)) for t in [i / 10 * math.pi for i in range(11)]]
    k.line(pts, lw=1.1, amp=0)
    hanging_lantern(k, x + h * 0.24, y + h, h * 0.26)


def walk_path(k, pts, lw=0.6):
    """A trodden path through the snow: two soft edges and footprints down the middle."""
    k.line(pts, lw=lw, amp=0.3)


def string_lights(k, x0, x1, y, sag, n):
    """A sagging cord between two posts with small paper lanterns hung along it."""
    pts = [(lerp(x0, x1, t), y - sag * math.sin(math.pi * t)) for t in [i / 24 for i in range(25)]]
    k.line(pts, lw=0.5, amp=0)
    for i in range(1, n + 1):
        t = i / (n + 1); xx = lerp(x0, x1, t); yy = y - sag * math.sin(math.pi * t)
        k.line([(xx, yy), (xx, yy - 2)], lw=0.4, amp=0)
        k.shape(k.arcpts(xx, yy - 4.5, 2.0, 2.6, 0, 360, 16), lw=0.6, fill=Wt, amp=0)
        k.line([(xx - 1.6, yy - 4.5), (xx + 1.6, yy - 4.5)], lw=0.3, amp=0)


def footprints_along(k, pts, every=7.0, size=1.4):
    """Footprints spaced along a polyline."""
    out = []; acc = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = 0
        while acc + (L - t) >= every:
            t += every - acc; acc = 0
            out.append((x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L))
        acc += L - t
    k.footprints(out, size=size)


# ----------------------------------------------------------------------------- scenes
def frontispiece(k, w, h):
    """The lodge hall on a snowy evening: lanterns lit on the bench by the door, fire, armchair, cat."""
    m = 9; k.frame(m, m, w - m, h - m)
    k.clip_rect(m + 4, m + 4, w - m - 4, h - m - 4)
    fl = h * 0.2
    for i in range(9):
        yy = m + 4 + (fl - m - 4) * i / 9; k.line([(m + 4, yy), (w - m - 4, yy)], lw=0.3, amp=0.2)
    k.line([(m + 4, fl), (w - m - 4, fl)], lw=1.0, amp=0)
    k.line([(m + 4, fl + h * 0.12), (w - m - 4, fl + h * 0.12)], lw=0.6, amp=0)
    for i in range(1, 16):
        xx = lerp(m + 4, w - m - 4, i / 16); k.line([(xx, fl), (xx, fl + h * 0.12)], lw=0.3, amp=0)
    # tall window with falling snow, and a peg rail of lanterns waiting for the walk
    k.window_snow(w * 0.6, h * 0.52, w * 0.3, h * 0.3)
    k.line([(w * 0.08, h * 0.86), (w * 0.52, h * 0.86)], lw=1.4, amp=0)
    for i in range(4):
        xx = w * (0.13 + 0.115 * i)
        k.circle(xx, h * 0.86, 1.6, lw=0.6, fill=K)
        hanging_lantern(k, xx, h * 0.86, h * 0.07, rays=(i % 2 == 0))
    # a map of the lantern walk pinned on the wall: a grid with a closed walk and circles
    mx, my, ms = w * 0.12, h * 0.5, w * 0.36
    k.shape([(mx, my), (mx + ms, my), (mx + ms, my + ms * 0.62), (mx, my + ms * 0.62)], lw=0.9, fill=Wt, amp=0.1)
    cols, rows = 7, 4; cw = ms / cols; ch = ms * 0.62 / rows
    for i in range(1, cols):
        k.line([(mx + i * cw, my), (mx + i * cw, my + ms * 0.62)], lw=0.25, amp=0)
    for j in range(1, rows):
        k.line([(mx, my + j * ch), (mx + ms, my + j * ch)], lw=0.25, amp=0)
    C = lambda c, r: (mx + (c + 0.5) * cw, my + ms * 0.62 - (r + 0.5) * ch)
    loop = [(0, 0), (3, 0), (3, 1), (5, 1), (5, 0), (6, 0), (6, 3), (2, 3), (2, 2), (0, 2), (0, 0)]
    k.line([C(*p) for p in loop], lw=1.1, amp=0)
    for (c, r, kind) in [(0, 0, "b"), (1, 0, "w"), (0, 1, "w"), (4, 1, "w"), (6, 3, "b"), (5, 3, "w")]:
        x, y = C(c, r); k.circle(x, y, min(cw, ch) * 0.28, lw=0.6, fill=K if kind == "b" else Wt)
    for xx in (mx + 3, mx + ms - 3): k.circle(xx, my + ms * 0.62 - 3, 1.2, lw=0.4, fill=K)
    # fireplace and armchair
    k.fireplace(w * 0.58, fl, w * 0.36, h * 0.27, fire=True, stockings=0)
    k.armchair(w * 0.3, fl, w * 0.3, facing=1)
    # a lit lantern by the door, ready for the walk
    lit_lantern(k, w * 0.08, fl, h * 0.06)
    k.rug(w * 0.55, fl - h * 0.06, w * 0.5, h * 0.07)
    k.cat(w * 0.6, fl - h * 0.075, w * 0.14)
    k.side_table(w * 0.5, fl, w * 0.08)
    k.mug(w * 0.5, fl + w * 0.08 * 0.95, 7)
    k.unclip()


def title(k, w, h):
    """A winding lantern walk through the snow: lantern poles along a trodden path up to the lodge."""
    k.stars(w * 0.06, h * 0.72, w * 0.94, h - 4, n=14); k.moon(w * 0.9, h * 0.86, 8)
    k.mountains(0, w, h * 0.5, [(w * 0.25, h * 0.74), (w * 0.62, h * 0.82), (w * 0.88, h * 0.7)])
    k.ground(0, w, h * 0.5, depth=h * 0.5, drifts=0, ticks=False)
    k.lodge(w * 0.7, h * 0.5, w * 0.2, h * 0.2)
    k.forest(0, w * 0.4, h * 0.48, 12, 24, 8)
    path = [(w * 0.05, h * 0.04), (w * 0.3, h * 0.1), (w * 0.52, h * 0.18), (w * 0.38, h * 0.28), (w * 0.62, h * 0.38), (w * 0.8, h * 0.48)]
    footprints_along(k, path, every=9, size=1.5)
    for (x, y, s) in [(w * 0.2, h * 0.12, 0.32), (w * 0.45, h * 0.2, 0.28), (w * 0.62, h * 0.2, 0.26), (w * 0.3, h * 0.3, 0.22), (w * 0.52, h * 0.38, 0.16)]:
        lantern_pole(k, x, y, h * s)
    k.snowfall(w * 0.04, h * 0.55, w * 0.96, h, n=22)


def op_village(k, w, h):
    """Part One: the village lanes on a lantern night: cottages, lamp posts and paper lanterns strung across the lane."""
    k.snowfall(0, h * 0.55, w, h, n=26); k.stars(6, h * 0.8, w - 6, h - 4, n=10)
    k.ground(0, w, h * 0.2, depth=h * 0.2, drifts=1, ticks=False)
    k.cottage(w * 0.02, h * 0.2, w * 0.24, h * 0.5)
    k.cottage(w * 0.74, h * 0.2, w * 0.24, h * 0.5)
    k.cottage(w * 0.38, h * 0.3, w * 0.22, h * 0.42)
    k.lamppost(w * 0.3, h * 0.2, h * 0.6); k.lamppost(w * 0.68, h * 0.2, h * 0.6)
    string_lights(k, w * 0.3, w * 0.68, h * 0.72, h * 0.1, 7)
    footprints_along(k, [(w * 0.1, h * 0.04), (w * 0.5, h * 0.1), (w * 0.9, h * 0.05)], every=8)
    lit_lantern(k, w * 0.5, h * 0.12, h * 0.12)


def op_lodge(k, w, h):
    """Part Two: the lodge grounds: lanterns on poles ringing the frozen pond in front of the lodge."""
    k.stars(6, h * 0.78, w - 6, h - 4, n=12); k.moon(w * 0.1, h * 0.86, 8)
    k.mountains(0, w, h * 0.55, [(w * 0.3, h * 0.78), (w * 0.75, h * 0.86)])
    k.ground(0, w, h * 0.55, depth=h * 0.55, drifts=0, ticks=False)
    k.lodge(w * 0.34, h * 0.55, w * 0.34, h * 0.3)
    k.pond(w * 0.5, h * 0.22, w * 0.42)
    for (x, y) in [(w * 0.22, h * 0.12), (w * 0.3, h * 0.36), (w * 0.72, h * 0.36), (w * 0.8, h * 0.12)]:
        lantern_pole(k, x, y, h * 0.26)
    k.forest(0, w * 0.18, h * 0.52, 14, 28, 5); k.forest(w * 0.84, w, h * 0.52, 14, 28, 4)


def op_station(k, w, h):
    """Part Three: the railway: the Frostwood Express at the halt, lamps along the platform."""
    k.snowfall(0, h * 0.5, w, h, n=30); k.stars(6, h * 0.8, w - 6, h - 4, n=10)
    k.mountains(0, w, h * 0.45, [(w * 0.2, h * 0.72), (w * 0.6, h * 0.8), (w * 0.9, h * 0.7)])
    k.ground(0, w, h * 0.45, depth=h * 0.45, drifts=0, ticks=False)
    k.rails(0, w, h * 0.12)
    k.carriage(w * 0.02, h * 0.14, w * 0.28, n_win=5)
    k.locomotive(w * 0.31, h * 0.14, w * 0.3, facing=1, smoke=True)
    for x in (w * 0.7, w * 0.82, w * 0.94): k.lamppost(x, h * 0.12, h * 0.55)
    string_lights(k, w * 0.7, w * 0.94, h * 0.56, h * 0.05, 4)
    k.signal(w * 0.66, h * 0.12, h * 0.4)


def op_mountain(k, w, h):
    """Part Four: the mountain path: a zigzag of lantern poles climbing to a hut under the peaks."""
    k.snowfall(0, h * 0.45, w, h, n=36); k.stars(6, h * 0.78, w - 6, h - 4, n=14); k.moon(w * 0.86, h * 0.86, 9)
    k.mountains(0, w, h * 0.42, [(w * 0.15, h * 0.85), (w * 0.5, h * 0.72), (w * 0.8, h * 0.9)])
    k.ground(0, w, h * 0.42, depth=h * 0.42, drifts=1, ticks=False)
    k.cabin(w * 0.66, h * 0.42, w * 0.22, h * 0.32)
    k.forest(0, w * 0.22, h * 0.4, 14, 30, 6)
    zz = [(w * 0.3, h * 0.03), (w * 0.62, h * 0.12), (w * 0.38, h * 0.22), (w * 0.6, h * 0.32), (w * 0.72, h * 0.42)]
    footprints_along(k, zz, every=8, size=1.3)
    for (x, y, s) in [(w * 0.26, h * 0.06, 0.3), (w * 0.66, h * 0.13, 0.25), (w * 0.34, h * 0.23, 0.2), (w * 0.56, h * 0.33, 0.16)]:
        lantern_pole(k, x, y, h * s)


def v_lantern(k, w, h):
    k.ground(0, w, h * 0.14, depth=h * 0.14, drifts=0, ticks=False)
    lit_lantern(k, w * 0.5, h * 0.14, h * 0.5)
    k.pine(w * 0.18, h * 0.12, h * 0.7); k.pine(w * 0.82, h * 0.12, h * 0.55)


def v_poles(k, w, h):
    k.ground(0, w, h * 0.12, depth=h * 0.12, drifts=0, ticks=False)
    footprints_along(k, [(w * 0.08, h * 0.05), (w * 0.92, h * 0.07)], every=7, size=1.2)
    lantern_pole(k, w * 0.22, h * 0.12, h * 0.6); lantern_pole(k, w * 0.62, h * 0.12, h * 0.6)


def v_lamppost(k, w, h):
    k.ground(0, w, h * 0.12, depth=h * 0.12, drifts=0, ticks=False)
    k.lamppost(w * 0.5, h * 0.12, h * 0.85)
    k.cottage(w * 0.06, h * 0.12, w * 0.26, h * 0.55, chimney=True)
    k.pine(w * 0.84, h * 0.1, h * 0.6)


def v_mug(k, w, h):
    k.line([(w * 0.15, h * 0.06), (w * 0.85, h * 0.06)], lw=0.8, amp=0)
    lit_lantern(k, w * 0.36, h * 0.06, h * 0.55)
    k.mug(w * 0.66, h * 0.06, h * 0.42)


def v_string(k, w, h):
    for xx in (w * 0.12, w * 0.88):
        k.line([(xx, h * 0.1), (xx, h * 0.9)], lw=1.1, amp=0.1)
    k.ground(0, w, h * 0.12, depth=h * 0.12, drifts=0, ticks=False)
    string_lights(k, w * 0.12, w * 0.88, h * 0.86, h * 0.2, 7)
    k.flake(w * 0.5, h * 0.3, 4)


def v_sled(k, w, h):
    k.ground(0, w, h * 0.16, depth=h * 0.16, drifts=0, ticks=False)
    k.sled(w * 0.42, h * 0.16, w * 0.4)
    lit_lantern(k, w * 0.42, h * 0.3, h * 0.36)
    k.pine(w * 0.82, h * 0.14, h * 0.62)


def v_moon(k, w, h):
    k.stars(4, h * 0.4, w - 4, h - 4, n=12); k.moon(w * 0.8, h * 0.74, h * 0.13)
    k.ground(0, w, h * 0.16, depth=h * 0.16, drifts=0, ticks=False)
    lantern_pole(k, w * 0.4, h * 0.14, h * 0.62)
    k.pine(w * 0.14, h * 0.14, h * 0.6)


def thanks(k, w, h):
    k.line([(w * 0.05, h * 0.1), (w * 0.95, h * 0.1)], lw=0.8, amp=0)
    k.armchair(w * 0.3, h * 0.1, h * 0.72, facing=1)
    k.side_table(w * 0.56, h * 0.1, h * 0.3); k.mug(w * 0.52, h * 0.1 + h * 0.3 * 0.95, h * 0.14)
    lit_lantern(k, w * 0.6, h * 0.1 + h * 0.3 * 0.95, h * 0.2)
    k.cat(w * 0.82, h * 0.1, h * 0.36)
    k.stars(w * 0.6, h * 0.75, w * 0.95, h - 3, n=6)


VIGNETTES = ["v_lantern", "v_poles", "v_lamppost", "v_mug", "v_string", "v_sled"]
SPECS = {  # name: (width in, height in, function, seed)
    "frontispiece": (4.7, 7.0, frontispiece, 61),
    "title": (4.7, 2.5, title, 3),
    "opener-easy": (4.7, 2.4, op_village, 11), "opener-medium": (4.7, 2.4, op_lodge, 12),
    "opener-hard": (4.7, 2.4, op_station, 13), "opener-expert": (4.7, 2.4, op_mountain, 14),
    "thanks": (3.4, 1.5, thanks, 21),
    "v_moon": (1.9, 0.85, v_moon, 79),
    **{n: (1.9, 0.85, globals()[n], 80 + i) for i, n in enumerate(VIGNETTES)},
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    for name, (wi, hi, fn, seed) in SPECS.items():
        if only and name not in only: continue
        render(os.path.join(OUT, name + ".png"), wi, hi, fn, seed=seed); print("drew", name)
