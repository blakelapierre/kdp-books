"""Procedural B&W ink illustrations for The Little Mysteries of Juniper Lane."""
import math
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "illustrations")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from inkart import render, K, Wt
from cases import CASES


def magnifier(ink, x, y, r=16, ang=-40):
    """Draw a hand-drawn ink magnifying glass."""
    a = math.radians(ang)
    hx0, hy0 = x + r * math.cos(a), y + r * math.sin(a)
    hx1, hy1 = x + (r + 22) * math.cos(a), y + (r + 22) * math.sin(a)
    ink.line([(hx0, hy0), (hx1, hy1)], lw=3.2, amp=0.25)
    ink.circle(x, y, r, lw=1.6, fill=Wt)
    ink.circle(x, y, r * 0.78, lw=0.7, fill=Wt)
    # glint arc
    glint = ink.arcpts(x, y, r * 0.55, r * 0.55, 110, 160, n=10)
    ink.line(glint, lw=0.7, amp=0.1)


def jar(ink, x, y, w, h, label=None):
    ink.shape([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h * 0.78),
               (x + w * 0.36, y + h * 0.9), (x - w * 0.36, y + h * 0.9),
               (x - w / 2, y + h * 0.78)], lw=0.9, fill=Wt)
    ink.rect(x - w * 0.4, y + h * 0.9, w * 0.8, h * 0.14, lw=0.9, fill=Wt)
    ink.hatch([(x - w * 0.38, y + h * 0.9), (x + w * 0.38, y + h * 0.9),
               (x + w * 0.38, y + h * 1.04), (x - w * 0.38, y + h * 1.04)], angle=90, gap=2.5, lw=0.4)
    if label:
        ink.rect(x - w * 0.36, y + h * 0.28, w * 0.72, h * 0.32, lw=0.5, fill=Wt)
        ink.text(x, y + h * 0.37, label, size=6.5, font="Ink-Plex")


def awning(ink, x, y, w, h, stripes=6):
    ink.shape([(x, y), (x + w, y), (x + w - 4, y + h), (x + 4, y + h)], lw=0.9, fill=Wt)
    sw = w / stripes
    for i in range(stripes):
        x0 = x + i * sw
        if i % 2 == 0:
            ink.hatch([(x0, y), (x0 + sw, y), (x0 + sw, y + h), (x0, y + h)], angle=75, gap=2.0, lw=0.45)
        ink.line([(x0, y), (x0, y + h)], lw=0.55)


def tree_deciduous(ink, x, y, h):
    """Evergreen-style leafy market-town tree (no snow)."""
    ink.shape([(x - h * 0.06, y), (x + h * 0.06, y), (x + h * 0.04, y + h * 0.45), (x - h * 0.04, y + h * 0.45)], lw=0.8, fill=K)
    for dx, dy, r in [(-0.18, 0.58, 0.22), (0.18, 0.58, 0.22), (0.0, 0.74, 0.25), (-0.1, 0.68, 0.2), (0.1, 0.68, 0.2)]:
        ink.circle(x + dx * h, y + dy * h, r * h, lw=0.8, fill=Wt)
    ink.hatch([(x - h * 0.25, y + h * 0.42), (x + h * 0.25, y + h * 0.42),
               (x + h * 0.18, y + h * 0.68), (x - h * 0.18, y + h * 0.68)], angle=-50, gap=2.6, lw=0.35)


def bridge(ink, x0, x1, y, h=28):
    w = x1 - x0
    mid = (x0 + x1) / 2
    ink.shape([(x0, y), (x1, y), (x1, y + h), (x0, y + h)], lw=0.9, fill=Wt)
    arch = ink.arcpts(mid, y, w * 0.28, h * 0.65, 0, 180, n=24)
    ink.shape(arch + [(mid - w * 0.28, y)], lw=0.9, fill=Wt)
    ink.hatch(arch + [(mid - w * 0.28, y)], angle=0, gap=2.8, lw=0.4)
    ink.line([(x0, y + h + 6), (x1, y + h + 6)], lw=0.9)
    for i in range(7):
        px = x0 + (i + 0.5) * w / 7
        ink.line([(px, y + h), (px, y + h + 6)], lw=0.7)


