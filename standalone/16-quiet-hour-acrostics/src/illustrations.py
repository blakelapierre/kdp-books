"""Black-and-white ink illustrations for The Quiet Hour Acrostics -> ../illustrations/*.png
(300 DPI, pure black line art on white, deterministic). Run from src/: python3 illustrations.py [names]"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, Wt, K, lerp
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")


def floor(k, w, y):
    k.line([(w * 0.04, y), (w * 0.96, y)], lw=0.9, amp=0.3)
    for i in range(9):
        x = w * (0.08 + i * 0.1)
        k.line([(x, y - 2), (x + 6, y - 2)], lw=0.35, amp=0.1)


def cover_scene(k, w, h):
    """Reading corner: window, wingback chair, lamp, side table with teapot and cup, cat on the rug, shelf of books."""
    y = h * 0.12
    floor(k, w, y)
    k.window_snow(w * 0.04, h * 0.42, w * 0.24, h * 0.44, panes=(2, 3), curtains=True)
    k.bookshelf(w * 0.77, y, w * 0.2, h * 0.62, shelves=4)
    k.rug(w * 0.45, y - h * 0.02, w * 0.6, h * 0.08)
    k.floor_lamp(w * 0.335, y, h * 0.7)
    k.armchair(w * 0.52, y, w * 0.27, facing=1)
    k.side_table(w * 0.695, y, w * 0.1)
    k.teapot(w * 0.68, y + w * 0.09, w * 0.06)
    k.cup(w * 0.718, y + w * 0.09, w * 0.03)
    k.cat(w * 0.17, y - h * 0.03, w * 0.13)


def title(k, w, h):
    k.teapot(w * 0.36, h * 0.12, w * 0.3)
    k.cup(w * 0.66, h * 0.12, w * 0.15)
    k.smoke(w * 0.66, h * 0.12 + w * 0.1, h * 0.35, curl=1)
    k.line([(w * 0.08, h * 0.12), (w * 0.92, h * 0.12)], lw=0.8, amp=0.2)


def gentle(k, w, h):
    """Level opener 1: a kettle, a mug and a plate of biscuits on the table."""
    k.line([(w * 0.05, h * 0.12), (w * 0.95, h * 0.12)], lw=0.9, amp=0.2)
    k.kettle(w * 0.3, h * 0.12, h * 0.42)
    k.mug(w * 0.6, h * 0.12, h * 0.3)
    k.shape(k.arcpts(w * 0.8, h * 0.14, w * 0.11, h * 0.035, 0, 360, 30), lw=0.8, fill=Wt, amp=0)
    for i in range(4):
        k.circle(w * (0.75 + 0.033 * i), h * (0.18 + 0.02 * (i % 2)), h * 0.045, lw=0.6, fill=Wt)


def steady(k, w, h):
    """Level opener 2: armchair, lamp and a sleeping cat."""
    floor(k, w, h * 0.1)
    k.floor_lamp(w * 0.22, h * 0.1, h * 0.85)
    k.armchair(w * 0.5, h * 0.1, h * 0.62, facing=1)
    k.cat(w * 0.78, h * 0.1, h * 0.34)


def deep(k, w, h):
    """Level opener 3: candles, a stack of books and spectacles at night."""
    k.line([(w * 0.05, h * 0.1), (w * 0.95, h * 0.1)], lw=0.9, amp=0.2)
    k.books(w * 0.45, h * 0.1, w * 0.36, n=4)
    k.spectacles(w * 0.47, h * 0.1 + w * 0.36 * 0.16 * 4 + 4, w * 0.16)
    k.candle(w * 0.18, h * 0.1, h * 0.55)
    k.candle(w * 0.78, h * 0.1, h * 0.42)
    k.stars(w * 0.05, h * 0.75, w * 0.95, h * 0.98, n=10, rmax=2.2)


def solutions(k, w, h):
    k.notepad(w * 0.42, h * 0.12, h * 0.55, letters="Q U I E T")
    k.pencil(w * 0.55, h * 0.18, h * 0.75, ang=25)
    k.line([(w * 0.08, h * 0.1), (w * 0.92, h * 0.1)], lw=0.8, amp=0.2)


def thanks(k, w, h):
    k.line([(w * 0.08, h * 0.1), (w * 0.92, h * 0.1)], lw=0.8, amp=0.2)
    k.book(w * 0.42, h * 0.1, w * 0.4, open_=False)
    k.cup(w * 0.75, h * 0.1, w * 0.12)
    k.smoke(w * 0.75, h * 0.1 + w * 0.08, h * 0.35, curl=1)


def howto(k, w, h):
    k.line([(w * 0.08, h * 0.1), (w * 0.92, h * 0.1)], lw=0.8, amp=0.2)
    k.notepad(w * 0.35, h * 0.1, h * 0.55, letters="A B C")
    k.pencil(w * 0.5, h * 0.15, h * 0.7, ang=20)
    k.spectacles(w * 0.75, h * 0.2, w * 0.18)


# small corner vignettes for the diagram pages
def v_cup(k, w, h):
    k.cup(w * 0.5, h * 0.12, w * 0.45); k.smoke(w * 0.5, h * 0.12 + w * 0.28, h * 0.4, curl=1)
def v_book(k, w, h):
    k.book(w * 0.5, h * 0.25, w * 0.85, open_=True)
def v_candle(k, w, h):
    k.candle(w * 0.5, h * 0.08, h * 0.8)
def v_teapot(k, w, h):
    k.teapot(w * 0.45, h * 0.1, w * 0.7)
def v_cat(k, w, h):
    k.cat(w * 0.5, h * 0.12, w * 0.85)
def v_pencil(k, w, h):
    k.pencil(w * 0.12, h * 0.25, w * 0.85, ang=18)

VIGS = ["v_cup", "v_book", "v_candle", "v_teapot", "v_cat", "v_pencil"]
SPECS = {
    "cover-scene": (5.2, 4.0, cover_scene, 71),
    "title": (2.6, 1.6, title, 43),
    "howto": (2.6, 1.2, howto, 44),
    "gentle": (3.2, 1.8, gentle, 51),
    "steady": (3.2, 1.8, steady, 52),
    "deep": (3.2, 1.8, deep, 53),
    "solutions": (3.0, 1.6, solutions, 54),
    "thanks": (3.0, 1.6, thanks, 61),
    **{n: (0.9, 0.7, globals()[n], 90 + i) for i, n in enumerate(VIGS)},
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    for name, (wi, hi, fn, seed) in SPECS.items():
        if only and name not in only: continue
        render(os.path.join(OUT, name + ".png"), wi, hi, fn, seed=seed); print("drew", name)
