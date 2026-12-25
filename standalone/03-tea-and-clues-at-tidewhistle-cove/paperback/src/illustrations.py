"""Black-and-white ink illustrations for the paperback of Tea and Clues at Tidewhistle Cove
-> ../illustrations/*.png (300 DPI, pure black line art on white, deterministic).
Drawn with the same inkart kit the other repo books use (copied from standalone/11).
Run from src/: python3 illustrations.py [names]"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inkart import render, Wt, K, lerp
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "illustrations")


# ------------------------------------------------------------------ seaside pieces
def frame(k, w, h, m=3):
    c = k.c; c.setStrokeColor(K)
    c.setLineWidth(1.2); c.rect(m, m, w - 2 * m, h - 2 * m, stroke=1, fill=0)
    c.setLineWidth(0.4); c.rect(m + 3, m + 3, w - 2 * m - 6, h - 2 * m - 6, stroke=1, fill=0)


def gull(k, x, y, s, f=1):
    k.line([(x - s, y), (x - s * 0.5, y + s * 0.35), (x, y)], lw=0.7, amp=0.1)
    k.line([(x, y), (x + s * 0.5, y + s * 0.35), (x + s, y)], lw=0.7, amp=0.1)


def cloud(k, x, y, s):
    pts = []
    for (u, v, r) in [(-0.5, 0, 0.28), (-0.15, 0.18, 0.36), (0.25, 0.12, 0.3), (0.55, 0, 0.22)]:
        pts += k.arcpts(x + u * s, y + v * s, r * s, r * s * 0.8, 20, 200, 10)
    k.line([(x - 0.75 * s, y), (x + 0.75 * s, y)], lw=0.6, amp=0.1)
    for (u, v, r) in [(-0.5, 0, 0.28), (-0.15, 0.18, 0.36), (0.25, 0.12, 0.3), (0.55, 0, 0.22)]:
        k.line(k.arcpts(x + u * s, y + v * s, r * s, r * s * 0.8, 10, 190, 10), lw=0.6, amp=0.1)


def sea(k, x0, x1, y0, y1, rows=5):
    """Horizontal ripple lines between y0 (bottom) and y1 (top)."""
    for i in range(rows):
        y = lerp(y0, y1, (i + 0.5) / rows)
        x = x0 + (i % 2) * 9
        while x < x1 - 6:
            L = min(k.r.uniform(8, 22), x1 - x)
            k.line([(x, y), (x + L, y + 0.6)], lw=0.45, amp=0.25)
            x += L + k.r.uniform(8, 18)


def waves_edge(k, x0, x1, y):
    x = x0
    while x < x1 - 4:
        k.line(k.arcpts(x + 5, y, 5, 2.6, 0, 180, 8), lw=0.6, amp=0.1); x += 10


def lighthouse(k, x, y, h):
    w = h * 0.34
    body = [(x - w / 2, y), (x + w / 2, y), (x + w * 0.36, y + h * 0.78), (x - w * 0.36, y + h * 0.78)]
    k.shape(body, lw=0.9, fill=Wt, amp=0.1)
    for b in range(3):
        yb = y + h * (0.12 + b * 0.24)
        t0 = (yb - y) / (h * 0.78); t1 = (yb + h * 0.11 - y) / (h * 0.78)
        wl0 = lerp(w / 2, w * 0.36, t0); wl1 = lerp(w / 2, w * 0.36, t1)
        band = [(x - wl0, yb), (x + wl0, yb), (x + wl1, yb + h * 0.11), (x - wl1, yb + h * 0.11)]
        k.shape(band, lw=0.5, fill=K if b % 2 == 0 else Wt, amp=0)
    k.rect(x - w * 0.42, y + h * 0.78, w * 0.84, h * 0.13, lw=0.8)
    for i in range(3): k.line([(x - w * 0.3 + i * w * 0.3, y + h * 0.79), (x - w * 0.3 + i * w * 0.3, y + h * 0.9)], lw=0.4, amp=0)
    k.shape([(x - w * 0.5, y + h * 0.91), (x + w * 0.5, y + h * 0.91), (x, y + h)], lw=0.8, fill=K, amp=0)
    k.shape([(x - w * 0.12, y), (x + w * 0.12, y), (x + w * 0.12, y + h * 0.1), (x - w * 0.12, y + h * 0.1)], lw=0.6, fill=K, amp=0)


def cottage(k, x, y, w, h, roof_dark=False, door=0.4, windows=2, chimney=True, sign=None, stone=False):
    """A harbour cottage. (x, y) bottom-left of the wall."""
    wall_h = h * 0.62
    k.rect(x, y, w, wall_h, lw=0.9)
    if stone:
        for r in range(int(wall_h / 5)):
            yy = y + 3 + r * 5
            xx = x + (3 if r % 2 else 8)
            while xx < x + w - 2:
                k.line([(xx, yy), (xx + 4, yy)], lw=0.3, amp=0); xx += 11
    roof = [(x - 3, y + wall_h), (x + w + 3, y + wall_h), (x + w * 0.5, y + h)]
    k.shape(roof, lw=0.9, fill=K if roof_dark else Wt, amp=0.1)
    if not roof_dark:
        for i in range(1, 4):
            t = i / 4
            k.line([(lerp(x + w * 0.5, x - 3, t), lerp(y + h, y + wall_h, t)), (lerp(x + w * 0.5, x + w + 3, t), lerp(y + h, y + wall_h, t))], lw=0.3, amp=0.1)
    if chimney:
        cx = x + w * 0.75
        k.rect(cx, y + h * 0.72, w * 0.1, h * 0.24, lw=0.8)
        k.smoke(cx + w * 0.05, y + h * 0.98, h * 0.25, curl=1)
    dw = w * 0.2; dx = x + w * door
    k.shape([(dx, y), (dx + dw, y), (dx + dw, y + wall_h * 0.62), (dx, y + wall_h * 0.62)], lw=0.7, fill=K, amp=0)
    k.circle(dx + dw * 0.8, y + wall_h * 0.3, 0.7, lw=0.3, fill=Wt)
    for i in range(windows):
        wx = x + w * (0.1 + 0.62 * i) if windows == 2 else x + w * 0.12
        if windows == 2 and i == 0 and dx < wx + w * 0.22 and dx + dw > wx: wx = x + w * 0.08
        if windows == 2 and i == 1: wx = x + w * 0.7
        k.window(wx, y + wall_h * 0.42, w * 0.2, wall_h * 0.36, lit=False)
    if sign:
        sw = w * 0.8; sx = x + w * 0.1; sy = y + wall_h * 0.8
        k.rect(sx, sy, sw, wall_h * 0.18, lw=0.7)
        k.text(sx + sw / 2, sy + wall_h * 0.04, sign, size=min(wall_h * 0.12, sw / max(4, len(sign)) * 1.5), font="Ink-Playfair")


def boat(k, x, y, w, sail=False, f=1):
    h = w * 0.28
    hull = [(x - w / 2, y + h), (x + w / 2, y + h), (x + w * 0.36, y), (x - w * 0.36, y)]
    k.shape(hull, lw=0.9, fill=Wt, amp=0.1)
    k.line([(x - w * 0.46, y + h * 0.6), (x + w * 0.46, y + h * 0.6)], lw=0.4, amp=0)
    if sail:
        k.line([(x, y + h), (x, y + w * 0.95)], lw=0.8, amp=0)
        k.shape([(x + f * 1.5, y + h * 1.3), (x + f * w * 0.42, y + h * 1.2), (x + f * 1.5, y + w * 0.9)], lw=0.7, fill=Wt, amp=0.1)
        k.line([(x + f * w * 0.1, y + h * 1.6), (x + f * w * 0.3, y + h * 1.5)], lw=0.3, amp=0)


def buoy(k, x, y, h):
    k.shape([(x - h * 0.22, y), (x + h * 0.22, y), (x + h * 0.12, y + h * 0.8), (x - h * 0.12, y + h * 0.8)], lw=0.7, fill=Wt, amp=0)
    k.line([(x - h * 0.18, y + h * 0.4), (x + h * 0.18, y + h * 0.4)], lw=0.5, amp=0)
    k.circle(x, y + h * 0.88, h * 0.08, lw=0.5, fill=Wt)


def teacup_q(k, x, y, w, steam=True):
    """Teacup on a saucer, steam curling into a question mark."""
    k.cup(x, y, w)
    if steam:
        top = y + w * 0.55
        k.line([(x - w * 0.12, top + 3), (x - w * 0.18, top + 9), (x - w * 0.1, top + 14)], lw=0.6, amp=0.1)
        qx, qy = x + w * 0.08, top + 22
        k.line(k.arcpts(qx, qy, w * 0.1, w * 0.09, 200, 380, 14), lw=0.9, amp=0.1)
        k.line([(qx + w * 0.1, qy - w * 0.02), (qx, qy - w * 0.12)], lw=0.9, amp=0.1)
        k.circle(qx, qy - w * 0.2, 1.1, lw=0.4, fill=K)


def dome(k, x, y, w, cloth=True, empty=False, cake=True):
    """Cake under a glass dome; cloth draped over the top."""
    h = w * 0.75
    k.shape(k.arcpts(x, y, w * 0.6, w * 0.07, 0, 360, 24), lw=0.7, fill=Wt, amp=0)
    if cake and not empty:
        k.shape([(x - w * 0.32, y + 1), (x + w * 0.32, y + 1), (x + w * 0.32, y + h * 0.42), (x - w * 0.32, y + h * 0.42)], lw=0.6, fill=Wt, amp=0)
        k.line([(x - w * 0.32, y + h * 0.24), (x + w * 0.32, y + h * 0.24)], lw=0.4, amp=0)
    if empty:
        for i in range(4): k.circle(x - w * 0.15 + i * w * 0.1, y + 2.2, 0.7, lw=0.3, fill=K)
    pts = k.arcpts(x, y + 1, w * 0.45, h, 0, 180, 24)
    k.shape(pts + [(x - w * 0.45, y + 1)], lw=0.8, fill=None, amp=0)
    k.circle(x, y + h + 2.5, 1.6, lw=0.6, fill=Wt)
    if cloth:
        cl = [(x - w * 0.5, y + h * 0.55)] + k.arcpts(x, y + 1, w * 0.5, h + 3, 35, 145, 18) + [(x + w * 0.5, y + h * 0.55), (x + w * 0.42, y + h * 0.5)]
        k.line([(x - w * 0.5, y + h * 0.55)] + k.arcpts(x, y + 1, w * 0.5, h + 3, 35, 145, 18)[::-1] + [(x + w * 0.5, y + h * 0.55)], lw=0.7, amp=0.2)
        for i in range(5):
            a = math.radians(45 + i * 22)
            k.line([(x + w * 0.5 * math.cos(a), y + 1 + (h + 3) * math.sin(a)), (x + w * 0.42 * math.cos(a), y + 1 + h * 0.62 * math.sin(a) - 2)], lw=0.3, amp=0)


def table(k, x0, x1, y, legs=True, depth=5):
    k.rect(x0, y - depth, x1 - x0, depth, lw=0.8)
    if legs:
        for xx in (x0 + 8, x1 - 8): k.line([(xx, y - depth), (xx, y - depth - 26)], lw=1.0, amp=0)


def bunting(k, x0, x1, y, n=9, sag=8):
    pts = [(lerp(x0, x1, i / 30), y - sag * math.sin(math.pi * i / 30)) for i in range(31)]
    k.line(pts, lw=0.5, amp=0)
    for i in range(n):
        t = (i + 0.5) / n; x = lerp(x0, x1, t); yy = y - sag * math.sin(math.pi * t)
        k.shape([(x - 3.5, yy), (x + 3.5, yy), (x, yy - 8)], lw=0.5, fill=K if i % 2 else Wt, amp=0)


def glass_jug(k, x, y, w):
    h = w * 1.3
    k.shape([(x - w * 0.42, y), (x + w * 0.42, y), (x + w * 0.5, y + h * 0.85), (x + w * 0.3, y + h), (x - w * 0.4, y + h), (x - w * 0.5, y + h * 0.85)], lw=0.9, fill=Wt, amp=0)
    k.c.setLineWidth(0.8); k.c.arc(x + w * 0.35, y + h * 0.35, x + w * 0.8, y + h * 0.85, -80, 80)
    k.line([(x - w * 0.45, y + h * 0.55), (x + w * 0.47, y + h * 0.55)], lw=0.5, amp=0)
    for (u, v) in [(-0.2, 0.2), (0.1, 0.3), (-0.05, 0.08)]: k.circle(x + u * w, y + v * h, w * 0.09, lw=0.5, fill=Wt)
    k.line([(x - w * 0.25, y + h * 0.1), (x - w * 0.25, y + h * 0.45)], lw=0.4, amp=0)


def tumbler(k, x, y, w, ice=True):
    h = w * 1.25
    k.shape([(x - w * 0.42, y + h), (x - w * 0.36, y), (x + w * 0.36, y), (x + w * 0.42, y + h)], lw=0.8, fill=Wt, amp=0)
    k.line([(x - w * 0.4, y + h * 0.82), (x + w * 0.4, y + h * 0.82)], lw=0.4, amp=0)
    if ice:
        for (u, v, a) in [(-0.15, 0.62, 10), (0.12, 0.66, -15), (0.0, 0.45, 5)]:
            s = w * 0.2
            k.rect(x + u * w - s / 2, y + v * h - s / 2, s, s, lw=0.5)


def locket(k, x, y, s):
    k.line(k.arcpts(x, y + s * 0.9, s * 0.7, s * 0.9, 200, 340, 14), lw=0.5, amp=0.1)
    q = k.arcpts(x, y, s * 0.55, s * 0.62, 0, 360, 24)
    k.shape(q, lw=0.8, fill=Wt, amp=0)
    k.circle(x, y + s * 0.7, s * 0.12, lw=0.5, fill=Wt)
    k.sparkle(x + s * 0.8, y + s * 0.6, s * 0.25)


def deckchair(k, x, y, w):
    k.line([(x - w * 0.45, y), (x + w * 0.3, y + w * 0.75)], lw=1.0, amp=0)
    k.line([(x + w * 0.45, y), (x - w * 0.25, y + w * 0.5)], lw=1.0, amp=0)
    k.line([(x - w * 0.22, y + w * 0.47), (x + w * 0.27, y + w * 0.7)], lw=2.2, amp=0)
    k.line([(x - w * 0.1, y + w * 0.2), (x + w * 0.38, y + w * 0.1)], lw=2.0, amp=0)


def bookshelf(k, x, y, w, h, shelves=4):
    k.rect(x, y, w, h, lw=1.0)
    for s in range(1, shelves):
        yy = y + h * s / shelves; k.line([(x, yy), (x + w, yy)], lw=0.8, amp=0)
    for s in range(shelves):
        yy = y + h * s / shelves + 1.2; xx = x + 2; sh = h / shelves - 3
        while xx < x + w - 5:
            bw = k.r.uniform(3, 6); bh = sh * k.r.uniform(0.75, 1.0)
            if k.r.random() < 0.15:
                k.line([(xx, yy), (xx + bw + 2, yy + bh)], lw=0.7, amp=0); xx += bw + 3; continue
            k.rect(xx, yy, bw, bh, lw=0.5)
            if k.r.random() < 0.3: k.line([(xx + 1, yy + bh * 0.7), (xx + bw - 1, yy + bh * 0.7)], lw=0.3, amp=0)
            xx += bw + 0.6


def display_case(k, x, y, w, h):
    k.rect(x, y, w, h * 0.25, lw=0.9)
    k.hatch([(x, y), (x + w, y), (x + w, y + h * 0.25), (x, y + h * 0.25)], angle=60, gap=2.0, lw=0.3)
    k.rect(x + 2, y + h * 0.25, w - 4, h * 0.75, lw=0.8)
    k.line([(x + w * 0.2, y + h * 0.3), (x + w * 0.45, y + h * 0.95)], lw=0.4, amp=0)
    k.line([(x + w * 0.3, y + h * 0.3), (x + w * 0.5, y + h * 0.8)], lw=0.3, amp=0)


def book_standing(k, x, y, w, h):
    k.rect(x - w / 2, y, w, h, lw=0.9)
    k.line([(x - w / 2 + 2.5, y), (x - w / 2 + 2.5, y + h)], lw=0.5, amp=0)
    k.rect(x - w * 0.28, y + h * 0.55, w * 0.62, h * 0.28, lw=0.5)
    # little puffin on the cover
    px, py = x + w * 0.03, y + h * 0.66
    k.shape(k.arcpts(px, py, w * 0.1, h * 0.08, 0, 360, 14), lw=0.4, fill=K, amp=0)
    k.shape([(px + w * 0.08, py + h * 0.02), (px + w * 0.16, py), (px + w * 0.08, py - h * 0.02)], lw=0.3, fill=Wt, amp=0)
    k.line([(x - w * 0.25, y + h * 0.4), (x + w * 0.35, y + h * 0.4)], lw=0.4, amp=0)
    k.line([(x - w * 0.2, y + h * 0.32), (x + w * 0.3, y + h * 0.32)], lw=0.3, amp=0)


def umbrella_stand(k, x, y, w, h):
    k.shape([(x - w * 0.4, y), (x + w * 0.4, y), (x + w * 0.5, y + h), (x - w * 0.5, y + h)], lw=0.8, fill=Wt, amp=0)
    k.line([(x - w * 0.1, y + h), (x - w * 0.25, y + h * 2.2)], lw=0.9, amp=0)
    k.line([(x + w * 0.15, y + h), (x + w * 0.3, y + h * 2.0)], lw=0.9, amp=0)
    k.line(k.arcpts(x - w * 0.33, y + h * 2.2, w * 0.1, w * 0.12, 180, 360, 8), lw=0.8, amp=0)


def blackboard(k, x, y, w, h, lines=()):
    k.rect(x - w / 2 - 3, y - 3, w + 6, h + 6, lw=0.9)
    k.rect(x - w / 2, y, w, h, lw=0.6, fill=K)
    for i, t in enumerate(lines):
        k.text(x, y + h - (i + 1) * h / (len(lines) + 0.4), t, size=h / (len(lines) + 1) * 0.55, font="Ink-Crimson", color=Wt)
    for xx in (x - w * 0.4, x + w * 0.4): k.line([(xx, y - 3), (xx - 2, y - 16)], lw=1.0, amp=0)


def compass(k, x, y, r):
    k.circle(x, y, r, lw=1.0, fill=Wt); k.circle(x, y, r * 0.82, lw=0.5, fill=Wt)
    for i in range(8):
        a = math.pi * i / 4
        k.line([(x + r * 0.66 * math.cos(a), y + r * 0.66 * math.sin(a)), (x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a))], lw=0.4, amp=0)
    k.shape([(x, y + r * 0.7), (x + r * 0.16, y), (x, y - r * 0.7), (x - r * 0.16, y)], lw=0.6, fill=Wt, amp=0)
    k.shape([(x, y + r * 0.7), (x + r * 0.16, y), (x - r * 0.16, y)], lw=0.5, fill=K, amp=0)
    k.circle(x, y, r * 0.07, lw=0.4, fill=K)
    k.text(x, y + r * 0.42, "N", size=r * 0.3, font="Ink-Playfair")
    k.circle(x, y + r * 1.08, r * 0.12, lw=0.6, fill=Wt)


def bucket(k, x, y, w):
    h = w * 0.9
    k.shape([(x - w * 0.38, y), (x + w * 0.38, y), (x + w * 0.5, y + h), (x - w * 0.5, y + h)], lw=0.8, fill=Wt, amp=0)
    k.line(k.arcpts(x, y + h, w * 0.5, w * 0.45, 0, 180, 12), lw=0.6, amp=0)
    k.line([(x - w * 0.47, y + h * 0.75), (x + w * 0.47, y + h * 0.75)], lw=0.4, amp=0)


def shed(k, x, y, w, h):
    k.wall(x, y, w, h * 0.7, gap=3.2)
    k.shape([(x - 4, y + h * 0.7), (x + w + 4, y + h * 0.62), (x + w + 4, y + h * 0.72), (x - 4, y + h * 0.82)], lw=0.8, fill=Wt, amp=0.1)
    k.rect(x + w * 0.3, y, w * 0.4, h * 0.55, lw=0.8)
    k.line([(x + w * 0.3, y), (x + w * 0.7, y + h * 0.55)], lw=0.6, amp=0)
    k.window(x + w * 0.06, y + h * 0.32, w * 0.18, h * 0.22, lit=False)


def marrow(k, x, y, w):
    h = w * 0.36
    q = k.arcpts(x, y + h * 0.5, w / 2, h / 2, 0, 360, 30)
    k.shape(q, lw=0.9, fill=Wt, amp=0.2)
    for u in (-0.3, -0.1, 0.1, 0.3):
        k.line(k.arcpts(x + u * w, y + h * 0.5, w * 0.08, h * 0.46, 250, 290, 6) , lw=0.35, amp=0)
        k.line([(x + u * w - w * 0.03, y + h * 0.9), (x + u * w - w * 0.03, y + h * 0.1)], lw=0.35, amp=0.2)
    k.line([(x - w * 0.5, y + h * 0.55), (x - w * 0.6, y + h * 0.8), (x - w * 0.55, y + h * 0.95)], lw=0.9, amp=0)


def straw(k, x, y, w):
    for i in range(26):
        sx = x + k.r.uniform(-w / 2, w / 2); sy = y + k.r.uniform(0, w * 0.12)
        a = k.r.uniform(-0.5, 0.5); L = k.r.uniform(5, 11)
        k.line([(sx, sy), (sx + L * math.cos(a), sy + L * math.sin(a))], lw=0.35, amp=0)


def rosette_prize(k, x, y, r):
    for i in range(12):
        a = 2 * math.pi * i / 12
        k.shape(k.arcpts(x + r * 0.75 * math.cos(a), y + r * 0.75 * math.sin(a), r * 0.3, r * 0.3, 0, 360, 10), lw=0.4, fill=Wt, amp=0)
    k.circle(x, y, r * 0.62, lw=0.8, fill=Wt); k.circle(x, y, r * 0.45, lw=0.4, fill=Wt)
    k.star5(x, y, r * 0.32, fill=K, lw=0.4)
    for sx in (-1, 1): k.shape([(x + sx * r * 0.15, y - r * 0.55), (x + sx * r * 0.5, y - r * 1.6), (x + sx * r * 0.2, y - r * 1.45), (x + sx * r * 0.05, y - r * 1.7), (x, y - r * 0.6)], lw=0.5, fill=Wt, amp=0)


def fence(k, x0, x1, y, h, gap=9):
    x = x0
    while x < x1:
        k.shape([(x, y), (x + 5, y), (x + 5, y + h - 3), (x + 2.5, y + h), (x, y + h - 3)], lw=0.6, fill=Wt, amp=0); x += gap
    for yy in (y + h * 0.3, y + h * 0.75): k.line([(x0, yy), (x1, yy)], lw=0.6, amp=0.1)


def postbox(k, x, y, h):
    w = h * 0.42
    k.rect(x - w / 2, y, w, h * 0.85, lw=0.9)
    k.shape(k.arcpts(x, y + h * 0.85, w / 2, h * 0.15, 0, 180, 12), lw=0.9, fill=Wt, amp=0)
    k.rect(x - w * 0.32, y + h * 0.62, w * 0.64, h * 0.07, lw=0.5, fill=K)
    k.rect(x - w * 0.25, y + h * 0.3, w * 0.5, h * 0.2, lw=0.4)


def parcel(k, x, y, w, h):
    k.rect(x - w / 2, y, w, h, lw=0.9)
    k.line([(x, y), (x, y + h)], lw=0.6, amp=0); k.line([(x - w / 2, y + h * 0.5), (x + w / 2, y + h * 0.5)], lw=0.6, amp=0)
    k.line([(x, y + h), (x - w * 0.12, y + h + 5), (x + w * 0.02, y + h + 3), (x + w * 0.12, y + h + 5), (x, y + h)], lw=0.5, amp=0)
    # puffin print on the wrapping
    for (u, v) in [(-0.28, 0.25), (0.28, 0.75), (0.27, 0.25), (-0.27, 0.75)]:
        px, py = x + u * w, y + v * h
        k.shape(k.arcpts(px, py, w * 0.07, h * 0.08, 0, 360, 12), lw=0.4, fill=K, amp=0)
        k.shape([(px + w * 0.05, py + 1), (px + w * 0.11, py), (px + w * 0.05, py - 1)], lw=0.3, fill=Wt, amp=0)


def blanket(k, x, y, w, h):
    k.rect(x - w / 2, y, w, h, lw=0.8)
    for i in range(1, 4): k.line([(x - w / 2 + w * i / 4, y), (x - w / 2 + w * i / 4, y + h)], lw=0.3, amp=0.2)
    for i in range(1, 3): k.line([(x - w / 2, y + h * i / 3), (x + w / 2, y + h * i / 3)], lw=0.3, amp=0.2)
    for i in range(8):
        xx = x - w / 2 + w * (i + 0.5) / 8
        k.line([(xx, y), (xx, y - 4)], lw=0.4, amp=0); k.line([(xx, y + h), (xx, y + h + 4)], lw=0.4, amp=0)


def terrier(k, x, y, w, facing=1, asleep=False):
    f = facing; X = lambda u: x + f * u * w; h = w * 0.7
    body = [(X(-0.38), y + h * 0.35), (X(-0.4), y + h * 0.62), (X(-0.1), y + h * 0.7), (X(0.28), y + h * 0.68), (X(0.34), y + h * 0.42), (X(0.18), y + h * 0.32), (X(-0.3), y + h * 0.3)]
    for u in (-0.32, -0.2, 0.14, 0.26):
        k.shape([(X(u - 0.05), y + h * 0.4), (X(u + 0.05), y + h * 0.4), (X(u + 0.05), y), (X(u - 0.05), y)], lw=0.7, fill=Wt, amp=0.05)
    k.shape(body, lw=0.9, fill=Wt, amp=0.35)
    for i in range(9):
        u = lerp(-0.34, 0.28, i / 8); k.line([(X(u), y + h * 0.33), (X(u - 0.02), y + h * 0.26)], lw=0.4, amp=0)
    k.line([(X(-0.38), y + h * 0.6), (X(-0.5), y + h * 0.92), (X(-0.46), y + h * 0.98)], lw=1.3, amp=0.1)
    head = [(X(0.22), y + h * 0.62), (X(0.24), y + h * 0.95), (X(0.42), y + h * 1.02), (X(0.56), y + h * 0.88), (X(0.6), y + h * 0.72), (X(0.42), y + h * 0.62)]
    k.shape(head, lw=0.9, fill=Wt, amp=0.3)
    k.shape([(X(0.27), y + h * 0.95), (X(0.25), y + h * 1.15), (X(0.38), y + h * 1.0)], lw=0.8, fill=K, amp=0)
    if asleep:
        k.line([(X(0.41), y + h * 0.86), (X(0.47), y + h * 0.86)], lw=0.5, amp=0)
    else:
        k.circle(X(0.44), y + h * 0.86, w * 0.022, lw=0.4, fill=K)
    k.circle(X(0.6), y + h * 0.78, w * 0.035, lw=0.5, fill=K)
    for i in range(4): k.line([(X(0.5 + 0.02 * i), y + h * 0.7), (X(0.48 + 0.025 * i), y + h * 0.6)], lw=0.4, amp=0)


def gnome(k, x, y, h, rod=True):
    w = h * 0.5
    k.shape([(x - w * 0.45, y), (x + w * 0.45, y), (x + w * 0.35, y + h * 0.45), (x - w * 0.35, y + h * 0.45)], lw=0.9, fill=Wt, amp=0.1)
    k.hatch([(x + w * 0.1, y), (x + w * 0.45, y), (x + w * 0.35, y + h * 0.45), (x + w * 0.1, y + h * 0.45)], angle=70, gap=1.4, lw=0.35)
    k.line([(x - w * 0.45, y + h * 0.12), (x + w * 0.45, y + h * 0.12)], lw=1.4, amp=0)
    beard = [(x - w * 0.36, y + h * 0.58), (x + w * 0.36, y + h * 0.58), (x + w * 0.2, y + h * 0.26), (x, y + h * 0.16), (x - w * 0.2, y + h * 0.26)]
    k.shape(beard, lw=0.8, fill=Wt, amp=0.5)
    k.circle(x, y + h * 0.6, w * 0.1, lw=0.7, fill=Wt)
    for sx in (-1, 1): k.circle(x + sx * w * 0.13, y + h * 0.66, 0.9, lw=0.3, fill=K)
    hat = [(x - w * 0.4, y + h * 0.62), (x + w * 0.4, y + h * 0.62), (x + w * 0.12, y + h * 1.0)]
    k.shape(hat, lw=0.9, fill=K, amp=0.1)
    if rod: k.line([(x + w * 0.4, y + h * 0.3), (x + w * 1.1, y + h * 0.9), (x + w * 1.25, y + h * 0.2)], lw=0.6, amp=0)


def gate(k, x, y, w, h):
    for xx in (x, x + w): k.line([(xx, y), (xx, y + h)], lw=1.2, amp=0)
    for i in range(1, 4): k.line([(x + w * i / 4, y), (x + w * i / 4, y + h * 0.9)], lw=0.6, amp=0)
    k.line([(x, y + h * 0.2), (x + w, y + h * 0.2)], lw=0.6, amp=0)
    k.line([(x, y + h * 0.85), (x + w, y + h * 0.85)], lw=0.6, amp=0)


def hedge(k, x0, x1, y, h):
    x = x0
    pts = [(x0, y)]
    while x < x1:
        pts += k.arcpts(x + h * 0.3, y + h * 0.55, h * 0.32, h * 0.42, 180, 360, 8); x += h * 0.55
    pts.append((x1, y))
    k.shape(pts, lw=0.8, fill=Wt, amp=0.3)
    for i in range(int((x1 - x0) / 6)):
        px = x0 + 3 + i * 6; py = y + k.r.uniform(2, h * 0.6)
        k.line([(px, py), (px + 1.5, py + 1.5)], lw=0.3, amp=0)


def bun_tray(k, x, y, w, n=6, missing=False):
    k.shape([(x - w * 0.55, y), (x + w * 0.55, y), (x + w * 0.5, y + w * 0.08), (x - w * 0.5, y + w * 0.08)], lw=0.8, fill=Wt, amp=0)
    if missing: return
    for i in range(n):
        bx = x - w * 0.42 + i * w * 0.84 / (n - 1)
        k.shape(k.arcpts(bx, y + w * 0.08, w * 0.075, w * 0.07, 0, 180, 10), lw=0.6, fill=Wt, amp=0.2)
        k.line(k.arcpts(bx, y + w * 0.1, w * 0.04, w * 0.035, 20, 300, 8), lw=0.35, amp=0)


def cooling_rack(k, x, y, w, h):
    for xx in (x - w / 2, x + w / 2): k.line([(xx, y), (xx, y + h)], lw=1.0, amp=0)
    for i in range(3):
        yy = y + h * (i + 0.5) / 3
        k.line([(x - w / 2, yy), (x + w / 2, yy)], lw=0.8, amp=0)


def sun(k, x, y, r, rays=True, half=False):
    if half:
        k.shape(k.arcpts(x, y, r, r, 0, 180, 24), lw=0.9, fill=Wt, amp=0)
    else:
        k.circle(x, y, r, lw=0.9, fill=Wt)
    if rays:
        a0, a1 = (0, 180) if half else (0, 360)
        for i in range(12):
            a = math.radians(a0 + (a1 - a0) * (i + 0.5) / 12)
            k.line([(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a)), (x + r * 1.7 * math.cos(a), y + r * 1.7 * math.sin(a))], lw=0.6, amp=0)


def bench(k, x, y, w):
    h = w * 0.45
    for i in range(3): k.rect(x - w / 2, y + h * 0.55 + i * h * 0.15, w, h * 0.1, lw=0.6)
    k.rect(x - w / 2, y + h * 0.38, w, h * 0.1, lw=0.7)
    for xx in (x - w * 0.42, x + w * 0.42):
        k.line([(xx, y), (xx, y + h * 0.95)], lw=1.0, amp=0)
    for xx in (x - w * 0.5, x + w * 0.5 - 2): k.rect(xx, y + h * 0.5, 2, h * 0.45, lw=0.5)


def paint_sign(k, x, y, w):
    k.line([(x, y), (x, y + w * 0.5)], lw=0.7, amp=0)
    k.rect(x - w / 2, y + w * 0.5, w, w * 0.42, lw=0.7)
    k.text(x, y + w * 0.72, "WET", size=w * 0.17, font="Ink-Plex")
    k.text(x, y + w * 0.55, "PAINT", size=w * 0.17, font="Ink-Plex")


def paint_tin(k, x, y, w):
    h = w * 0.9
    k.rect(x - w / 2, y, w, h, lw=0.8)
    k.line(k.arcpts(x, y + h, w * 0.45, w * 0.4, 10, 170, 10), lw=0.6, amp=0)
    k.line([(x - w / 2, y + h * 0.8), (x + w / 2, y + h * 0.8)], lw=0.4, amp=0)


def brush(k, x, y, L, ang=60):
    a = math.radians(ang)
    k.line([(x, y), (x + L * 0.6 * math.cos(a), y + L * 0.6 * math.sin(a))], lw=1.4, amp=0)
    k.shape([(x + L * 0.6 * math.cos(a) - 2, y + L * 0.6 * math.sin(a)), (x + L * 0.6 * math.cos(a) + 2, y + L * 0.6 * math.sin(a)),
             (x + L * math.cos(a) + 3, y + L * math.sin(a)), (x + L * math.cos(a) - 3, y + L * math.sin(a))], lw=0.6, fill=K, amp=0)


def tea_table(k, x, y, w):
    k.shape(k.arcpts(x, y + w * 0.42, w / 2, w * 0.1, 0, 360, 24), lw=0.8, fill=Wt, amp=0)
    k.line([(x, y + w * 0.34), (x, y + w * 0.05)], lw=1.0, amp=0)
    k.line([(x - w * 0.22, y), (x + w * 0.22, y)], lw=1.0, amp=0)
    k.line([(x - w * 0.22, y), (x, y + w * 0.05), (x + w * 0.22, y)], lw=0.6, amp=0)


def chair(k, x, y, h, f=1):
    k.line([(x, y), (x, y + h * 0.45)], lw=0.9, amp=0); k.line([(x + f * h * 0.3, y), (x + f * h * 0.3, y + h * 0.45)], lw=0.9, amp=0)
    k.line([(x - f * 1, y + h * 0.45), (x + f * h * 0.32, y + h * 0.45)], lw=1.2, amp=0)
    k.line([(x, y + h * 0.45), (x, y + h)], lw=0.9, amp=0)
    k.line([(x, y + h * 0.75), (x + f * h * 0.05, y + h * 0.75)], lw=0.5, amp=0)
    k.line([(x - 2, y + h), (x + 2, y + h)], lw=1.0, amp=0)


def brooch(k, x, y, s):
    for i in range(8):
        a = math.pi * i / 4
        k.circle(x + s * 0.6 * math.cos(a), y + s * 0.6 * math.sin(a), s * 0.28, lw=0.5, fill=Wt)
    k.circle(x, y, s * 0.45, lw=0.7, fill=Wt); k.sparkle(x, y, s * 0.25)


def wall_clock(k, x, y, r, hh=8, mm=50):
    k.circle(x, y, r, lw=1.2, fill=Wt); k.circle(x, y, r * 0.88, lw=0.5, fill=Wt)
    rom = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    for i in range(12):
        a = math.pi / 2 - i * math.pi / 6
        k.text(x + r * 0.72 * math.cos(a), y + r * 0.72 * math.sin(a) - r * 0.07, rom[i], size=r * 0.17, font="Ink-Crimson")
    ah = math.pi / 2 - (hh % 12 + mm / 60) * math.pi / 6; am = math.pi / 2 - mm * math.pi / 30
    k.line([(x, y), (x + r * 0.42 * math.cos(ah), y + r * 0.42 * math.sin(ah))], lw=1.6, amp=0)
    k.line([(x, y), (x + r * 0.62 * math.cos(am), y + r * 0.62 * math.sin(am))], lw=1.1, amp=0)
    k.circle(x, y, r * 0.04, lw=0.4, fill=K)


def note(k, x, y, w, h, lines=3, ang=0):
    k.c.saveState(); k.c.translate(x, y); k.c.rotate(ang)
    k.rect(-w / 2, -h / 2, w, h, lw=0.8)
    for i in range(lines):
        yy = h / 2 - (i + 1) * h / (lines + 1)
        k.line([(-w * 0.36, yy), (w * 0.36 * k.r.uniform(0.6, 1.0), yy)], lw=0.4, amp=0.3)
    k.c.restoreState()


def pencil(k, x, y, L, ang=20):
    k.pencil(x, y, L, ang=ang)


def key_ribbon(k, x, y, L):
    k.key(x, y, L)
    k.line([(x - L * 0.02, y + L * 0.05), (x - L * 0.2, y + L * 0.2), (x - L * 0.12, y + L * 0.32)], lw=1.2, amp=0.1)
    k.line([(x - L * 0.02, y + L * 0.05), (x - L * 0.24, y + L * 0.08), (x - L * 0.3, y + L * 0.22)], lw=1.2, amp=0.1)


def plant_pot(k, x, y, w, plant=True):
    h = w * 0.8
    k.shape([(x - w * 0.36, y), (x + w * 0.36, y), (x + w * 0.46, y + h), (x - w * 0.46, y + h)], lw=0.9, fill=Wt, amp=0)
    k.rect(x - w * 0.52, y + h, w * 1.04, h * 0.18, lw=0.8)
    k.hatch([(x + w * 0.1, y), (x + w * 0.36, y), (x + w * 0.46, y + h), (x + w * 0.15, y + h)], angle=70, gap=1.8, lw=0.3)
    if plant:
        for a in (-60, -30, 0, 30, 60):
            r = math.radians(90 + a)
            k.line([(x, y + h * 1.18), (x + w * 0.55 * math.cos(r), y + h * 1.18 + w * 0.7 * math.sin(r))], lw=0.6, amp=0.2)
            k.shape(k.arcpts(x + w * 0.55 * math.cos(r), y + h * 1.18 + w * 0.7 * math.sin(r), w * 0.08, w * 0.16, 0, 360, 10), lw=0.5, fill=Wt, amp=0)


def cat_sit(k, x, y, h, f=1):
    X = lambda u: x + f * u * h
    body = [(X(-0.32), y), (X(-0.36), y + h * 0.35), (X(-0.22), y + h * 0.62), (X(0.12), y + h * 0.62), (X(0.26), y + h * 0.3), (X(0.28), y)]
    k.line([(X(-0.3), y + h * 0.08), (X(-0.55), y + h * 0.05), (X(-0.62), y + h * 0.25), (X(-0.52), y + h * 0.36)], lw=2.2, amp=0.1)
    k.shape(body, lw=0.9, fill=Wt, amp=0.2)
    for i in range(4): k.line([(X(-0.2 + i * 0.1), y + h * 0.55), (X(-0.22 + i * 0.1), y + h * 0.42)], lw=0.4, amp=0)
    hx, hy = X(-0.04), y + h * 0.74
    k.circle(hx, hy, h * 0.2, lw=0.9, fill=Wt)
    for sx in (-1, 1): k.shape([(hx + sx * h * 0.17, hy + h * 0.08), (hx + sx * h * 0.2, hy + h * 0.3), (hx + sx * h * 0.05, hy + h * 0.18)], lw=0.7, fill=Wt, amp=0)
    for sx in (-1, 1): k.line([(hx + sx * h * 0.1 - h * 0.03, hy + h * 0.02), (hx + sx * h * 0.1 + h * 0.03, hy + h * 0.02)], lw=0.5, amp=0)
    k.shape([(hx - h * 0.025, hy - h * 0.05), (hx + h * 0.025, hy - h * 0.05), (hx, hy - h * 0.08)], lw=0.4, fill=K, amp=0)
    for sx in (-1, 1):
        k.line([(hx + sx * h * 0.06, hy - h * 0.08), (hx + sx * h * 0.28, hy - h * 0.05)], lw=0.3, amp=0)
        k.line([(hx + sx * h * 0.06, hy - h * 0.1), (hx + sx * h * 0.28, hy - h * 0.13)], lw=0.3, amp=0)
    for u in (-0.1, 0.08): k.line([(X(u), y), (X(u), y + h * 0.12)], lw=0.5, amp=0)


def bonnet(k, x, y, w):
    k.line(k.arcpts(x, y, w * 0.5, w * 0.08, 180, 360, 12), lw=0.6, amp=0)
    k.shape(k.arcpts(x - w * 0.05, y, w * 0.36, w * 0.42, 0, 180, 18), lw=0.8, fill=Wt, amp=0.1)
    k.shape([(x + w * 0.28, y), (x + w * 0.55, y + w * 0.05), (x + w * 0.5, y + w * 0.2), (x + w * 0.3, y + w * 0.3)], lw=0.7, fill=Wt, amp=0.1)
    k.line([(x - w * 0.2, y + w * 0.02), (x - w * 0.32, y - w * 0.3)], lw=0.5, amp=0.1)
    k.line([(x - w * 0.1, y + w * 0.02), (x - w * 0.02, y - w * 0.32)], lw=0.5, amp=0.1)


def telescope(k, x, y, L, ang=30):
    a = math.radians(ang)
    dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    w1, w2 = L * 0.07, L * 0.11
    k.shape([(x - nx * w1, y - ny * w1), (x + nx * w1, y + ny * w1), (x + dx * L + nx * w2, y + dy * L + ny * w2), (x + dx * L - nx * w2, y + dy * L - ny * w2)], lw=0.9, fill=Wt, amp=0)
    k.line([(x + dx * L * 0.45 - nx * w1 * 1.3, y + dy * L * 0.45 - ny * w1 * 1.3), (x + dx * L * 0.45 + nx * w1 * 1.3, y + dy * L * 0.45 + ny * w1 * 1.3)], lw=0.8, amp=0)
    k.line([(x + dx * L * 0.5, y + dy * L * 0.5), (x + dx * L * 0.5 - L * 0.18, y + dy * L * 0.5 - L * 0.3)], lw=1.0, amp=0)
    k.line([(x + dx * L * 0.5, y + dy * L * 0.5), (x + dx * L * 0.5 + L * 0.2, y + dy * L * 0.5 - L * 0.3)], lw=1.0, amp=0)
    k.line([(x + dx * L * 0.5, y + dy * L * 0.5), (x + dx * L * 0.5, y + dy * L * 0.5 - L * 0.32)], lw=1.0, amp=0)


def parrot(k, x, y, h, f=1):
    X = lambda u: x + f * u * h
    k.line([(X(-0.1), y + h * 0.55), (X(-0.35), y), (X(-0.2), y + h * 0.02), (X(-0.05), y + h * 0.5)], lw=0.8, amp=0)
    body = k.arcpts(x, y + h * 0.5, h * 0.22, h * 0.3, 0, 360, 24)
    k.shape(body, lw=0.9, fill=Wt, amp=0.2)
    k.line(k.arcpts(X(0.02), y + h * 0.48, h * 0.12, h * 0.2, 200, 340, 10), lw=0.5, amp=0)
    for i in range(3): k.line([(X(-0.02 + i * 0.04), y + h * 0.62), (X(-0.08 + i * 0.04), y + h * 0.36)], lw=0.35, amp=0)
    hx, hy = X(0.06), y + h * 0.82
    k.circle(hx, hy, h * 0.16, lw=0.9, fill=Wt)
    k.shape([(X(0.19), hy + h * 0.05), (X(0.34), hy - h * 0.02), (X(0.2), hy - h * 0.06), (X(0.24), hy - h * 0.14), (X(0.14), hy - h * 0.08)], lw=0.7, fill=Wt, amp=0)
    k.circle(X(0.1), hy + h * 0.04, h * 0.025, lw=0.4, fill=K)
    k.line([(X(-0.15), y + h * 0.3), (X(0.15), y + h * 0.3)], lw=1.2, amp=0)


def moon(k, x, y, r):
    k.moon(x, y, r, phase=0.35)


def stars(k, x0, y0, x1, y1, n=14):
    for i in range(n):
        x = k.r.uniform(x0, x1); y = k.r.uniform(y0, y1)
        if k.r.random() < 0.3: k.star5(x, y, k.r.uniform(1.6, 2.8), fill=Wt, lw=0.4)
        else: k.circle(x, y, 0.6, lw=0.3, fill=K)


def bell(k, x, y, h):
    w = h * 0.9
    k.line([(x, y + h), (x, y + h * 0.9)], lw=0.8, amp=0)
    pts = [(x - w / 2, y + h * 0.12)] + [(x - w * 0.42 + w * 0.0, y + h * 0.3)]
    body = [(x - w / 2, y + h * 0.1), (x - w * 0.36, y + h * 0.3), (x - w * 0.3, y + h * 0.62), (x - w * 0.15, y + h * 0.84), (x + w * 0.15, y + h * 0.84),
            (x + w * 0.3, y + h * 0.62), (x + w * 0.36, y + h * 0.3), (x + w / 2, y + h * 0.1)]
    k.shape(body, lw=0.9, fill=Wt, amp=0.1)
    k.shape(k.arcpts(x, y + h * 0.1, w / 2, h * 0.07, 180, 360, 14) + [(x + w / 2, y + h * 0.1)], lw=0.7, fill=Wt, amp=0)
    k.circle(x, y + h * 0.02, h * 0.06, lw=0.6, fill=K)
    k.line([(x - w * 0.3, y + h * 0.62), (x + w * 0.3, y + h * 0.62)], lw=0.4, amp=0)
    k.hatch([(x + w * 0.12, y + h * 0.15), (x + w * 0.4, y + h * 0.15), (x + w * 0.25, y + h * 0.7), (x + w * 0.1, y + h * 0.75)], angle=75, gap=1.6, lw=0.3)


def door(k, x, y, w, h):
    k.rect(x - w / 2 - 3, y, w + 6, h + 3, lw=0.9)
    k.rect(x - w / 2, y, w, h, lw=0.7)
    for (u, v) in [(0.08, 0.55), (0.54, 0.55), (0.08, 0.08), (0.54, 0.08)]:
        k.rect(x - w / 2 + u * w, y + v * h, w * 0.38, h * 0.36, lw=0.5)
    k.circle(x + w * 0.36, y + h * 0.48, 1.0, lw=0.4, fill=K)


def fountain_pen(k, x, y, L, ang=25):
    a = math.radians(ang); dx, dy = math.cos(a), math.sin(a); nx, ny = -dy, dx
    w = L * 0.07
    k.shape([(x + nx * w, y + ny * w), (x - nx * w, y - ny * w), (x + dx * L * 0.8 - nx * w, y + dy * L * 0.8 - ny * w), (x + dx * L * 0.8 + nx * w, y + dy * L * 0.8 + ny * w)], lw=0.8, fill=Wt, amp=0)
    k.shape([(x + dx * L * 0.8 - nx * w, y + dy * L * 0.8 - ny * w), (x + dx * L * 0.8 + nx * w, y + dy * L * 0.8 + ny * w), (x + dx * L, y + dy * L)], lw=0.7, fill=Wt, amp=0)
    k.line([(x + dx * L * 0.84, y + dy * L * 0.84), (x + dx * L * 0.97, y + dy * L * 0.97)], lw=0.4, amp=0)
    k.line([(x + dx * L * 0.2 + nx * w, y + dy * L * 0.2 + ny * w), (x + dx * L * 0.55 + nx * w * 1.8, y + dy * L * 0.55 + ny * w * 1.8)], lw=0.7, amp=0)
    k.line([(x + dx * L * 0.7 - nx * w, y + dy * L * 0.7 - ny * w), (x + dx * L * 0.7 + nx * w, y + dy * L * 0.7 + ny * w)], lw=0.6, amp=0)


def lavender(k, x, y, h, n=3):
    for i in range(n):
        a = math.radians(90 + (i - (n - 1) / 2) * 18)
        ex, ey = x + h * math.cos(a), y + h * math.sin(a)
        k.line([(x, y), (ex, ey)], lw=0.5, amp=0.1)
        for j in range(5):
            t = 0.62 + j * 0.08
            px, py = x + h * t * math.cos(a), y + h * t * math.sin(a)
            for s in (-1, 1):
                k.shape(k.arcpts(px + s * h * 0.035 * math.sin(a), py - s * h * 0.035 * math.cos(a), h * 0.025, h * 0.04, 0, 360, 8), lw=0.35, fill=K if j % 2 else Wt, amp=0)


def coin(k, x, y, r, crown=True):
    k.circle(x, y, r, lw=0.9, fill=Wt); k.circle(x, y, r * 0.82, lw=0.4, fill=Wt)
    if crown:
        k.shape([(x - r * 0.45, y - r * 0.25), (x + r * 0.45, y - r * 0.25), (x + r * 0.5, y + r * 0.3), (x + r * 0.25, y + r * 0.05), (x, y + r * 0.38),
                 (x - r * 0.25, y + r * 0.05), (x - r * 0.5, y + r * 0.3)], lw=0.6, fill=Wt, amp=0)
        k.line([(x - r * 0.45, y - r * 0.12), (x + r * 0.45, y - r * 0.12)], lw=0.4, amp=0)
    else:
        k.circle(x, y, r * 0.35, lw=0.5, fill=Wt)


def anchor(k, x, y, h):
    k.line([(x, y + h * 0.1), (x, y + h * 0.85)], lw=1.2, amp=0)
    k.circle(x, y + h * 0.92, h * 0.07, lw=0.7, fill=Wt)
    k.line([(x - h * 0.25, y + h * 0.72), (x + h * 0.25, y + h * 0.72)], lw=1.0, amp=0)
    k.line(k.arcpts(x, y + h * 0.38, h * 0.36, h * 0.3, 190, 350, 16), lw=1.2, amp=0)
    for s in (-1, 1): k.shape([(x + s * h * 0.35, y + h * 0.33), (x + s * h * 0.46, y + h * 0.5), (x + s * h * 0.26, y + h * 0.42)], lw=0.6, fill=Wt, amp=0)


def fish(k, x, y, w, f=1):
    X = lambda u: x + f * u * w
    k.shape(k.arcpts(x, y, w * 0.4, w * 0.18, 0, 360, 20), lw=0.7, fill=Wt, amp=0)
    k.shape([(X(-0.38), y), (X(-0.55), y + w * 0.16), (X(-0.52), y), (X(-0.55), y - w * 0.16)], lw=0.7, fill=Wt, amp=0)
    k.circle(X(0.25), y + w * 0.04, w * 0.025, lw=0.3, fill=K)
    k.line(k.arcpts(X(0.12), y, w * 0.08, w * 0.12, 100, 260, 6), lw=0.35, amp=0)


def net(k, x, y, w, h):
    k.c.saveState(); k.clip_rect(x, y, w, h)
    for i in range(-int(h / 5) - 2, int(w / 5) + 2):
        k.line([(x + i * 6, y), (x + i * 6 + h, y + h)], lw=0.35, amp=0.2)
        k.line([(x + i * 6, y + h), (x + i * 6 + h, y)], lw=0.35, amp=0.2)
    k.unclip()


def glove(k, x, y, h, f=1):
    w = h * 0.55; X = lambda u: x + f * u * w
    pts = [(X(-0.5), y), (X(0.5), y), (X(0.5), y + h * 0.55), (X(0.85), y + h * 0.5), (X(0.95), y + h * 0.62), (X(0.55), y + h * 0.72),
           (X(0.45), y + h * 0.95), (X(0.25), y + h), (X(0.2), y + h * 0.8), (X(0.1), y + h * 1.0), (X(-0.08), y + h * 0.98), (X(-0.1), y + h * 0.78),
           (X(-0.25), y + h * 0.9), (X(-0.42), y + h * 0.82), (X(-0.5), y + h * 0.6)]
    k.shape(pts, lw=0.8, fill=Wt, amp=0.1)
    for i in range(3): k.line([(X(-0.4), y + h * (0.1 + i * 0.06)), (X(0.4), y + h * (0.1 + i * 0.06))], lw=0.35, amp=0)


def orchid(k, x, y, h):
    k.line([(x, y), (x + 2, y + h * 0.7)], lw=0.7, amp=0.2)
    for (u, v, s) in [(0, 0.78, 1.0), (-0.18, 0.62, 0.8)]:
        cx, cy = x + u * h, y + v * h; r = h * 0.13 * s
        for i in range(5):
            a = math.pi / 2 + i * 2 * math.pi / 5
            k.shape(k.arcpts(cx + r * 1.1 * math.cos(a), cy + r * 1.1 * math.sin(a), r * 0.8, r * 0.55, 0, 360, 12), lw=0.5, fill=Wt, amp=0)
        k.circle(cx, cy, r * 0.35, lw=0.5, fill=Wt)
    for s in (-1, 1):
        k.shape([(x, y + h * 0.05), (x + s * h * 0.3, y + h * 0.12), (x + s * h * 0.22, y + h * 0.02)], lw=0.6, fill=Wt, amp=0.2)


def flower_pot(k, x, y, w):
    k.shape([(x - w * 0.36, y), (x + w * 0.36, y), (x + w * 0.46, y + w * 0.6), (x - w * 0.46, y + w * 0.6)], lw=0.8, fill=Wt, amp=0)
    k.rect(x - w * 0.5, y + w * 0.6, w, w * 0.12, lw=0.7)


def kite(k, x, y, s, ang=15, tail=True):
    a = math.radians(ang); cs, sn = math.cos(a), math.sin(a)
    P = lambda u, v: (x + u * cs - v * sn, y + u * sn + v * cs)
    pts = [P(0, s * 0.6), P(s * 0.42, 0), P(0, -s * 0.6), P(-s * 0.42, 0)]
    k.shape(pts, lw=0.8, fill=Wt, amp=0)
    k.line([P(0, s * 0.6), P(0, -s * 0.6)], lw=0.4, amp=0); k.line([P(s * 0.42, 0), P(-s * 0.42, 0)], lw=0.4, amp=0)
    k.line([P(0, 0), P(s * 0.42, 0), P(0, -s * 0.6)], lw=0.3, amp=0)
    k.hatch([P(0, s * 0.6), P(s * 0.42, 0), P(0, 0)], angle=45, gap=1.6, lw=0.3)
    if tail:
        bx, by = P(0, -s * 0.6)
        pts = [(bx + 6 * math.sin(i * 0.6), by - i * 4) for i in range(12)]
        k.line(pts, lw=0.4, amp=0)
        for i in (3, 6, 9):
            k.shape([(pts[i][0] - 2.5, pts[i][1] + 2), (pts[i][0] + 2.5, pts[i][1] + 2), (pts[i][0], pts[i][1] - 2)], lw=0.4, fill=K if i == 6 else Wt, amp=0)


def magpie(k, x, y, w, f=1):
    X = lambda u: x + f * u * w
    k.shape([(X(-0.2), y + w * 0.2), (X(-0.62), y + w * 0.02), (X(-0.56), y + w * 0.1), (X(-0.15), y + w * 0.3)], lw=0.7, fill=K, amp=0)
    k.shape(k.arcpts(x, y + w * 0.28, w * 0.26, w * 0.17, 0, 360, 20), lw=0.8, fill=Wt, amp=0.1)
    k.shape(k.arcpts(X(0.2), y + w * 0.42, w * 0.13, w * 0.12, 0, 360, 16), lw=0.8, fill=K, amp=0)
    k.shape([(X(0.31), y + w * 0.45), (X(0.46), y + w * 0.41), (X(0.31), y + w * 0.38)], lw=0.6, fill=K, amp=0)
    k.circle(X(0.23), y + w * 0.45, w * 0.02, lw=0.3, fill=Wt)
    k.shape(k.arcpts(X(-0.04), y + w * 0.3, w * 0.14, w * 0.07, 0, 360, 12), lw=0.5, fill=K, amp=0)
    for u in (-0.05, 0.05): k.line([(X(u), y + w * 0.13), (X(u), y)], lw=0.6, amp=0)


def spoon(k, x, y, L, ang=0):
    k.c.saveState(); k.c.translate(x, y); k.c.rotate(ang)
    k.shape([(-L * 0.04, 0), (L * 0.04, 0), (L * 0.035, L * 0.62), (-L * 0.035, L * 0.62)], lw=0.6, fill=Wt, amp=0)
    k.shape(k.arcpts(0, L * 0.78, L * 0.13, L * 0.2, 0, 360, 16), lw=0.6, fill=Wt, amp=0)
    k.c.restoreState()


def ticket(k, x, y, w, ang=0):
    h = w * 0.42
    k.c.saveState(); k.c.translate(x, y); k.c.rotate(ang)
    k.rect(-w / 2, -h / 2, w, h, lw=0.8)
    k.line([(-w * 0.3, -h / 2), (-w * 0.3, h / 2)], lw=0.4, amp=0)
    k.text(w * 0.1, -h * 0.12, "RAFFLE", size=h * 0.34, font="Ink-Playfair")
    k.c.restoreState()


def hamper(k, x, y, w):
    h = w * 0.6
    k.rect(x - w / 2, y, w, h, lw=0.9)
    for i in range(1, 4): k.line([(x - w / 2, y + h * i / 4), (x + w / 2, y + h * i / 4)], lw=0.35, amp=0.2)
    for i in range(1, 8): k.line([(x - w / 2 + w * i / 8, y), (x - w / 2 + w * i / 8, y + h)], lw=0.3, amp=0.2)
    k.rect(x - w / 2 - 2, y + h, w + 4, h * 0.18, lw=0.8)
    k.line(k.arcpts(x, y + h * 1.18, w * 0.3, w * 0.3, 0, 180, 12), lw=0.8, amp=0)
    k.shape([(x - w * 0.08, y + h * 1.18), (x + w * 0.08, y + h * 1.18), (x + w * 0.12, y + h * 1.45), (x - w * 0.12, y + h * 1.45)], lw=0.5, fill=Wt, amp=0)


def basket(k, x, y, w):
    h = w * 0.5
    k.shape([(x - w * 0.4, y), (x + w * 0.4, y), (x + w * 0.5, y + h), (x - w * 0.5, y + h)], lw=0.8, fill=Wt, amp=0)
    k.line(k.arcpts(x, y + h, w * 0.42, w * 0.42, 0, 180, 12), lw=0.7, amp=0)
    for i in range(1, 4): k.line([(x - w * 0.42 + w * 0.84 * i / 4, y), (x - w * 0.46 + w * 0.92 * i / 4, y + h)], lw=0.3, amp=0)


def foghorn(k, x, y, h):
    k.rect(x - h * 0.12, y, h * 0.24, h * 0.55, lw=0.9)
    k.hatch([(x, y), (x + h * 0.12, y), (x + h * 0.12, y + h * 0.55), (x, y + h * 0.55)], angle=0, gap=2.0, lw=0.3)
    k.shape([(x - h * 0.06, y + h * 0.55), (x - h * 0.06, y + h * 0.72), (x + h * 0.3, y + h * 0.86), (x + h * 0.3, y + h * 0.42)], lw=0.8, fill=Wt, amp=0)
    k.shape(k.arcpts(x + h * 0.3, y + h * 0.64, h * 0.05, h * 0.22, -90, 90, 10), lw=0.7, fill=Wt, amp=0)


def fog(k, x0, x1, y0, y1, n=7):
    for i in range(n):
        y = lerp(y0, y1, i / max(1, n - 1)); x = x0 + (i % 3) * 7
        while x < x1 - 10:
            L = min(k.r.uniform(14, 34), x1 - x)
            k.line([(x, y), (x + L, y)], lw=0.45, amp=0.3); x += L + k.r.uniform(10, 22)


def cake_stand(k, x, y, w):
    k.line([(x - w * 0.3, y), (x + w * 0.3, y)], lw=0.9, amp=0)
    k.line([(x, y), (x, y + w * 0.18)], lw=0.9, amp=0)
    k.shape(k.arcpts(x, y + w * 0.2, w * 0.55, w * 0.05, 0, 360, 24), lw=0.8, fill=Wt, amp=0)
    k.cake(x, y + w * 0.22, w * 0.7)


def sugar_bowl(k, x, y, w):
    h = w * 0.6
    k.shape(k.arcpts(x, y + h * 0.5, w * 0.5, h * 0.5, 180, 360, 18) + [(x - w * 0.5, y + h * 0.5)], lw=0.9, fill=Wt, amp=0)
    k.shape(k.arcpts(x, y + h * 0.55, w * 0.42, h * 0.35, 0, 180, 16), lw=0.8, fill=Wt, amp=0)
    k.circle(x, y + h * 0.98, w * 0.06, lw=0.6, fill=K)
    k.line([(x + w * 0.1, y + h * 0.8), (x + w * 0.45, y + h * 1.4)], lw=0.7, amp=0)


def hanging_sign(k, x, y, w, h, missing=False):
    """Iron bracket from the left with a hanging sign (or an empty hook)."""
    k.line([(x, y + h), (x + w * 0.9, y + h)], lw=1.6, amp=0)
    k.line([(x, y + h), (x + w * 0.35, y + h * 0.72)], lw=0.8, amp=0)
    k.line([(x, y), (x, y + h + 3)], lw=1.6, amp=0)
    for hx in (x + w * 0.25, x + w * 0.75):
        k.line([(hx, y + h), (hx, y + h * 0.82)], lw=0.6, amp=0)
    if missing:
        pass  # empty bracket: the sign is missing
        return
    k.rect(x + w * 0.08, y + h * 0.2, w * 0.84, h * 0.6, lw=0.9)
    # kettle and gull painted on the sign
    kx, ky = x + w * 0.36, y + h * 0.36
    k.shape(k.arcpts(kx, ky + h * 0.1, w * 0.13, h * 0.12, 0, 360, 16), lw=0.6, fill=Wt, amp=0)
    k.line([(kx + w * 0.1, ky + h * 0.12), (kx + w * 0.2, ky + h * 0.2)], lw=0.6, amp=0)
    gx, gy = x + w * 0.66, y + h * 0.52
    gull(k, gx, gy, w * 0.1)


def paw_free_ground(k, w, y):
    k.line([(8, y), (w - 8, y)], lw=0.8, amp=0.3)


# ------------------------------------------------------------------ scenes
def harbour_bg(k, w, h, horizon=0.42, cottages=True, lh=True):
    gy = h * horizon
    if lh:
        k.shape([(8, gy - 4), (w * 0.2, gy - 2), (w * 0.28, gy + h * 0.08), (8, gy + h * 0.1)], lw=0.8, fill=Wt, amp=0.3)
        lighthouse(k, w * 0.13, gy + h * 0.07, h * 0.42)
    sea(k, w * 0.3 if lh else 8, w - 8, gy - h * 0.2, gy, rows=4)
    k.line([(8, gy), (w - 8, gy)], lw=0.7, amp=0.2)
    if cottages:
        x = w * 0.5
        for i, cw in enumerate((0.13, 0.11, 0.12)):
            cottage(k, w * (0.52 + i * 0.14), gy, w * cw, h * (0.3 + 0.03 * (i % 2)), roof_dark=(i == 1), chimney=True)
    for (gx, gy2, s) in [(0.4, 0.86, 7), (0.47, 0.9, 5), (0.75, 0.88, 6)]:
        gull(k, w * gx, h * gy2, s)


def scene_case(n):
    def deco(fn):
        SCENES[n] = fn; return fn
    return deco

SCENES = {}


@scene_case(1)
def c01(k, w, h):  # village hall baking table, glass domes
    frame(k, w, h); bunting(k, 10, w - 10, h - 12, n=14)
    ty = h * 0.36; table(k, w * 0.08, w * 0.92, ty)
    for i, x in enumerate((0.2, 0.36, 0.52, 0.68, 0.84)):
        dome(k, w * x, ty, w * 0.12, empty=(i == 3))
        k.rect(w * x - 6, ty - 13, 12, 7, lw=0.5); k.text(w * x, ty - 11.5, str(i + 4), size=5.5, font="Ink-Crimson")
    k.line([(w * 0.08, h * 0.1), (w * 0.92, h * 0.1)], lw=0.5, amp=0.2)


@scene_case(2)
def c02(k, w, h):  # garden party lemonade
    frame(k, w, h); sun(k, w * 0.82, h * 0.78, h * 0.1)
    gy = h * 0.22; paw_free_ground(k, w, gy)
    for i in range(9):
        x = 14 + i * (w - 28) / 9; k.line([(x, gy), (x + 2, gy + 4)], lw=0.35, amp=0)
    glass_jug(k, w * 0.3, gy, w * 0.13)
    tumbler(k, w * 0.5, gy, w * 0.08, ice=True)
    locket(k, w * 0.68, gy + h * 0.12, h * 0.13)
    deckchair(k, w * 0.14, gy, w * 0.12)


@scene_case(3)
def c03(k, w, h):  # bookshop with glass case
    frame(k, w, h)
    bookshelf(k, w * 0.06, h * 0.12, w * 0.26, h * 0.76)
    bookshelf(k, w * 0.68, h * 0.12, w * 0.26, h * 0.76)
    display_case(k, w * 0.38, h * 0.14, w * 0.24, h * 0.5)
    book_standing(k, w * 0.5, h * 0.14 + h * 0.5 * 0.25 + 2, w * 0.09, h * 0.26)
    umbrella_stand(k, w * 0.36, h * 0.12, w * 0.05, h * 0.16)
    k.line([(w * 0.06, h * 0.12), (w * 0.94, h * 0.12)], lw=0.6, amp=0)


@scene_case(4)
def c04(k, w, h):  # harbour office tide blackboard, sandbar
    frame(k, w, h)
    gy = h * 0.3
    sea(k, 8, w - 8, gy - h * 0.16, gy, rows=3)
    k.line([(8, gy), (w - 8, gy)], lw=0.7, amp=0.2)
    # sandbar ridge
    k.shape([(w * 0.55, gy - h * 0.1), (w * 0.66, gy - h * 0.04), (w * 0.8, gy - h * 0.05), (w * 0.9, gy - h * 0.11), (w * 0.55, gy - h * 0.1)], lw=0.6, fill=Wt, amp=0.3)
    cottage(k, w * 0.08, gy, w * 0.26, h * 0.56, roof_dark=True, sign="HARBOUR")
    blackboard(k, w * 0.47, gy + h * 0.2, w * 0.2, h * 0.3, lines=("TIDES", "High water", "at noon"))
    compass(k, w * 0.76, gy + h * 0.3, h * 0.17)
    bucket(k, w * 0.9, gy - h * 0.02, w * 0.06)


@scene_case(5)
def c05(k, w, h):  # allotment shed and straw bed
    frame(k, w, h)
    gy = h * 0.18; paw_free_ground(k, w, gy)
    shed(k, w * 0.1, gy, w * 0.42, h * 0.66)
    straw(k, w * 0.66, gy, w * 0.26)
    k.line(k.arcpts(w * 0.66, gy + 2, w * 0.13, h * 0.05, 180, 360, 14), lw=0.5, amp=0.2)
    rosette_prize(k, w * 0.86, h * 0.66, h * 0.1)
    fence(k, w * 0.56, w * 0.95, gy, h * 0.16)


@scene_case(6)
def c06(k, w, h):  # closed post office on Sunday, parcel on porch bench
    frame(k, w, h)
    gy = h * 0.2; paw_free_ground(k, w, gy)
    cottage(k, w * 0.1, gy, w * 0.36, h * 0.66, roof_dark=True, sign="POST OFFICE", door=0.4)
    k.rect(w * 0.2, gy + h * 0.2, w * 0.08, h * 0.07, lw=0.5); k.text(w * 0.24, gy + h * 0.215, "CLOSED", size=4.2, font="Ink-Plex")
    postbox(k, w * 0.55, gy, h * 0.42)
    bench(k, w * 0.76, gy, w * 0.24)
    parcel(k, w * 0.76, gy + w * 0.24 * 0.45 * 0.48 + 1, w * 0.12, h * 0.16)
    gull(k, w * 0.7, h * 0.84, 6)


@scene_case(7)
def c07(k, w, h):  # gnome in the front garden, terrier by the gate
    frame(k, w, h)
    gy = h * 0.18; paw_free_ground(k, w, gy)
    hedge(k, 8, w * 0.62, gy, h * 0.42)
    cottage(k, w * 0.66, gy, w * 0.26, h * 0.6, roof_dark=False)
    gnome(k, w * 0.3, gy, h * 0.52)
    gate(k, w * 0.5, gy, w * 0.12, h * 0.3)
    terrier(k, w * 0.76, gy, w * 0.13, facing=-1, asleep=True)


@scene_case(8)
def c08(k, w, h):  # bakery cooling rack, tray of buns
    frame(k, w, h)
    gy = h * 0.14
    cooling_rack(k, w * 0.5, gy, w * 0.6, h * 0.74)
    bun_tray(k, w * 0.5, gy + h * 0.74 * 2.5 / 3 + 1, w * 0.5, n=6)
    bun_tray(k, w * 0.5, gy + h * 0.74 * 1.5 / 3 + 1, w * 0.5, n=6)
    bun_tray(k, w * 0.5, gy + h * 0.74 * 0.5 / 3 + 1, w * 0.36, n=4)
    k.rect(w * 0.08, gy + h * 0.3, w * 0.12, h * 0.12, lw=0.7); k.text(w * 0.14, gy + h * 0.33, "BAKERY", size=5, font="Ink-Playfair")


@scene_case(9)
def c09(k, w, h):  # sunrise over the sea from the tea room window
    frame(k, w, h)
    wx0, wy0, wx1, wy1 = w * 0.12, h * 0.12, w * 0.88, h * 0.88
    k.rect(wx0 - 4, wy0 - 4, wx1 - wx0 + 8, wy1 - wy0 + 8, lw=1.0)
    k.clip_rect(wx0, wy0, wx1, wy1)
    hz = h * 0.42
    sun(k, w * 0.5, hz, h * 0.13, half=True)
    sea(k, wx0, wx1, wy0, hz, rows=5)
    k.line([(wx0, hz), (wx1, hz)], lw=0.7, amp=0.2)
    boat(k, w * 0.28, hz + 2, w * 0.12, sail=True)
    gull(k, w * 0.7, h * 0.72, 6); gull(k, w * 0.77, h * 0.66, 4)
    k.unclip()
    k.line([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], lw=0.8, amp=0)
    k.line([(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], lw=0.8, amp=0)
    # curtains
    for sx, x in ((1, wx0), (-1, wx1)):
        k.shape([(x, wy1), (x + sx * w * 0.07, wy1), (x + sx * w * 0.05, h * 0.5), (x + sx * w * 0.08, wy0), (x, wy0)], lw=0.7, fill=Wt, amp=0.2)


@scene_case(10)
def c10(k, w, h):  # freshly painted harbour benches
    frame(k, w, h)
    gy = h * 0.2
    sea(k, 8, w - 8, h * 0.06, gy - 2, rows=2)
    k.rect(8, gy - 6, w - 16, 6, lw=0.7)
    bench(k, w * 0.3, gy, w * 0.28)
    bench(k, w * 0.7, gy, w * 0.28)
    paint_sign(k, w * 0.5, gy, w * 0.08)
    paint_tin(k, w * 0.12, gy, w * 0.06)
    brush(k, w * 0.15, gy + h * 0.06, h * 0.2, ang=50)
    gull(k, w * 0.82, h * 0.82, 6)
    boat(k, w * 0.2, h * 0.08, w * 0.1)


@scene_case(11)
def c11(k, w, h):  # four tea room tables, the window table last
    frame(k, w, h)
    k.rect(w * 0.8, h * 0.3, w * 0.14, h * 0.56, lw=0.9)
    k.line([(w * 0.87, h * 0.3), (w * 0.87, h * 0.86)], lw=0.6, amp=0); k.line([(w * 0.8, h * 0.58), (w * 0.94, h * 0.58)], lw=0.6, amp=0)
    sea_y = h * 0.5
    k.clip_rect(w * 0.8, h * 0.3, w * 0.14, h * 0.56); sea(k, w * 0.8, w * 0.94, h * 0.3, sea_y, rows=3); k.line([(w * 0.8, sea_y), (w * 0.94, sea_y)], lw=0.5, amp=0); k.unclip()
    gy = h * 0.16
    for i, x in enumerate((0.14, 0.34, 0.54, 0.73)):
        tea_table(k, w * x, gy, w * 0.15)
        chair(k, w * x - w * 0.085, gy, h * 0.26, f=1)
        k.cup(w * x - w * 0.02, gy + w * 0.15 * 0.5, w * 0.045)
        k.text(w * x, gy - h * 0.08, str(i + 1), size=7, font="Ink-Crimson")
    brooch(k, w * 0.73, gy + h * 0.3, h * 0.06)


@scene_case(12)
def c12(k, w, h):  # the stopped tea room clock
    frame(k, w, h)
    wall_clock(k, w * 0.5, h * 0.54, h * 0.36, hh=8, mm=50)
    k.teapot(w * 0.17, h * 0.14, w * 0.16)
    teacup_q(k, w * 0.82, h * 0.14, w * 0.1, steam=False)
    k.line([(w * 0.08, h * 0.13), (w * 0.92, h * 0.13)], lw=0.6, amp=0)


@scene_case(13)
def c13(k, w, h):  # misspelled pier sign and a note
    frame(k, w, h)
    gy = h * 0.16; paw_free_ground(k, w, gy)
    sea(k, w * 0.6, w - 8, h * 0.06, gy - 1, rows=2)
    k.line([(w * 0.3, gy + h * 0.62), (w * 0.3, gy)], lw=1.6, amp=0)
    k.rect(w * 0.12, gy + h * 0.4, w * 0.36, h * 0.26, lw=0.9)
    k.text(w * 0.3, gy + h * 0.54, "NO PARKING", size=8, font="Ink-Plex")
    k.text(w * 0.3, gy + h * 0.44, "ON THE PIER", size=8, font="Ink-Plex")
    note(k, w * 0.7, h * 0.5, w * 0.26, h * 0.4, lines=3, ang=-6)
    pencil(k, w * 0.64, h * 0.2, w * 0.2, ang=15)
    boat(k, w * 0.86, gy - h * 0.02, w * 0.12)


@scene_case(14)
def c14(k, w, h):  # village hall door, plant pot and spare key
    frame(k, w, h)
    gy = h * 0.14
    door(k, w * 0.36, gy, w * 0.22, h * 0.66)
    k.rect(w * 0.3, gy + h * 0.7, w * 0.12, h * 0.08, lw=0.6); k.text(w * 0.36, gy + h * 0.72, "VILLAGE HALL", size=4.2, font="Ink-Playfair")
    plant_pot(k, w * 0.66, gy, w * 0.16)
    key_ribbon(k, w * 0.8, gy + h * 0.08, w * 0.12)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(15)
def c15(k, w, h):  # Biscuit the cat and a bonnet
    frame(k, w, h)
    gy = h * 0.16
    cat_sit(k, w * 0.36, gy, h * 0.62, f=1)
    bonnet(k, w * 0.68, gy + h * 0.04, w * 0.2)
    teacup_q(k, w * 0.84, gy, w * 0.08, steam=False)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)
    k.window(w * 0.1, h * 0.42, w * 0.14, h * 0.4, lit=False)


@scene_case(16)
def c16(k, w, h):  # lighthouse museum and telescope
    frame(k, w, h)
    gy = h * 0.22
    sea(k, 8, w - 8, h * 0.07, gy, rows=3)
    k.shape([(w * 0.06, gy - 3), (w * 0.5, gy - 3), (w * 0.46, gy + h * 0.06), (w * 0.1, gy + h * 0.06)], lw=0.8, fill=Wt, amp=0.3)
    lighthouse(k, w * 0.26, gy + h * 0.05, h * 0.66)
    cottage(k, w * 0.36, gy + h * 0.04, w * 0.12, h * 0.2, chimney=False, windows=1)
    telescope(k, w * 0.62, gy + h * 0.12, w * 0.26, ang=28)
    boat(k, w * 0.8, h * 0.1, w * 0.12, sail=True)
    gull(k, w * 0.7, h * 0.84, 6)


@scene_case(17)
def c17(k, w, h):  # parrot on a perch by a window, thimble
    frame(k, w, h)
    k.window(w * 0.12, h * 0.16, w * 0.24, h * 0.68, lit=False)
    k.line([(w * 0.46, h * 0.36), (w * 0.8, h * 0.36)], lw=1.4, amp=0)
    k.line([(w * 0.63, h * 0.36), (w * 0.63, h * 0.14)], lw=1.0, amp=0)
    k.line([(w * 0.54, h * 0.14), (w * 0.72, h * 0.14)], lw=1.0, amp=0)
    parrot(k, w * 0.62, h * 0.37, h * 0.46)
    # thimble
    tx, ty = w * 0.86, h * 0.16
    k.shape([(tx - 6, ty), (tx + 6, ty), (tx + 4.5, ty + 12)] + k.arcpts(tx, ty + 12, 4.5, 3, 0, 180, 8) + [(tx - 4.5, ty + 12)], lw=0.7, fill=Wt, amp=0)
    for i in range(3):
        for j in range(3): k.circle(tx - 3 + j * 3, ty + 4 + i * 2.6, 0.4, lw=0.2, fill=K)


@scene_case(18)
def c18(k, w, h):  # moonlit clifftop walk
    frame(k, w, h)
    stars(k, 12, h * 0.55, w - 12, h - 12, n=18)
    moon(k, w * 0.78, h * 0.74, h * 0.13)
    gy = h * 0.2
    sea(k, 8, w - 8, h * 0.06, gy, rows=3)
    k.shape([(8, gy), (w * 0.3, gy + h * 0.12), (w * 0.55, gy + h * 0.1), (w * 0.8, gy + h * 0.16), (w - 8, gy + h * 0.08), (w - 8, gy), (8, gy)], lw=0.8, fill=Wt, amp=0.4)
    lighthouse(k, w * 0.2, gy + h * 0.1, h * 0.4)
    k.line([(w * 0.4, gy + h * 0.1), (w * 0.6, gy + h * 0.12), (w * 0.9, gy + h * 0.09)], lw=0.4, amp=0.3)


@scene_case(19)
def c19(k, w, h):  # ship's bell above the sailing club door
    frame(k, w, h)
    gy = h * 0.12
    door(k, w * 0.5, gy, w * 0.26, h * 0.56)
    bell(k, w * 0.5, gy + h * 0.62, h * 0.22)
    k.rect(w * 0.38, gy + h * 0.46, w * 0.24, h * 0.07, lw=0.6); k.text(w * 0.5, gy + h * 0.475, "SAILING CLUB", size=4.6, font="Ink-Playfair")
    anchor(k, w * 0.16, gy + h * 0.1, h * 0.4)
    buoy(k, w * 0.84, gy, h * 0.36)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(20)
def c20(k, w, h):  # bookshop counter drawer, fountain pen, lavender
    frame(k, w, h)
    gy = h * 0.14
    k.rect(w * 0.1, gy, w * 0.56, h * 0.46, lw=0.9)
    k.rect(w * 0.08, gy + h * 0.46, w * 0.6, h * 0.06, lw=0.8)
    k.rect(w * 0.16, gy + h * 0.1, w * 0.44, h * 0.26, lw=0.7)
    k.line(k.arcpts(w * 0.38, gy + h * 0.2, 5, 3, 180, 360, 8), lw=0.7, amp=0)
    fountain_pen(k, w * 0.44, gy + h * 0.6, w * 0.26, ang=12)
    lavender(k, w * 0.8, gy, h * 0.62, n=4)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(21)
def c21(k, w, h):  # museum coin case
    frame(k, w, h)
    display_case(k, w * 0.16, h * 0.14, w * 0.68, h * 0.62)
    base = h * 0.14 + h * 0.62 * 0.25
    for i, x in enumerate((0.28, 0.42, 0.56, 0.7)):
        coin(k, w * x, base + h * 0.16, h * 0.11, crown=(i % 2 == 0))
    k.rect(w * 0.36, h * 0.8, w * 0.28, h * 0.08, lw=0.6); k.text(w * 0.5, h * 0.815, "TIDEWHISTLE MUSEUM", size=4.6, font="Ink-Playfair")


@scene_case(22)
def c22(k, w, h):  # fishing boats and nets on the quay
    frame(k, w, h)
    gy = h * 0.34
    sea(k, 8, w - 8, gy - h * 0.12, gy, rows=3)
    k.line([(8, gy), (w - 8, gy)], lw=0.7, amp=0.2)
    boat(k, w * 0.26, gy - h * 0.06, w * 0.26)
    boat(k, w * 0.62, gy - h * 0.04, w * 0.22)
    k.rect(8, h * 0.08, w - 16, gy - h * 0.2 - h * 0.08 + h * 0.08, lw=0)
    qy = h * 0.1
    k.line([(8, gy - h * 0.2), (w - 8, gy - h * 0.2)], lw=0.8, amp=0)
    net(k, w * 0.1, qy, w * 0.3, h * 0.14)
    for i in range(6): k.circle(w * 0.1 + i * w * 0.06, qy + h * 0.14, 2.0, lw=0.5, fill=Wt)
    fish(k, w * 0.62, qy + h * 0.06, w * 0.12)
    fish(k, w * 0.78, qy + h * 0.05, w * 0.1, f=-1)
    buoy(k, w * 0.9, qy, h * 0.2)
    gull(k, w * 0.5, h * 0.84, 7)
    cloud(k, w * 0.2, h * 0.82, w * 0.14)


@scene_case(23)
def c23(k, w, h):  # flower shop window, orchid, odd glove
    frame(k, w, h)
    gy = h * 0.14
    k.rect(w * 0.08, h * 0.3, w * 0.5, h * 0.56, lw=0.9)
    k.line([(w * 0.33, h * 0.3), (w * 0.33, h * 0.86)], lw=0.6, amp=0)
    flower_pot(k, w * 0.3, gy + h * 0.2, w * 0.16)
    orchid(k, w * 0.3, gy + h * 0.2 + w * 0.16 * 0.72, h * 0.44)
    for i, x in enumerate((0.14, 0.46)):
        flower_pot(k, w * x, gy, w * 0.1)
        lavender(k, w * x, gy + w * 0.07, h * 0.22, n=3)
    glove(k, w * 0.74, gy + h * 0.04, h * 0.34)
    glove(k, w * 0.86, gy + h * 0.02, h * 0.26, f=-1)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(24)
def c24(k, w, h):  # kite festival on the beach
    frame(k, w, h)
    cloud(k, w * 0.2, h * 0.8, w * 0.14)
    kite(k, w * 0.34, h * 0.66, h * 0.34, ang=12)
    kite(k, w * 0.62, h * 0.72, h * 0.28, ang=-10)
    kite(k, w * 0.82, h * 0.56, h * 0.22, ang=20)
    gy = h * 0.2
    sea(k, 8, w - 8, h * 0.06, gy, rows=2)
    waves_edge(k, 10, w - 10, gy)
    gull(k, w * 0.12, h * 0.6, 6)


@scene_case(25)
def c25(k, w, h):  # tea room sideboard, tray of spoons, back window
    frame(k, w, h)
    k.window(w * 0.6, h * 0.4, w * 0.28, h * 0.46, lit=False)
    gy = h * 0.14
    k.rect(w * 0.08, gy, w * 0.46, h * 0.3, lw=0.9)
    k.line([(w * 0.08, gy + h * 0.15), (w * 0.54, gy + h * 0.15)], lw=0.6, amp=0)
    k.shape(k.arcpts(w * 0.31, gy + h * 0.3, w * 0.18, h * 0.03, 0, 360, 20), lw=0.7, fill=Wt, amp=0)
    for i in range(5): spoon(k, w * (0.2 + i * 0.055), gy + h * 0.31, h * 0.2, ang=-70 + i * 8)
    # a few crumbs and the sugar bowl on the floor by the sideboard (no culprit shown: the magpie is the answer)
    sugar_bowl(k, w * 0.8, gy, w * 0.1)
    for i in range(4): k.circle(w * 0.62 + i * w * 0.03, gy + 2 + (i % 2), 0.7, lw=0.3, fill=K)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(26)
def c26(k, w, h):  # summer fair raffle
    frame(k, w, h); bunting(k, 10, w - 10, h - 12, n=14)
    gy = h * 0.16
    hamper(k, w * 0.32, gy, w * 0.26)
    basket(k, w * 0.66, gy, w * 0.18)
    ticket(k, w * 0.8, gy + h * 0.16, w * 0.16, ang=12)
    rosette_prize(k, w * 0.12, gy + h * 0.3, h * 0.09)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(27)
def c27(k, w, h):  # foghorn at the end of the harbour wall
    frame(k, w, h)
    fog(k, 12, w - 12, h * 0.5, h * 0.88, n=6)
    gy = h * 0.26
    sea(k, 8, w - 8, h * 0.07, gy - h * 0.08, rows=3)
    k.rect(8, gy - h * 0.1, w * 0.7, h * 0.1, lw=0.8)
    for i in range(8): k.line([(14 + i * w * 0.085, gy - h * 0.1), (14 + i * w * 0.085, gy)], lw=0.3, amp=0)
    foghorn(k, w * 0.66, gy, h * 0.5)
    boat(k, w * 0.3, gy - h * 0.05, w * 0.14)
    lighthouse(k, w * 0.14, gy, h * 0.36)


@scene_case(28)
def c28(k, w, h):  # Truth and Fib Night in the village hall
    frame(k, w, h); bunting(k, 10, w - 10, h - 12, n=14)
    gy = h * 0.16
    k.rect(w * 0.12, gy, w * 0.76, h * 0.12, lw=0.8)
    cake_stand(k, w * 0.5, gy + h * 0.12, w * 0.26)
    k.rect(w * 0.34, h * 0.74, w * 0.32, h * 0.1, lw=0.7); k.text(w * 0.5, h * 0.765, "TRUTH AND FIB NIGHT", size=5.4, font="Ink-Playfair")
    chair(k, w * 0.18, gy + h * 0.12, h * 0.22)
    chair(k, w * 0.82, gy + h * 0.12, h * 0.22, f=-1)


@scene_case(29)
def c29(k, w, h):  # vicarage garden tea, sugar bowl and song book
    frame(k, w, h)
    gy = h * 0.16
    tea_table(k, w * 0.36, gy, w * 0.34)
    sugar_bowl(k, w * 0.3, gy + w * 0.34 * 0.5, w * 0.1)
    k.cup(w * 0.43, gy + w * 0.34 * 0.5, w * 0.06)
    k.book(w * 0.66, gy, w * 0.2, open_=True)
    for i, (x, y) in enumerate(((0.76, 0.5), (0.82, 0.62), (0.72, 0.7))):
        k.circle(w * x, h * y, 2.0, lw=0.5, fill=K); k.line([(w * x + 2, h * y), (w * x + 2, h * y + 8)], lw=0.6, amp=0)
    k.line([(w * 0.76 + 2, h * 0.5 + 8), (w * 0.82 + 2, h * 0.62 + 8)], lw=0.6, amp=0)
    cottage(k, w * 0.06, gy, w * 0.14, h * 0.4, chimney=False)
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)


@scene_case(30)
def c30(k, w, h):  # the Kettle and Gull, sign gone from its bracket
    frame(k, w, h)
    gy = h * 0.16
    cottage(k, w * 0.12, gy, w * 0.42, h * 0.7, roof_dark=True, door=0.38, sign=None)
    hanging_sign(k, w * 0.6, gy + h * 0.1, w * 0.26, h * 0.56, missing=True)
    teacup_q(k, w * 0.2, gy - h * 0.0, w * 0.0 + 0.1, steam=False) if False else None
    k.line([(w * 0.06, gy), (w * 0.94, gy)], lw=0.6, amp=0)
    gull(k, w * 0.84, h * 0.84, 6)


# ------------------------------------------------------------------ front/back matter art
def title(k, w, h):
    gy = h * 0.3
    sea(k, w * 0.3, w, 0, gy, rows=3)
    k.line([(0, gy), (w, gy)], lw=0.6, amp=0.2)
    k.shape([(0, gy - 2), (w * 0.18, gy), (w * 0.28, gy + h * 0.1), (0, gy + h * 0.12)], lw=0.7, fill=Wt, amp=0.3)
    lighthouse(k, w * 0.12, gy + h * 0.09, h * 0.6)
    teacup_q(k, w * 0.62, gy * 0.1, w * 0.26)
    gull(k, w * 0.4, h * 0.82, 6); gull(k, w * 0.86, h * 0.86, 5)


def frontispiece(k, w, h):
    frame(k, w, h)
    harbour_bg(k, w, h, horizon=0.46)
    boat(k, w * 0.42, h * 0.3, w * 0.14, sail=True)
    cottage(k, w * 0.34, h * 0.1, w * 0.26, h * 0.36, roof_dark=True, sign="THE KETTLE AND GULL")
    teacup_q(k, w * 0.76, h * 0.1, w * 0.14)


def op_solutions(k, w, h):
    teacup_q(k, w * 0.5, h * 0.1, w * 0.3)
    spoon(k, w * 0.72, h * 0.1, h * 0.5, ang=20)


def thanks(k, w, h):
    teacup_q(k, w * 0.36, h * 0.12, w * 0.22)
    k.teapot(w * 0.66, h * 0.12, w * 0.26)


def cover_scene(k, w, h):
    """Line-art version of the ebook cover: lighthouse, harbour cottages, teacup with question-mark steam."""
    gy = h * 0.42
    sea(k, w * 0.3, w, h * 0.04, gy, rows=7)
    k.line([(0, gy), (w, gy)], lw=0.8, amp=0.2)
    k.shape([(0, gy - h * 0.04), (w * 0.16, gy - h * 0.02), (w * 0.27, gy + h * 0.07), (w * 0.34, gy + h * 0.12), (0, gy + h * 0.14)], lw=0.9, fill=Wt, amp=0.4)
    k.hatch([(0, gy - h * 0.04), (w * 0.16, gy - h * 0.02), (w * 0.2, gy + h * 0.02), (0, gy + h * 0.02)], angle=60, gap=2.4, lw=0.3)
    lighthouse(k, w * 0.14, gy + h * 0.12, h * 0.36)
    for i, x in enumerate((0.5, 0.63, 0.76, 0.89)):
        cottage(k, w * (x - 0.055), gy, w * 0.11, h * (0.2 + 0.02 * (i % 2)), roof_dark=(i % 2 == 1), chimney=(i != 2))
    boat(k, w * 0.4, gy + h * 0.02, w * 0.1, sail=True)
    teacup_q(k, w * 0.5, h * 0.08, w * 0.34)
    gull(k, w * 0.66, h * 0.8, 9); gull(k, w * 0.76, h * 0.85, 7)
    cloud(k, w * 0.36, h * 0.86, w * 0.16)


SPECS = {
    "title": (2.8, 1.7, title, 43),
    "frontispiece": (4.6, 3.2, frontispiece, 41),
    "opener-solutions": (3.0, 1.5, op_solutions, 54),
    "thanks": (3.0, 1.4, thanks, 61),
    "cover-scene": (5.4, 4.4, cover_scene, 71),
    **{"case-%02d" % n: (4.6, 2.35, fn, 100 + n) for n, fn in SCENES.items()},
}

if __name__ == "__main__":
    only = set(sys.argv[1:])
    for name, (wi, hi, fn, seed) in SPECS.items():
        if only and name not in only: continue
        render(os.path.join(OUT, name + ".png"), wi, hi, fn, seed=seed); print("drew", name)