def draw_cover_scene(ink, W, H):
    ink.frame(6, 6, W - 6, H - 6, corner_flakes=False)
    ink.clip_rect(8, 8, W - 8, H - 8)
    # Soft rolling inland valley hills
    ink.hills(8, W - 8, H * 0.48, amp=18, n=3, lw=0.8)
    ink.hills(8, W - 8, H * 0.40, amp=12, n=4, lw=0.7)
    # Distant trees
    for tx, th in [(36, 46), (62, 38), (W - 44, 48), (W - 72, 36)]:
        tree_deciduous(ink, tx, H * 0.40, th)
    # Market Square Clocktower (center-back)
    cx = W * 0.50
    ink.wall(cx - 26, H * 0.34, 52, 92, boards=False, lw=1.0)
    ink.roof(cx - 30, cx + 30, H * 0.34 + 92, H * 0.34 + 124, overhang=3, snow=0, lw=1.0)
    ink.clockface(cx, H * 0.34 + 66, 15, moon=False, roman=True)
    ink.window(cx - 8, H * 0.34 + 18, 16, 24, lit=True, arch=True)
    # Left shop: Finch's Bookshop
    ink.wall(26, H * 0.24, 96, 72, boards=True, gap=4.5, lw=0.95)
    ink.roof(22, 126, H * 0.24 + 72, H * 0.24 + 102, overhang=4, snow=0, lw=0.95)
    ink.chimney(38, H * 0.24 + 86, 14, 22, smoke=True)
    awning(ink, 34, H * 0.24 + 34, 54, 14, stripes=6)
    ink.window(38, H * 0.24 + 10, 46, 24, lit=True, arch=False)
    ink.rect(92, H * 0.24, 20, 38, lw=0.9, fill=Wt)
    # Right shop: Copper Kettle Bakery
    ink.wall(W - 122, H * 0.24, 96, 68, boards=True, gap=4.5, lw=0.95)
    ink.roof(W - 126, W - 22, H * 0.24 + 68, H * 0.24 + 98, overhang=4, snow=0, lw=0.95)
    ink.chimney(W - 52, H * 0.24 + 82, 14, 22, smoke=True)
    awning(ink, W - 114, H * 0.24 + 32, 52, 14, stripes=6)
    ink.window(W - 110, H * 0.24 + 10, 44, 22, lit=True, arch=False)
    ink.rect(W - 54, H * 0.24, 20, 36, lw=0.9, fill=Wt)
    # Cobblestone lane curving forward
    ink.ground(8, W - 8, H * 0.24, lw=0.9, drifts=2, ticks=False, depth=60)
    ink.line([(cx - 18, H * 0.34), (W * 0.22, 8)], lw=0.9)
    ink.line([(cx + 18, H * 0.34), (W * 0.78, 8)], lw=0.9)
    for row in range(6):
        ry = 14 + row * 11
        for k in range(7):
            rx = W * 0.26 + k * 24 + (row % 2) * 10
            if rx < W * 0.74:
                ink.rect(rx, ry, 14, 6, lw=0.45, fill=Wt)
    # Lamppost & cat
    ink.lamppost(W * 0.37, H * 0.20, 64)
    ink.cat(W * 0.65, H * 0.16, 22)
    ink.signpost(W * 0.16, H * 0.14, 42, text="JUNIPER")
    ink.unclip()


def draw_title_vignette(ink, W, H):
    ink.line([(14, 18), (W - 14, 18)], lw=0.8)
    ink.notepad(W * 0.26, 20, 44, letters="C L U E")
    ink.pencil(W * 0.36, 36, 46, ang=22)
    magnifier(ink, W * 0.56, 56, r=18, ang=-38)
    ink.cup(W * 0.78, 20, 26)


