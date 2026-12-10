"""B&W ink illustrations for The Scales of Frostwood -> ../illustrations/*.png
Uses the shared house-style inkart.py unchanged; the brass balance scale, its pans and
brass weights are drawn here from inkart primitives. Run from src/: python3 illustrations.py
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, K, Wt
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")

def brass_weight(k, x, y, h, label=None):
    """A stepped brass weight standing on (x, y), with a knob on top."""
    w = h * 0.9
    k.shape([(x - w / 2, y), (x + w / 2, y), (x + w * 0.36, y + h * 0.78), (x - w * 0.36, y + h * 0.78)], lw=0.8, fill=Wt, amp=0)
    k.hatch([(x + w * 0.12, y), (x + w / 2, y), (x + w * 0.36, y + h * 0.78), (x + w * 0.08, y + h * 0.78)], angle=90, gap=1.3, lw=0.35)
    k.shape([(x - w / 2, y), (x + w / 2, y), (x + w * 0.36, y + h * 0.78), (x - w * 0.36, y + h * 0.78)], lw=0.8, fill=None, amp=0)
    k.circle(x, y + h * 0.9, h * 0.13, lw=0.7, fill=K)
    if label and h > 14:
        k.circle(x - w * 0.1, y + h * 0.38, h * 0.2, lw=0.5, fill=Wt)
        k.text(x - w * 0.1, y + h * 0.3, label, size=h * 0.22, font="Ink-Plex")

def pan(k, x, y, w, hang):
    """A shallow dish centred at (x, y) hanging from (x, y + hang) on three cords."""
    top = y + hang
    for dx in (-w * 0.46, 0, w * 0.46):
        k.line([(x, top), (x + dx, y + w * 0.05)], lw=0.5, amp=0)
    dish = k.arcpts(x, y + w * 0.05, w / 2, w * 0.16, 180, 360, 24)
    k.shape(dish + [(x - w / 2, y + w * 0.05)], lw=0.9, fill=K, amp=0)
    k.shape(k.arcpts(x, y + w * 0.05, w / 2, w * 0.05, 0, 360, 24), lw=0.8, fill=Wt, amp=0)
    k.circle(x, top, w * 0.035, lw=0.6, fill=Wt)

def balance(k, x, y, h, left=None, right=None):
    """A brass beam balance standing on (x, y), level (everything balances).
    left / right: callables f(k, cx, cy, size) drawing a load on each pan."""
    beam = h * 1.25
    by = y + h * 0.9
    # plinth and post
    k.rect(x - h * 0.42, y, h * 0.84, h * 0.08, lw=0.9)
    k.hatch([(x - h * 0.42, y), (x + h * 0.42, y), (x + h * 0.42, y + h * 0.08), (x - h * 0.42, y + h * 0.08)], angle=0, gap=1.5, lw=0.35)
    k.shape([(x - h * 0.16, y + h * 0.08), (x + h * 0.16, y + h * 0.08), (x + h * 0.05, y + h * 0.2), (x - h * 0.05, y + h * 0.2)], lw=0.8, fill=K, amp=0)
    k.rect(x - h * 0.03, y + h * 0.2, h * 0.06, by - y - h * 0.2, lw=0.8)
    # beam with a pointer
    k.shape([(x - beam / 2, by - h * 0.015), (x + beam / 2, by - h * 0.015), (x + beam / 2, by + h * 0.025), (x - beam / 2, by + h * 0.025)], lw=0.9, fill=K, amp=0)
    k.shape([(x - h * 0.05, by + h * 0.02), (x + h * 0.05, by + h * 0.02), (x, by + h * 0.2)], lw=0.8, fill=Wt, amp=0)
    k.circle(x, by + h * 0.005, h * 0.045, lw=0.8, fill=Wt)
    pw = h * 0.5
    for sx, load in ((-1, left), (1, right)):
        px = x + sx * beam * 0.46
        py = y + h * 0.28
        k.circle(px, by + h * 0.005, h * 0.02, lw=0.5, fill=Wt)
        pan(k, px, py, pw, by - py)
        if load:
            load(k, px, py + pw * 0.06, pw)

def load_mugs(k, cx, cy, s):
    k.mug(cx - s * 0.17, cy, s * 0.26, steam=True); k.mug(cx + s * 0.17, cy, s * 0.26, steam=False, cocoa=False)

def load_weights(k, cx, cy, s):
    brass_weight(k, cx - s * 0.2, cy, s * 0.36, "4"); brass_weight(k, cx + s * 0.08, cy, s * 0.3, "2"); brass_weight(k, cx + s * 0.3, cy, s * 0.22)

def load_candles(k, cx, cy, s):
    for dx in (-0.22, 0, 0.22): k.candle(cx + s * dx, cy, s * 0.36, holder=False)

def load_kettle(k, cx, cy, s):
    k.kettle(cx, cy, s * 0.4)

def load_lantern(k, cx, cy, s):
    k.lantern(cx, cy, s * 0.6)

def load_cones(k, cx, cy, s):
    for i, dx in enumerate((-0.24, 0, 0.24)):
        x = cx + s * dx; h = s * 0.3
        k.shape([(x - h * 0.3, cy + h * 0.25), (x, cy), (x + h * 0.3, cy + h * 0.25), (x + h * 0.18, cy + h * 0.8), (x, cy + h), (x - h * 0.18, cy + h * 0.8)], lw=0.7, fill=Wt, amp=0.05)
        for t in (0.3, 0.5, 0.7):
            k.line([(x - h * 0.24, cy + h * t), (x + h * 0.24, cy + h * (t + 0.08))], lw=0.4, amp=0)

def load_parcel(k, cx, cy, s):
    w = s * 0.55; h = s * 0.34
    k.rect(cx - w / 2, cy, w, h, lw=0.8)
    k.line([(cx, cy), (cx, cy + h)], lw=0.6, amp=0); k.line([(cx - w / 2, cy + h * 0.5), (cx + w / 2, cy + h * 0.5)], lw=0.6, amp=0)
    k.shape(k.arcpts(cx - w * 0.1, cy + h + 2, w * 0.12, h * 0.12, 0, 360, 12), lw=0.5, fill=Wt, amp=0)
    k.shape(k.arcpts(cx + w * 0.1, cy + h + 2, w * 0.12, h * 0.12, 0, 360, 12), lw=0.5, fill=Wt, amp=0)

def sled_row(k, x0, x1, y, n, w):
    step = (x1 - x0) / n
    for i in range(n):
        k.sled(x0 + step * (i + 0.5), y, w)

def lodge_scene(k, w, h, base):
    k.snowfall(0, base, w, h, n=int(w * h / 1000))
    k.stars(6, base + (h - base) * 0.55, w - 6, h - 4, n=int(w / 10))
    k.moon(w * 0.82, h - (h - base) * 0.18, min(12, (h - base) * 0.11))
    k.mountains(0, w, base + (h - base) * 0.08, [(w * 0.15, base + (h - base) * 0.5), (w * 0.4, base + (h - base) * 0.72), (w * 0.7, base + (h - base) * 0.48), (w * 0.92, base + (h - base) * 0.6)])
    k.lodge(w * 0.32, base + (h - base) * 0.08, w * 0.36, (h - base) * 0.28)
    k.forest(0, w * 0.28, base + (h - base) * 0.05, (h - base) * 0.14, (h - base) * 0.28, int(w / 45))
    k.forest(w * 0.72, w, base + (h - base) * 0.05, (h - base) * 0.14, (h - base) * 0.28, int(w / 50))
    k.ground(0, w, base + (h - base) * 0.08, depth=(h - base) * 0.08 + base, drifts=4)


def frontispiece(k, w, h):
    m = 9; k.frame(m, m, w - m, h - m)
    k.clip_rect(m + 4, m + 4, w - m - 4, h - m - 4)
    k.snowfall(0, h * 0.45, w, h, n=80)
    k.stars(20, h * 0.72, w - 20, h - 20, n=50, big=0.18, rmax=3.4)
    k.moon(w * 0.78, h * 0.88, 18)
    k.mountains(0, w, h * 0.6, [(w * 0.12, h * 0.74), (w * 0.38, h * 0.84), (w * 0.65, h * 0.72), (w * 0.9, h * 0.8)])
    k.lodge(w * 0.3, h * 0.58, w * 0.4, h * 0.14)
    k.forest(0, w * 0.28, h * 0.58, 16, 30, 7)
    k.forest(w * 0.72, w, h * 0.58, 16, 28, 6)
    k.ground(0, w, h * 0.6, depth=h * 0.04, drifts=3)
    # the lodge kitchen below: the old brass balance on the table
    k.rect(m + 4, m + 4, w - 2 * m - 8, h * 0.54, lw=0.9)
    k.window_snow(w * 0.62, h * 0.3, w * 0.26, h * 0.17)
    k.rect(m + 4, h * 0.1, w - 2 * m - 8, h * 0.018, lw=0.9)
    balance(k, w * 0.38, h * 0.118, w * 0.42, left=load_mugs, right=load_weights)
    k.kettle(w * 0.78, h * 0.118, 26); k.candle(w * 0.9, h * 0.118, 34)
    k.mug(w * 0.1, h * 0.118, 16)
    k.unclip()

def title(k, w, h):
    lodge_scene(k, w, h, h * 0.36)
    balance(k, w * 0.5, h * 0.03, h * 0.3, left=load_candles, right=load_weights)
    k.pine(w * 0.06, h * 0.04, 64); k.pine(w * 0.94, h * 0.04, 70)

def op_lodge(k, w, h):
    k.snowfall(0, h * 0.5, w, h, n=30); k.stars(6, h * 0.78, w - 6, h - 4, n=18)
    k.mountains(0, w, h * 0.56, [(w * 0.2, h * 0.8), (w * 0.5, h * 0.9), (w * 0.8, h * 0.78)])
    k.lodge(w * 0.36, h * 0.54, w * 0.28, h * 0.2)
    k.ground(0, w, h * 0.56, depth=h * 0.04, drifts=3)
    k.rect(w * 0.08, h * 0.08, w * 0.84, h * 0.03, lw=0.9)
    balance(k, w * 0.5, h * 0.11, h * 0.4, left=load_mugs, right=load_weights)
    k.kettle(w * 0.2, h * 0.11, 26); k.candle(w * 0.8, h * 0.11, 30)
    k.pine(w * 0.04, h * 0.02, 56); k.pine(w * 0.96, h * 0.02, 60)

def op_village(k, w, h):
    k.snowfall(0, 0, w, h, n=40); k.stars(6, h * 0.74, w - 6, h - 4, n=20); k.moon(w * 0.88, h * 0.86, 10)
    k.mountains(0, w, h * 0.45, [(w * 0.25, h * 0.75), (w * 0.55, h * 0.68), (w * 0.85, h * 0.76)])
    for i in (0, 4):
        k.cottage(w * (0.05 + i * 0.185), h * 0.3, w * 0.15, h * (0.26 + 0.04 * (i % 2)), door_side=0.62)
    k.ground(0, w, h * 0.3, depth=h * 0.3, drifts=3)
    k.lamppost(w * 0.04, h * 0.04, 54); k.lamppost(w * 0.96, h * 0.04, 54)
    k.rect(w * 0.3, h * 0.04, w * 0.4, h * 0.1, lw=0.9)
    balance(k, w * 0.5, h * 0.14, h * 0.4, left=load_cones, right=load_weights)

def op_railway(k, w, h):
    k.snowfall(0, 0, w, h, n=40); k.stars(6, h * 0.78, w - 6, h - 4, n=16)
    k.mountains(0, w, h * 0.42, [(w * 0.2, h * 0.7), (w * 0.5, h * 0.82), (w * 0.82, h * 0.68)])
    k.forest(0, w, h * 0.4, 18, 34, 16)
    k.ground(0, w, h * 0.4, depth=h * 0.4, drifts=3)
    k.rails(0, w, h * 0.3)
    k.carriage(w * 0.02, h * 0.3, w * 0.3, facing=1, n_win=6)
    k.locomotive(w * 0.66, h * 0.3, w * 0.3, facing=1)
    k.ground(0, w, h * 0.26, depth=h * 0.26, drifts=2, ticks=False)
    balance(k, w * 0.5, h * 0.03, h * 0.36, left=load_parcel, right=load_weights)
    k.lantern(w * 0.15, h * 0.03, 24); k.lantern(w * 0.85, h * 0.03, 24)

def op_mountain(k, w, h):
    k.snowfall(0, 0, w, h, n=40); k.stars(6, h * 0.6, w - 6, h - 4, n=36, big=0.22); k.moon(w * 0.84, h * 0.84, 12)
    k.mountains(0, w, h * 0.3, [(w * 0.2, h * 0.62), (w * 0.48, h * 0.82), (w * 0.78, h * 0.6)])
    k.ground(0, w, h * 0.3, depth=h * 0.3, drifts=2)
    for i in (0, 3):
        k.cabin(w * (0.08 + i * 0.24), h * 0.3, w * 0.13, h * 0.16)
    balance(k, w * 0.5, h * 0.05, h * 0.42, left=load_lantern, right=load_weights)
    sled_row(k, w * 0.04, w * 0.24, h * 0.05, 1, w * 0.12)
    k.pine(w * 0.95, h * 0.02, 62)

def _g(k, w, h):
    k.ground(0, w, h * 0.2, depth=h * 0.2, drifts=1, ticks=False)

def v_scale(k, w, h):
    _g(k, w, h); balance(k, w * 0.5, h * 0.2, h * 0.62, left=load_candles, right=load_weights)
    k.pine(w * 0.1, h * 0.18, h * 0.6); k.pine(w * 0.9, h * 0.18, h * 0.55, style="line")

def v_weights(k, w, h):
    _g(k, w, h)
    for x, s, lb in ((0.36, 0.5, "8"), (0.47, 0.4, "4"), (0.56, 0.32, "2"), (0.63, 0.24, None)): brass_weight(k, w * x, h * 0.2, h * s, lb)
    k.pine(w * 0.14, h * 0.18, h * 0.65, style="line"); k.pine(w * 0.86, h * 0.18, h * 0.6)

def v_kettle(k, w, h):
    _g(k, w, h); balance(k, w * 0.5, h * 0.2, h * 0.62, left=load_kettle, right=load_weights)
    k.pine(w * 0.1, h * 0.18, h * 0.62, style="line"); k.pine(w * 0.9, h * 0.18, h * 0.56)

def v_cones(k, w, h):
    _g(k, w, h); balance(k, w * 0.5, h * 0.2, h * 0.62, left=load_cones, right=load_mugs)
    k.pine(w * 0.1, h * 0.18, h * 0.62); k.pine(w * 0.9, h * 0.18, h * 0.56)

def v_lantern(k, w, h):
    _g(k, w, h)
    for x in (0.35, 0.5, 0.65): k.lantern(w * x, h * 0.2, h * 0.36)
    k.pine(w * 0.15, h * 0.18, h * 0.65, style="line"); k.pine(w * 0.85, h * 0.18, h * 0.6)

def v_parcel(k, w, h):
    _g(k, w, h); balance(k, w * 0.5, h * 0.2, h * 0.62, left=load_parcel, right=load_weights)
    k.pine(w * 0.12, h * 0.18, h * 0.6); k.pine(w * 0.88, h * 0.18, h * 0.62, style="line")

def thanks(k, w, h):
    lodge_scene(k, w, h, h * 0.3)
    balance(k, w * 0.5, h * 0.02, h * 0.26, left=load_mugs, right=load_weights)
    k.pine(w * 0.06, h * 0.04, 50); k.pine(w * 0.94, h * 0.04, 54)

VIGNETTES = ["v_scale", "v_weights", "v_kettle", "v_cones", "v_lantern", "v_parcel"]
SPECS = {
    "frontispiece": (4.7, 7.0, frontispiece, 51),
    "title": (4.7, 2.6, title, 7),
    "opener-easy": (4.7, 2.4, op_lodge, 21),
    "opener-medium": (4.7, 2.4, op_village, 22),
    "opener-hard": (4.7, 2.4, op_railway, 23),
    "opener-expert": (4.7, 2.4, op_mountain, 24),
    "thanks": (3.6, 1.7, thanks, 31),
    **{n: (1.9, 0.85, globals()[n], 60 + i) for i, n in enumerate(VIGNETTES)},
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    for name, (wi, hi, fn, seed) in SPECS.items():
        if only and name not in only: continue
        render(os.path.join(OUT, name + ".png"), wi, hi, fn, seed=seed); print("drew", name)
