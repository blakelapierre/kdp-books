"""Black-and-white ink illustrations for Roots and Branches -> ../illustrations/*.png
Pure black line art on white at 300 DPI, drawn with the shared inkart house style (inkart.py) and the
home and garden motifs from earlier keepsakes (motifs.py, xmotifs.py). Trees in four seasons, a little
house under a big tree, roots, leaves, acorns, apples. No people in any scene.
Deterministic: same seeds -> same images. Run from src/: python3 illustrations.py"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, Wt, K, lerp
from motifs import (tree, grass, sun, cloud, birds, songbird, leaf, maple, acorn, apple, flower, daisy,
                    picket, heart, vase, basket, rocking_chair, mug2, teapot2)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")


def cottage(k, x, y, w, h=None):
    """Small cottage with a pitched roof, door and two windows; (x, y) bottom-left."""
    h = h or w * 0.62
    k.shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], lw=0.9, fill=Wt, amp=0.15)
    ov = w * 0.1
    k.shape([(x - ov, y + h), (x + w + ov, y + h), (x + w / 2, y + h + w * 0.42)], lw=0.9, fill=Wt, amp=0.15)
    # roof shingles
    for i in range(1, 4):
        yy = y + h + w * 0.42 * i / 4
        half = (w / 2 + ov) * (1 - i / 4)
        k.line([(x + w / 2 - half, yy), (x + w / 2 + half, yy)], lw=0.35, amp=0.1)
    dw = w * 0.2
    k.shape([(x + w / 2 - dw / 2, y), (x + w / 2 + dw / 2, y), (x + w / 2 + dw / 2, y + h * 0.62),
             (x + w / 2 - dw / 2, y + h * 0.62)], lw=0.7, fill=Wt, amp=0.1)
    k.shape(k.arcpts(x + w / 2 + dw * 0.28, y + h * 0.3, 0.9, 0.9, 0, 360, 10), lw=0.4, fill=K, amp=0)
    for wx in (x + w * 0.2, x + w * 0.8):
        ww = w * 0.18
        k.shape([(wx - ww / 2, y + h * 0.38), (wx + ww / 2, y + h * 0.38), (wx + ww / 2, y + h * 0.78),
                 (wx - ww / 2, y + h * 0.78)], lw=0.6, fill=Wt, amp=0.1)
        k.line([(wx, y + h * 0.38), (wx, y + h * 0.78)], lw=0.35, amp=0)
        k.line([(wx - ww / 2, y + h * 0.58), (wx + ww / 2, y + h * 0.58)], lw=0.35, amp=0)
    # chimney
    k.shape([(x + w * 0.72, y + h + w * 0.2), (x + w * 0.82, y + h + w * 0.2), (x + w * 0.82, y + h + w * 0.5),
             (x + w * 0.72, y + h + w * 0.5)], lw=0.6, fill=Wt, amp=0.1)


def roots(k, x, y, w, depth):
    """Roots spreading below ground line y."""
    for i, (dx, dd) in enumerate([(-0.45, 0.9), (-0.25, 0.6), (-0.08, 1.0), (0.1, 0.75), (0.28, 0.95), (0.46, 0.55)]):
        ex = x + dx * w
        ey = y - depth * dd
        k.line([(x + dx * w * 0.12, y), (x + dx * w * 0.5, y - depth * dd * 0.45), (ex, ey)], lw=0.9 - 0.05 * i, amp=0.25)
        k.line([(x + dx * w * 0.5, y - depth * dd * 0.45), (ex + dx * w * 0.25, ey + depth * 0.1)], lw=0.45, amp=0.2)


def ground(k, x0, x1, y):
    k.line([(x0, y), (x1, y)], lw=0.8, amp=0.3)


def big_tree_scene(k, w, h, kind="leafy", with_house=True):
    gy = h * 0.26
    ground(k, w * 0.04, w * 0.96, gy)
    roots(k, w * 0.5, gy, w * 0.8, h * 0.2)
    tree(k, w * 0.5, gy, h * 0.7, kind=kind)
    if with_house:
        cottage(k, w * 0.06, gy, w * 0.26)
    grass(k, w * 0.05, w * 0.95, gy, n=34, hmax=4)
    birds(k, [(w * 0.78, h * 0.86), (w * 0.86, h * 0.9), (w * 0.9, h * 0.82)], s=4)
    # fallen leaves / fruit
    for i in range(5):
        leaf(k, w * (0.2 + 0.15 * i), gy - h * 0.03 - (i % 2) * h * 0.02, h * 0.035, 20 * i, lw=0.35)


def cover_scene(k, w, h): big_tree_scene(k, w, h, "leafy", True)
def frontispiece(k, w, h): big_tree_scene(k, w, h, "blossom", True)


def half_title(k, w, h):
    tree(k, w * 0.5, h * 0.08, h * 0.86, kind="leafy")
    ground(k, w * 0.2, w * 0.8, h * 0.08)


def title_art(k, w, h):
    gy = h * 0.2
    ground(k, 0, w, gy)
    for x, kind, hh in [(0.14, "blossom", 0.62), (0.38, "leafy", 0.78), (0.62, "autumn", 0.74), (0.86, "bare", 0.6)]:
        tree(k, w * x, gy, h * hh, kind=kind)
    grass(k, 0, w, gy, n=30, hmax=3)


def belongs_art(k, w, h):
    gy = h * 0.22
    ground(k, w * 0.1, w * 0.9, gy)
    roots(k, w * 0.5, gy, w * 0.7, h * 0.18)
    tree(k, w * 0.5, gy, h * 0.74, kind="leafy")


def opener_tree(k, w, h):
    gy = h * 0.24
    ground(k, w * 0.05, w * 0.95, gy)
    roots(k, w * 0.5, gy, w * 0.85, h * 0.2)
    tree(k, w * 0.5, gy, h * 0.72, kind="leafy")
    grass(k, w * 0.06, w * 0.94, gy, n=30, hmax=4)


def opener_parents(k, w, h):
    gy = h * 0.2
    ground(k, w * 0.04, w * 0.96, gy)
    cottage(k, w * 0.3, gy, w * 0.4)
    tree(k, w * 0.12, gy, h * 0.62, kind="leafy")
    tree(k, w * 0.88, gy, h * 0.58, kind="blossom")
    picket(k, w * 0.02, w * 0.26, gy, h * 0.12)
    picket(k, w * 0.74, w * 0.98, gy, h * 0.12)
    sun(k, w * 0.5, h * 0.86, h * 0.07)


def opener_grandparents(k, w, h):
    gy = h * 0.18
    ground(k, w * 0.04, w * 0.96, gy)
    rocking_chair(k, w * 0.36, gy, w * 0.26)
    tree(k, w * 0.78, gy, h * 0.76, kind="autumn")
    mug2(k, w * 0.12, gy, h * 0.2)
    grass(k, w * 0.04, w * 0.96, gy, n=20, hmax=3)


def opener_elders(k, w, h):
    gy = h * 0.26
    ground(k, w * 0.04, w * 0.96, gy)
    roots(k, w * 0.5, gy, w * 0.9, h * 0.22)
    tree(k, w * 0.5, gy, h * 0.7, kind="bare")
    birds(k, [(w * 0.2, h * 0.84), (w * 0.28, h * 0.9)], s=4)


def opener_children(k, w, h):
    gy = h * 0.2
    ground(k, w * 0.04, w * 0.96, gy)
    tree(k, w * 0.3, gy, h * 0.76, kind="blossom")
    # saplings
    for x, hh in [(0.62, 0.34), (0.78, 0.26), (0.9, 0.2)]:
        tree(k, w * x, gy, h * hh, kind="leafy")
    grass(k, w * 0.04, w * 0.96, gy, n=30, hmax=4)
    sun(k, w * 0.84, h * 0.84, h * 0.07)


def opener_wider(k, w, h):
    gy = h * 0.2
    ground(k, w * 0.04, w * 0.96, gy)
    for x, kind, hh in [(0.18, "leafy", 0.62), (0.4, "blossom", 0.74), (0.62, "autumn", 0.7), (0.84, "leafy", 0.58)]:
        tree(k, w * x, gy, h * hh, kind=kind)
    grass(k, w * 0.04, w * 0.96, gy, n=30, hmax=4)


def opener_places(k, w, h):
    gy = h * 0.22
    # rolling hills
    k.line(k.arcpts(w * 0.25, gy - h * 0.1, w * 0.3, h * 0.22, 20, 160, 20), lw=0.7, amp=0.2)
    k.line(k.arcpts(w * 0.72, gy - h * 0.12, w * 0.34, h * 0.26, 20, 160, 20), lw=0.7, amp=0.2)
    ground(k, w * 0.02, w * 0.98, gy)
    cottage(k, w * 0.12, gy + h * 0.06, w * 0.2)
    tree(k, w * 0.5, gy, h * 0.6, kind="leafy")
    tree(k, w * 0.8, gy + h * 0.08, h * 0.42, kind="autumn")
    cloud(k, w * 0.3, h * 0.84, w * 0.2)
    birds(k, [(w * 0.62, h * 0.86), (w * 0.7, h * 0.9)], s=4)


def opener_traditions(k, w, h):
    gy = h * 0.2
    ground(k, w * 0.04, w * 0.96, gy)
    basket(k, w * 0.3, gy, w * 0.3)
    vase(k, w * 0.68, gy, h * 0.5)
    tree(k, w * 0.88, gy, h * 0.7, kind="autumn")
    apple(k, w * 0.12, gy + h * 0.05, h * 0.05)


def opener_stories(k, w, h):
    gy = h * 0.18
    ground(k, w * 0.04, w * 0.96, gy)
    k.books(w * 0.32, gy, w * 0.34, n=4)
    teapot2(k, w * 0.7, gy, w * 0.24)
    tree(k, w * 0.12, gy, h * 0.66, kind="leafy")


def opener_next(k, w, h):
    gy = h * 0.2
    ground(k, w * 0.04, w * 0.96, gy)
    tree(k, w * 0.28, gy, h * 0.74, kind="leafy")
    for x, hh in [(0.56, 0.36), (0.72, 0.28), (0.86, 0.2)]:
        tree(k, w * x, gy, h * hh, kind="blossom")
    sun(k, w * 0.8, h * 0.84, h * 0.07)
    grass(k, w * 0.04, w * 0.96, gy, n=30, hmax=4)


def thanks_art(k, w, h):
    gy = h * 0.22
    ground(k, w * 0.05, w * 0.95, gy)
    roots(k, w * 0.5, gy, w * 0.7, h * 0.18)
    tree(k, w * 0.5, gy, h * 0.74, kind="blossom")


def v_leaf(k, w, h): leaf(k, w * 0.5, h * 0.5, h * 0.7, 60, lw=0.6)
def v_maple(k, w, h): maple(k, w * 0.5, h * 0.5, h * 0.7, 15)
def v_acorn(k, w, h): acorn(k, w * 0.5, h * 0.2, h * 0.6)
def v_apple(k, w, h): apple(k, w * 0.5, h * 0.45, h * 0.32)
def v_bird(k, w, h):
    songbird(k, w * 0.5, h * 0.35, w * 0.2)
    k.line([(w * 0.1, h * 0.3), (w * 0.9, h * 0.32)], lw=1.2, amp=0.3)
def v_flowers(k, w, h):
    for x, r in [(0.3, 0.16), (0.5, 0.2), (0.7, 0.15)]:
        daisy(k, w * x, h * 0.62, h * r)
        k.line([(w * x, h * 0.62 - h * r), (w * x, h * 0.1)], lw=0.5, amp=0.2)
def v_sapling(k, w, h):
    ground(k, w * 0.15, w * 0.85, h * 0.12)
    tree(k, w * 0.5, h * 0.12, h * 0.8, kind="leafy")
def v_house(k, w, h):
    ground(k, w * 0.05, w * 0.95, h * 0.12)
    cottage(k, w * 0.22, h * 0.12, w * 0.56)
def v_heart(k, w, h): heart(k, w * 0.5, h * 0.5, h * 0.6)
def v_teapot(k, w, h): teapot2(k, w * 0.5, h * 0.12, w * 0.6)


VIGS = ["v-leaf", "v-maple", "v-acorn", "v-apple", "v-bird", "v-flowers", "v-sapling", "v-house", "v-heart", "v-teapot"]

JOBS = [
    ("cover-scene", 4.9, 4.4, cover_scene, 50),
    ("frontispiece", 4.5, 4.4, frontispiece, 2),
    ("half-title", 2.0, 1.6, half_title, 1),
    ("title", 4.2, 1.3, title_art, 3),
    ("belongs", 2.4, 2.4, belongs_art, 4),
    ("opener-1", 4.4, 4.2, opener_tree, 5),
    ("opener-2", 4.4, 4.2, opener_parents, 6),
    ("opener-3", 4.4, 4.2, opener_grandparents, 7),
    ("opener-4", 4.4, 4.2, opener_elders, 8),
    ("opener-5", 4.4, 4.2, opener_children, 9),
    ("opener-6", 4.4, 4.2, opener_wider, 10),
    ("opener-7", 4.4, 4.2, opener_places, 11),
    ("opener-8", 4.4, 4.2, opener_traditions, 12),
    ("opener-9", 4.4, 4.2, opener_stories, 13),
    ("opener-10", 4.4, 4.2, opener_next, 14),
    ("thanks", 3.2, 1.8, thanks_art, 15),
] + [(v, 1.3, 1.1, globals()[v.replace("-", "_")], 21 + i) for i, v in enumerate(VIGS)]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = set(sys.argv[1:])
    for name, wi, hi, fn, seed in JOBS:
        if only and name not in only: continue
        render(os.path.join(OUT, f"{name}.png"), wi, hi, fn, seed=seed, dpi=300)
        print("drew", name)