def draw_lane_map(ink, W, H):
    ink.frame(6, 6, W - 6, H - 6, corner_flakes=False)
    ink.text(W / 2, H - 24, "MAP OF JUNIPER LANE", size=11, font="Ink-Playfair")
    ink.line([(36, H - 30), (W - 36, H - 30)], lw=0.6)
    # Winding lane & stream
    ink.line([(W * 0.14, H * 0.68), (W * 0.50, H * 0.64), (W * 0.86, H * 0.68)], lw=1.2)
    ink.line([(W * 0.14, H * 0.62), (W * 0.50, H * 0.58), (W * 0.86, H * 0.62)], lw=1.2)
    # Stream at bottom
    for dy in (0, 6, 12):
        ink.line([(16, H * 0.22 + dy), (W * 0.35, H * 0.26 + dy), (W * 0.68, H * 0.20 + dy), (W - 16, H * 0.24 + dy)], lw=0.55)
    # Key landmarks
    ink.cottage(W * 0.16, H * 0.72, 46, 34)
    ink.text(W * 0.22, H * 0.70, "Finch's Books", size=6.5, font="Ink-Plex")
    ink.wall(W * 0.45, H * 0.72, 32, 46, boards=False, lw=0.9)
    ink.clockface(W * 0.45 + 16, H * 0.72 + 30, 9, moon=False, roman=False)
    ink.text(W * 0.50, H * 0.70, "Clocktower", size=6.5, font="Ink-Plex")
    ink.cottage(W * 0.72, H * 0.72, 46, 34)
    ink.text(W * 0.79, H * 0.70, "Copper Kettle", size=6.5, font="Ink-Plex")

    ink.cottage(W * 0.14, H * 0.44, 42, 30)
    ink.text(W * 0.20, H * 0.41, "Thistle & Thread", size=6.5, font="Ink-Plex")
    ink.cottage(W * 0.43, H * 0.44, 44, 30)
    ink.text(W * 0.50, H * 0.41, "Reading Room", size=6.5, font="Ink-Plex")
    ink.cottage(W * 0.72, H * 0.44, 44, 30)
    ink.text(W * 0.79, H * 0.41, "Briar Tea & Herbs", size=6.5, font="Ink-Plex")

    ink.bandstand(W * 0.22, H * 0.31, 42)
    ink.text(W * 0.22, H * 0.285, "Willow Green", size=6.5, font="Ink-Plex")
    bridge(ink, W * 0.42, W * 0.62, H * 0.18, h=18)
    ink.text(W * 0.52, H * 0.14, "Millbrook Bridge", size=6.5, font="Ink-Plex")
    ink.pond(W * 0.76, H * 0.12, 48)
    ink.text(W * 0.76, H * 0.08, "Millbrook Pond", size=6.5, font="Ink-Plex")
    # Compass rose
    cx, cy = W - 34, H - 56
    ink.circle(cx, cy, 12, lw=0.7)
    ink.line([(cx, cy - 15), (cx, cy + 15)], lw=0.7)
    ink.line([(cx - 15, cy), (cx + 15, cy)], lw=0.7)
    ink.text(cx, cy + 16, "N", size=7, font="Ink-Playfair")


def draw_opener_cases(ink, W, H):
    ink.line([(16, 18), (W - 16, 18)], lw=0.9)
    ink.lamppost(W * 0.20, 18, 86)
    ink.signpost(W * 0.50, 18, 68, text="JUNIPER LANE")
    ink.cottage(W * 0.68, 18, 64, 48)
    ink.cat(W * 0.34, 18, 22)


def draw_opener_hints(ink, W, H):
    ink.line([(16, 18), (W - 16, 18)], lw=0.8)
    ink.spectacles(W * 0.28, 42, 46)
    magnifier(ink, W * 0.56, 54, r=18, ang=-35)
    ink.book(W * 0.76, 22, 42, open_=True)


def draw_opener_solutions(ink, W, H):
    ink.line([(16, 18), (W - 16, 18)], lw=0.8)
    ink.key(W * 0.26, 46, 52, tag="SOLVED")
    ink.teapot(W * 0.58, 20, 48)
    ink.cup(W * 0.80, 20, 24)


def draw_endpiece(ink, W, H):
    ink.line([(14, 18), (W - 14, 18)], lw=0.8)
    ink.books(W * 0.24, 18, 44, n=3)
    ink.teapot(W * 0.52, 18, 44)
    ink.cat(W * 0.78, 18, 24)


