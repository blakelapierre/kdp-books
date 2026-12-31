"""B&W ink illustrations for The Word Ladders of Frostwood -> ../illustrations/*.png
Uses the shared house-style inkart.py unchanged. Wooden word ladders with letter tiles
are drawn here from inkart primitives. Run from src/: python3 illustrations.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, K, Wt
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")

def word_ladder(k, x, y, h, left=None, right=None):
    """A wooden ladder standing on (x, y), its rungs holding rows of letter tiles."""
    words = left if isinstance(left, (list, tuple)) else ["SNOW", "SHOW", "SLOW", "FLOW"]
    n = len(words)
    cols = len(words[0])
    width = h * 1.02
    # two upright rails, slightly wider at the bottom
    rail = max(1.6, h * 0.035)
    for sx in (-1, 1):
        xb = x + sx * width * 0.52
        xt = x + sx * width * 0.47
        pts = [(xb-rail, y), (xb+rail, y), (xt+rail, y+h), (xt-rail, y+h)]
        k.shape(pts, lw=0.8, fill=Wt, amp=0)
        k.hatch(pts, angle=90, gap=max(1.0, rail*.8), lw=.3)
    bottom = y + h * .06
    rowh = (h * .88) / n
    # top-to-bottom reading order
    for j, word in enumerate(words):
        cy = y + h - h*.06 - (j+.5)*rowh
        k.rect(x-width*.5, cy-rowh*.43, width, max(1.2, rowh*.10), lw=.6)
        size = min(rowh*.76, width*.80/cols)
        gap = size*.10
        total = cols*size + (cols-1)*gap
        for c, ch in enumerate(word):
            tx = x-total/2+c*(size+gap)
            ty = cy-size/2
            depth = max(.6, size*.08)
            k.rect(tx+depth, ty-depth, size, size, lw=.5, fill=K)
            changed = j > 0 and words[j-1][c] != ch
            k.rect(tx, ty, size, size, lw=1.5 if changed else .7, fill=Wt)
            if changed:
                inset = size*.09
                k.rect(tx+inset, ty+inset, size-2*inset, size-2*inset, lw=.45, fill=Wt)
            k.text(tx+size/2, ty+size*.23, ch, size=size*.66, font="Ink-Plex", color=K)

def draw_small_tiles(k, x, y, size, word):
    for i, ch in enumerate(word):
        tx = x + (i-len(word)/2)*size*1.12
        k.rect(tx+size*.08, y-size*.08, size, size, lw=.5, fill=K)
        k.rect(tx, y, size, size, lw=.7, fill=Wt)
        k.text(tx+size/2, y+size*.23, ch, size=size*.68, font="Ink-Plex")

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
    # the lodge library below: a wooden word ladder on the table
    k.rect(m + 4, m + 4, w - 2 * m - 8, h * 0.54, lw=0.9)
    k.window_snow(w * 0.62, h * 0.3, w * 0.26, h * 0.17)
    k.rect(m + 4, h * 0.1, w - 2 * m - 8, h * 0.018, lw=0.9)
    word_ladder(k, w * 0.33, h * 0.118, w * 0.42, left=["SNOW","SHOW","SLOW","FLOW"])
    k.books(w * 0.74, h * 0.118, 48, n=3); k.candle(w * 0.87, h * 0.118, 34)
    k.mug(w * 0.62, h * 0.118, 16)
    k.unclip()

def title(k, w, h):
    lodge_scene(k, w, h, h * 0.36)
    word_ladder(k, w * 0.5, h * 0.03, h * 0.3, left=["COLD","CORD","CARD","WARD"])
    k.pine(w * 0.06, h * 0.04, 64); k.pine(w * 0.94, h * 0.04, 70)

def op_lodge(k, w, h):
    k.snowfall(0, h * 0.5, w, h, n=30); k.stars(6, h * 0.78, w - 6, h - 4, n=18)
    k.mountains(0, w, h * 0.56, [(w * 0.2, h * 0.8), (w * 0.5, h * 0.9), (w * 0.8, h * 0.78)])
    k.lodge(w * 0.14, h * 0.54, w * 0.28, h * 0.2)
    k.ground(0, w, h * 0.56, depth=h * 0.04, drifts=3)
    k.rect(w * 0.08, h * 0.08, w * 0.84, h * 0.03, lw=0.9)
    word_ladder(k, w * 0.5, h * 0.11, h * 0.36, left=["MOON","MOOD","FOOD","FOLD"])
    k.books(w * 0.2, h * 0.11, 44, n=3); k.candle(w * 0.8, h * 0.11, 30)
    k.pine(w * 0.04, h * 0.02, 56); k.pine(w * 0.96, h * 0.02, 60)

def op_village(k, w, h):
    k.snowfall(0, 0, w, h, n=40); k.stars(6, h * 0.74, w - 6, h - 4, n=20); k.moon(w * 0.88, h * 0.86, 10)
    k.mountains(0, w, h * 0.45, [(w * 0.25, h * 0.75), (w * 0.55, h * 0.68), (w * 0.85, h * 0.76)])
    for i in (0, 4):
        k.cottage(w * (0.05 + i * 0.185), h * 0.3, w * 0.15, h * (0.26 + 0.04 * (i % 2)), door_side=0.62)
    k.ground(0, w, h * 0.3, depth=h * 0.3, drifts=3)
    k.lamppost(w * 0.04, h * 0.04, 54); k.lamppost(w * 0.96, h * 0.04, 54)
    k.rect(w * 0.3, h * 0.04, w * 0.4, h * 0.1, lw=0.9)
    word_ladder(k, w * 0.5, h * 0.14, h * 0.4, left=["COAT","BOAT","BOLT","BELT"])

def op_railway(k, w, h):
    k.snowfall(0, 0, w, h, n=40); k.stars(6, h * 0.78, w - 6, h - 4, n=16)
    k.mountains(0, w, h * 0.42, [(w * 0.2, h * 0.7), (w * 0.5, h * 0.82), (w * 0.82, h * 0.68)])
    k.forest(0, w, h * 0.4, 18, 34, 16)
    k.ground(0, w, h * 0.4, depth=h * 0.4, drifts=3)
    k.rails(0, w, h * 0.3)
    k.carriage(w * 0.02, h * 0.3, w * 0.3, facing=1, n_win=6)
    k.locomotive(w * 0.66, h * 0.3, w * 0.3, facing=1)
    k.ground(0, w, h * 0.26, depth=h * 0.26, drifts=2, ticks=False)
    word_ladder(k, w * 0.5, h * 0.03, h * 0.36, left=["LAMP","LAMB","LAME","LIME"])
    k.lantern(w * 0.15, h * 0.03, 24); k.lantern(w * 0.85, h * 0.03, 24)

def op_mountain(k, w, h):
    k.snowfall(0, 0, w, h, n=40); k.stars(6, h * 0.6, w - 6, h - 4, n=36, big=0.22); k.moon(w * 0.84, h * 0.84, 12)
    k.mountains(0, w, h * 0.3, [(w * 0.2, h * 0.62), (w * 0.48, h * 0.82), (w * 0.78, h * 0.6)])
    k.ground(0, w, h * 0.3, depth=h * 0.3, drifts=2)
    for i in (0, 3):
        k.cabin(w * (0.08 + i * 0.24), h * 0.3, w * 0.13, h * 0.16)
    word_ladder(k, w * 0.5, h * 0.05, h * 0.42, left=["PINE","FINE","FIRE","FARE"])
    sled_row(k, w * 0.04, w * 0.24, h * 0.05, 1, w * 0.12)
    k.pine(w * 0.95, h * 0.02, 62)

def _g(k, w, h):
    k.ground(0, w, h * 0.2, depth=h * 0.2, drifts=1, ticks=False)

def v_ladder(k, w, h):
    _g(k, w, h); word_ladder(k, w * 0.5, h * 0.2, h * 0.62, left=["CAKE","LAKE"])
    k.pine(w * 0.1, h * 0.18, h * 0.6); k.pine(w * 0.9, h * 0.18, h * 0.55, style="line")

def v_tiles(k, w, h):
    _g(k, w, h); draw_small_tiles(k, w*.5, h*.29, h*.30, "SHOW")
    draw_small_tiles(k, w*.5, h*.64, h*.30, "SNOW")
    k.pine(w*.12, h*.18, h*.65, style="line"); k.pine(w*.88, h*.18, h*.6)

def v_books(k, w, h):
    _g(k, w, h); k.books(w*.38, h*.2, h*.65, n=3)
    k.book(w*.65, h*.2, h*.52, open_=True)
    k.pine(w*.1, h*.18, h*.62, style="line"); k.pine(w*.9, h*.18, h*.56)

def v_cones(k, w, h):
    _g(k, w, h); word_ladder(k, w*.43, h*.2, h*.68, left=["MOON", "MOOD"])
    k.lantern(w*.7, h*.2, h*.4)
    k.pine(w*.1, h*.18, h*.62); k.pine(w*.9, h*.18, h*.56)

def v_lantern(k, w, h):
    _g(k, w, h)
    for x in (0.35, 0.5, 0.65): k.lantern(w * x, h * 0.2, h * 0.36)
    k.pine(w * 0.15, h * 0.18, h * 0.65, style="line"); k.pine(w * 0.85, h * 0.18, h * 0.6)

def v_parcel(k, w, h):
    _g(k, w, h); word_ladder(k, w * 0.5, h * 0.2, h * 0.62, left=["TREE","FREE"])
    k.pine(w * 0.12, h * 0.18, h * 0.6); k.pine(w * 0.88, h * 0.18, h * 0.62, style="line")

def thanks(k, w, h):
    lodge_scene(k, w, h, h * 0.3)
    word_ladder(k, w * 0.5, h * 0.02, h * 0.26, left=["WARM","WORM","WORD"])
    k.pine(w * 0.06, h * 0.04, 50); k.pine(w * 0.94, h * 0.04, 54)

VIGNETTES = ["v_ladder", "v_tiles", "v_books", "v_cones", "v_lantern", "v_parcel"]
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