def draw_case_scene(scene, seed):
    """Return a draw(ink, W, H) function tailored to each case's scene."""
    def fn(ink, W, H):
        ink.frame(4, 4, W - 4, H - 4, corner_flakes=False)
        ink.clip_rect(6, 6, W - 6, H - 6)
        ink.line([(10, 18), (W - 10, 18)], lw=0.8)
        if scene == "bakery_tin":
            ink.tin(W * 0.30, 18, 42, label="SCONES")
            ink.cake(W * 0.54, 18, 46)
            ink.teapot(W * 0.78, 18, 42)
            ink.garland(12, W - 12, H - 14, sag=10, swags=3)
        elif scene == "clocktower":
            ink.hills(6, W - 6, 36, amp=10, n=3)
            ink.wall(W * 0.42, 18, 48, 76, boards=False)
            ink.clockface(W * 0.42 + 24, 68, 15, moon=False, roman=True)
            ink.lamppost(W * 0.20, 18, 66)
            tree_deciduous(ink, W * 0.78, 18, 64)
        elif scene == "haberdashery":
            awning(ink, 24, H - 30, W - 48, 18, stripes=8)
            ink.side_table(W * 0.32, 18, 56)
            ink.cup(W * 0.30, 50, 20)
            ink.spool_x = W * 0.65
            ink.rect(W * 0.60, 24, 28, 36, lw=0.9, fill=Wt)
            ink.hatch([(W * 0.60, 30), (W * 0.60 + 28, 30), (W * 0.60 + 28, 54), (W * 0.60, 54)], angle=0, gap=2.5)
            ink.rect(W * 0.57, 18, 34, 6, lw=0.9, fill=Wt)
            ink.rect(W * 0.57, 60, 34, 6, lw=0.9, fill=Wt)
            magnifier(ink, W * 0.80, 54, r=14, ang=-45)
        elif scene == "seed_swap":
            ink.envelope(W * 0.24, 26, 46)
            ink.envelope(W * 0.46, 26, 46)
            jar(ink, W * 0.74, 18, 28, 44, label="SEEDS")
            ink.garland(12, W - 12, H - 14, sag=9, swags=3)
        elif scene == "market_hall":
            ink.wall(W * 0.18, 18, W * 0.64, 64, boards=True, gap=5)
            ink.desk_bell(W * 0.34, 22, 34)
            ink.key(W * 0.62, 46, 48, tag="HALL")
            ink.window(W * 0.46, 48, 24, 26, lit=True, arch=True)
        elif scene == "post_box":
            ink.envelope(W * 0.30, 28, 58)
            ink.pencil(W * 0.55, 42, 48, ang=18)
            ink.rect(W * 0.74, 18, 26, 62, lw=1.0, fill=Wt)
            ink.circle(W * 0.74 + 13, 80, 13, lw=1.0, fill=Wt)
            ink.rect(W * 0.74 + 5, 62, 16, 4, lw=0.7, fill=K)
        elif scene == "rainy_lane":
            ink.cottage(W * 0.14, 18, 58, 44)
            ink.lamppost(W * 0.50, 18, 68)
            ink.cottage(W * 0.66, 18, 58, 44)
            # diagonal rain lines
            for i in range(18):
                rx = 16 + i * 17
                ink.line([(rx, H - 10), (rx - 8, H - 30)], lw=0.45, amp=0.1)
        elif scene == "music_hall":
            ink.violin(W * 0.28, 20, 68, ang=-14)
            ink.book(W * 0.54, 26, 48, open_=True)
            ink.candle(W * 0.78, 18, 46)
            ink.garland(12, W - 12, H - 14, sag=8, swags=3)
        elif scene == "cobble_lane":
            ink.cottage(W * 0.10, 18, 54, 42)
            ink.cottage(W * 0.68, 18, 54, 42)
            # hopscotch squares in middle
            for k in range(5):
                ink.rect(W * 0.44, 18 + k * 12, 14, 11, lw=0.7, fill=Wt)
            ink.teapot(W * 0.44 + 7, 78, 20)
        elif scene == "jam_cellar":
            jar(ink, W * 0.24, 18, 30, 46, label="JAM")
            jar(ink, W * 0.44, 18, 30, 46, label="PLUM")
            ink.kettle(W * 0.72, 18, 48)
            ink.stairs(10, 18, 38, 56, steps=6, side=1)
        elif scene == "cricket_tea":
            tree_deciduous(ink, W * 0.18, 18, 66)
            ink.book(W * 0.46, 22, 52, open_=True)
            ink.teapot(W * 0.74, 18, 40)
            ink.cup(W * 0.86, 18, 20)
        elif scene == "bandstand":
            ink.hills(6, W - 6, 30, amp=8, n=3)
            ink.bandstand(W * 0.46, 18, 72)
            tree_deciduous(ink, W * 0.16, 18, 58)
            ink.bench(W * 0.74, 18, 46)
        elif scene == "tea_shop":
            ink.teapot(W * 0.28, 18, 48)
            ink.cup(W * 0.48, 18, 26)
            ink.tin(W * 0.68, 18, 36, label="MINT")
            ink.cat(W * 0.84, 18, 24)
        elif scene == "garden_table":
            ink.side_table(W * 0.44, 18, 66)
            jar(ink, W * 0.44, 50, 24, 34, label="LEMON")
            ink.cup(W * 0.64, 18, 22)
            tree_deciduous(ink, W * 0.18, 18, 64)
            tree_deciduous(ink, W * 0.82, 18, 60)
        elif scene == "stone_bridge":
            bridge(ink, W * 0.22, W * 0.78, 18, h=38)
            tree_deciduous(ink, W * 0.12, 18, 58)
            tree_deciduous(ink, W * 0.88, 18, 56)
            ink.garland(W * 0.36, W * 0.64, 44, sag=8, swags=1)
        elif scene == "bakery_counter":
            jar(ink, W * 0.28, 18, 30, 46, label="SUGAR")
            ink.cake(W * 0.54, 18, 48)
            ink.notepad(W * 0.78, 22, 38, letters="R E C")
        elif scene == "reading_room":
            ink.bookshelf(W * 0.14, 18, 68, 72, shelves=3)
            ink.armchair(W * 0.52, 18, 48, facing=1)
            ink.floor_lamp(W * 0.72, 18, 68)
            ink.books(W * 0.84, 18, 36, n=3)
        elif scene == "willow_green":
            tree_deciduous(ink, W * 0.34, 18, 72)
            ink.bench(W * 0.60, 18, 52)
            ink.circle(W * 0.78, 44, 10, lw=0.9, fill=Wt)
            ink.circle(W * 0.78, 44, 4, lw=0.6, fill=Wt)
        elif scene == "apple_orchard":
            tree_deciduous(ink, W * 0.20, 18, 68)
            ink.cake(W * 0.50, 18, 48)
            jar(ink, W * 0.76, 18, 30, 44, label="CIDER")
        elif scene == "market_roof":
            ink.roof(W * 0.18, W * 0.82, 24, 62, overhang=6, snow=0)
            ink.line([(W * 0.50, 62), (W * 0.50, 88)], lw=1.1)
            ink.line([(W * 0.42, 82), (W * 0.58, 82)], lw=0.9)
            ink.lantern(W * 0.62, 54, 24)
        elif scene == "quilt_show":
            ink.rect(W * 0.16, 22, 64, 58, lw=0.9, fill=Wt)
            for r in range(3):
                for c in range(3):
                    qx, qy = W * 0.16 + c * 21, 22 + r * 19
                    ink.rect(qx, qy, 21, 19, lw=0.5, fill=Wt)
                    if (r + c) % 2 == 0:
                        ink.star5(qx + 10.5, qy + 9.5, 6, fill=Wt, lw=0.5)
            ink.envelope(W * 0.58, 28, 52)
            ink.teapot(W * 0.82, 18, 38)
        elif scene == "book_cellar":
            ink.stairs(14, 18, 54, 64, steps=7, side=1)
            ink.books(W * 0.48, 18, 46, n=4)
            ink.lantern(W * 0.76, 18, 42)
        elif scene == "harvest_supper":
            ink.side_table(W * 0.42, 18, 72)
            ink.candle(W * 0.24, 18, 44)
            ink.mug(W * 0.68, 18, 26)
            ink.garland(12, W - 12, H - 14, sag=9, swags=3)
        elif scene == "market_square":
            ink.bench(W * 0.26, 18, 52)
            ink.lamppost(W * 0.52, 18, 68)
            ink.cottage(W * 0.66, 18, 58, 46)
        elif scene == "station_lane":
            ink.rails(10, W - 10, 22, ties=True)
            ink.station(W * 0.26, 26, 92, 48, name="HALT")
            ink.signal(W * 0.78, 22, 62)
        elif scene == "knitting_circle":
            ink.cup(W * 0.26, 18, 26)
            ink.circle(W * 0.52, 34, 16, lw=0.9, fill=Wt)
            ink.hatch([(W * 0.52 - 14, 20), (W * 0.52 + 14, 20), (W * 0.52 + 14, 48), (W * 0.52 - 14, 48)], angle=-35, gap=3.0)
            ink.line([(W * 0.40, 20), (W * 0.66, 56)], lw=1.1)
            ink.line([(W * 0.64, 20), (W * 0.38, 56)], lw=1.1)
            ink.candle(W * 0.78, 18, 42)
        elif scene == "soup_social":
            ink.kettle(W * 0.30, 18, 52)
            ink.mug(W * 0.56, 18, 28)
            ink.mug(W * 0.74, 18, 28)
            ink.garland(12, W - 12, H - 14, sag=8, swags=3)
        elif scene == "skating_pond":
            ink.pond(W * 0.46, 18, 110)
            ink.skate(W * 0.24, 34, 34, facing=1)
            ink.skate(W * 0.76, 34, 34, facing=-1)
            ink.pine(W * 0.14, 26, 52, snow=True)
            ink.pine(W * 0.86, 26, 52, snow=True)
        elif scene == "snowy_lane":
            ink.cottage(W * 0.18, 18, 62, 46)
            ink.lamppost(W * 0.52, 18, 66)
            ink.footprints([(W * 0.42, 22), (W * 0.56, 24), (W * 0.70, 22), (W * 0.82, 24)], size=2.2)
            ink.snowfall(10, 42, W - 10, H - 10, n=26)
        elif scene == "bookshop":
            ink.bookshelf(W * 0.16, 18, 62, 68, shelves=3)
            ink.signpost(W * 0.50, 18, 56, text="FINCH'S")
            ink.books(W * 0.76, 18, 44, n=3)
        elif scene == "greenhouse":
            ink.wall(W * 0.24, 18, 96, 44, boards=False)
            ink.roof(W * 0.22, W * 0.24 + 98, 62, 82, overhang=3, snow=0)
            for k in range(4):
                ink.window(W * 0.24 + 8 + k * 21, 24, 16, 32, lit=True, arch=False)
            tree_deciduous(ink, W * 0.82, 18, 58)
        else:
            ink.cottage(W * 0.34, 18, 64, 48)
            magnifier(ink, W * 0.72, 48, r=16)
        ink.unclip()
    return fn


def main():
    os.makedirs(OUT, exist_ok=True)
    render(os.path.join(OUT, "cover-scene.png"), 4.6, 3.3, draw_cover_scene, seed=101)
    render(os.path.join(OUT, "title-vignette.png"), 2.6, 1.35, draw_title_vignette, seed=102)
    render(os.path.join(OUT, "lane-map.png"), 4.4, 4.9, draw_lane_map, seed=103)
    render(os.path.join(OUT, "opener-cases.png"), 3.4, 1.85, draw_opener_cases, seed=104)
    render(os.path.join(OUT, "opener-hints.png"), 2.8, 1.45, draw_opener_hints, seed=105)
    render(os.path.join(OUT, "opener-solutions.png"), 2.8, 1.45, draw_opener_solutions, seed=106)
    render(os.path.join(OUT, "endpiece.png"), 2.6, 1.35, draw_endpiece, seed=107)
    for c in CASES:
        n = c["number"]
        render(
            os.path.join(OUT, f"case-{n:02d}.png"),
            4.5, 1.45,
            draw_case_scene(c["scene"], seed=200 + n),
            seed=200 + n,
        )
    print(f"Rendered {7 + len(CASES)} B&W ink illustrations to {OUT}")


if __name__ == "__main__":
    main()
