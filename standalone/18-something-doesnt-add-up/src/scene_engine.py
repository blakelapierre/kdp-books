"""Programmatic B&W pen-and-ink scene renderer for Something Doesn't Add Up.
Draws 1200x1500 crisp grayscale ink illustrations driven directly by each puzzle's facts/props.
Returns (Image, clue_bbox) and can also render the circled-clue solution image.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 1500
INK = 22
MID = 110
LIGHT = 205
PALE = 238
WHITE = 253

FONT_DIR = "/usr/share/fonts/truetype/sand-box/google/"
_FC = {}
def font(kind, size):
    key = (kind, size)
    if key not in _FC:
        path = {
            "bold": FONT_DIR + "Playfair Display SC/PlayfairDisplaySC-Bold.ttf",
            "sans": FONT_DIR + "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf",
            "serif": FONT_DIR + "Crimson Text/CrimsonText-Bold.ttf",
            "italic": FONT_DIR + "Crimson Text/CrimsonText-Italic.ttf",
        }[kind]
        _FC[key] = ImageFont.truetype(path, size)
    return _FC[key]

def ctext(d, cx, cy, txt, f, fill=INK):
    bb = d.textbbox((0, 0), txt, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((cx - tw / 2, cy - th / 2 - bb[1]), txt, font=f, fill=fill)

def hatch_rect(d, box, step=14, fill=LIGHT, width=2, diag=True):
    x0, y0, x1, y1 = [int(v) for v in box]
    if diag:
        for k in range(x0 - (y1 - y0), x1, step):
            ax, ay = max(x0, k), y0 + max(0, x0 - k)
            bx, by = min(x1, k + (y1 - y0)), y0 + min(y1 - y0, x1 - k)
            if ax < bx and ay < by:
                d.line((ax, ay, bx, by), fill=fill, width=width)
    else:
        for y in range(y0 + step // 2, y1, step):
            d.line((x0, y, x1, y), fill=fill, width=width)

# ------------------------------------------------------------------ backgrounds
def draw_background(d, setting):
    d.rectangle((0, 0, W, H), fill=WHITE)
    outdoor = setting in ("town_square", "porch", "garden")
    if not outdoor:
        # Cozy interior: wall, crown molding, wainscoting, floorboards, rug
        d.rectangle((30, 30, W - 30, 860), fill=250)
        # Subtle vertical wallpaper stripes
        for x in range(55, W - 30, 46):
            d.line((x, 45, x, 640), fill=240, width=2)
        # Crown molding
        d.line((30, 62, W - 30, 62), fill=INK, width=3)
        d.line((30, 72, W - 30, 72), fill=MID, width=2)
        # Wainscoting rail
        d.rectangle((30, 640, W - 30, 860), fill=242, outline=INK, width=3)
        d.line((30, 654, W - 30, 654), fill=INK, width=3)
        for x in range(60, W - 80, 140):
            d.rectangle((x, 672, x + 110, 836), outline=170, width=2)
        # Floor
        d.rectangle((30, 860, W - 30, H - 30), fill=234, outline=INK, width=4)
        # Perspective floorboards
        for i in range(1, 10):
            y = 860 + int((H - 890) * (i / 10.0) ** 1.15)
            d.line((30, y, W - 30, y), fill=195, width=2)
        for x in range(100, W - 40, 160):
            d.line((x, 860, x + (x - W // 2) // 4, H - 30), fill=205, width=2)
        # Cozy oval area rug
        d.ellipse((170, 1040, W - 170, 1410), fill=246, outline=INK, width=4)
        d.ellipse((194, 1060, W - 194, 1390), outline=MID, width=2)
    else:
        # Cozy outdoor scene: sky, distant hills/trees, ground
        d.rectangle((30, 30, W - 30, 680), fill=248)
        # Soft hills / village treeline
        d.pieslice((-80, 520, 680, 880), 180, 360, fill=236, outline=MID, width=3)
        d.pieslice((520, 540, 1280, 880), 180, 360, fill=230, outline=MID, width=3)
        # Ground plane
        d.rectangle((30, 680, W - 30, H - 30), fill=242, outline=INK, width=4)
        if setting == "garden":
            # Low garden hedge
            for x in range(60, W - 60, 90):
                d.ellipse((x - 45, 620, x + 45, 700), fill=225, outline=INK, width=3)
        elif setting == "town_square":
            # Cobblestone arcs
            for y in range(880, H - 50, 70):
                for x in range(60 + (y % 140) // 2, W - 80, 110):
                    d.rounded_rectangle((x, y, x + 84, y + 40), 10, outline=195, width=2)
        elif setting == "porch":
            # House siding in background
            d.rectangle((30, 260, W - 30, 720), fill=244, outline=INK, width=4)
            for y in range(300, 720, 40):
                d.line((30, y, W - 30, y), fill=200, width=2)

def draw_frame(d):
    d.rectangle((18, 18, W - 18, H - 18), outline=INK, width=6)
    d.rectangle((30, 30, W - 30, H - 30), outline=INK, width=3)
    # Corner dots
    for cx, cy in [(24, 24), (W - 24, 24), (24, H - 24), (W - 24, H - 24)]:
        d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=INK)

# ------------------------------------------------------------------ weather helper
def draw_weather(d, box, weather):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if weather in ("night_moon", "night_stars"):
        d.rectangle(box, fill=48)
        if weather == "night_moon":
            mx, my, r = x0 + int(w * 0.68), y0 + int(h * 0.34), min(w, h) // 6
            d.ellipse((mx - r, my - r, mx + r, my + r), fill=WHITE)
            d.ellipse((mx - r + int(r * 0.55), my - r - int(r * 0.15), mx + r + int(r * 0.55), my + r - int(r * 0.15)), fill=48)
        # Stars
        pts = [(0.2, 0.25), (0.38, 0.18), (0.52, 0.32), (0.82, 0.22), (0.28, 0.52), (0.72, 0.58), (0.45, 0.65)]
        for px, py in pts:
            sx, sy = x0 + int(w * px), y0 + int(h * py)
            s = 12 if weather == "night_stars" else 7
            d.line((sx - s, sy, sx + s, sy), fill=WHITE, width=3)
            d.line((sx, sy - s, sx, sy + s), fill=WHITE, width=3)
            d.ellipse((sx - 3, sy - 3, sx + 3, sy + 3), fill=WHITE)
    elif weather == "sunny":
        d.rectangle(box, fill=248)
        sx, sy, r = x0 + int(w * 0.72), y0 + int(h * 0.30), min(w, h) // 7
        d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=WHITE, outline=INK, width=4)
        for a in range(0, 360, 30):
            rad = math.radians(a)
            d.line((sx + int((r + 8) * math.cos(rad)), sy + int((r + 8) * math.sin(rad)),
                    sx + int((r + 28) * math.cos(rad)), sy + int((r + 28) * math.sin(rad))), fill=INK, width=4)
        # Little cheerful hill / tree silhouette at bottom
        d.pieslice((x0 - 20, y1 - h // 3, x1 + 20, y1 + h // 3), 180, 360, fill=232, outline=INK, width=3)
    elif weather == "cloudy":
        d.rectangle(box, fill=234)
        for cx_, cy_, r_ in [(0.3, 0.35, 36), (0.46, 0.30, 44), (0.64, 0.36, 36), (0.72, 0.56, 34), (0.35, 0.62, 32)]:
            px, py = x0 + int(w * cx_), y0 + int(h * cy_)
            d.ellipse((px - r_, py - r_ * 0.7, px + r_, py + r_ * 0.7), fill=WHITE, outline=INK, width=3)
    elif weather == "rainy":
        d.rectangle(box, fill=216)
        # Storm cloud
        for dx, dy, r_ in [(-55, 0, 38), (0, -14, 46), (55, 0, 38)]:
            px, py = cx + dx, y0 + int(h * 0.24) + dy
            d.ellipse((px - r_, py - r_ * 0.7, px + r_, py + r_ * 0.7), fill=175, outline=INK, width=3)
        # Slanted rain streaks
        for rx in range(x0 + 28, x1 - 20, 36):
            for ry in range(y0 + int(h * 0.40), y1 - 24, 48):
                d.line((rx, ry, rx - 14, ry + 26), fill=INK, width=3)
    elif weather == "snowy":
        d.rectangle(box, fill=210)
        # Snowflakes
        for fx in range(x0 + 36, x1 - 24, 58):
            for fy in range(y0 + 36, y1 - 36, 56):
                ox = (fy // 56 % 2) * 24
                px, py = fx + ox, fy
                if px < x1 - 20:
                    for a in (0, 60, 120):
                        rad = math.radians(a)
                        d.line((px - int(11 * math.cos(rad)), py - int(11 * math.sin(rad)),
                                px + int(11 * math.cos(rad)), py + int(11 * math.sin(rad))), fill=WHITE, width=3)
        # Snow drift at bottom
        d.pieslice((x0 - 20, y1 - h // 4, x1 + 20, y1 + h // 4), 180, 360, fill=WHITE, outline=INK, width=3)

# ------------------------------------------------------------------ clock face helper
def draw_clock_face(d, cx, cy, r, time_str):
    d.ellipse((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), fill=225, outline=INK, width=5)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=4)
    # 12 tick marks + 12, 3, 6, 9 numerals
    for i in range(12):
        a = math.radians(i * 30 - 90)
        r0 = r - (18 if i % 3 == 0 else 11)
        d.line((cx + int(r0 * math.cos(a)), cy + int(r0 * math.sin(a)),
                cx + int((r - 3) * math.cos(a)), cy + int((r - 3) * math.sin(a))), fill=INK, width=4 if i % 3 == 0 else 2)
    f = font("sans", max(20, int(r * 0.25)))
    for num, deg in [("12", -90), ("3", 0), ("6", 90), ("9", 180)]:
        a = math.radians(deg)
        ctext(d, cx + int((r - 32) * math.cos(a)), cy + int((r - 32) * math.sin(a)), num, f)
    hh, mm = [int(x) for x in time_str.split(":")]
    # Minute hand
    ma = math.radians(mm * 6 - 90)
    d.line((cx, cy, cx + int(r * 0.72 * math.cos(ma)), cy + int(r * 0.72 * math.sin(ma))), fill=INK, width=6)
    # Hour hand
    ha = math.radians(((hh % 12) + mm / 60.0) * 30 - 90)
    d.line((cx, cy, cx + int(r * 0.48 * math.cos(ha)), cy + int(r * 0.48 * math.sin(ha))), fill=INK, width=9)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=INK)

# ------------------------------------------------------------------ slot coordinates
SLOTS = {
    "sky": (45, 45, 1155, 290),
    "wall_left": (55, 115, 345, 405),
    "wall_right": (855, 115, 1145, 405),
    "back_center": (405, 105, 795, 595),
    "back_left": (55, 130, 365, 575),
    "back_right": (835, 130, 1145, 575),
    "table": (240, 690, 960, 1120),
    "mid_center": (380, 660, 820, 1120),
    "mid_left": (55, 670, 355, 1180),
    "mid_right": (845, 670, 1145, 1180),
    "floor_left": (55, 1130, 365, 1435),
    "floor_right": (835, 1130, 1145, 1435),
    "ground": (45, 1120, 1155, 1455),
}

# ------------------------------------------------------------------ table items
def draw_table_item(d, item, cx, ty):
    # ty is tabletop y; item sits on top of ty
    tp = item["type"]
    st = item.get("state", "")
    if tp == "teapot":
        # Body
        d.ellipse((cx - 58, ty - 95, cx + 58, ty - 4), fill=236, outline=INK, width=5)
        # Lid + knob
        d.ellipse((cx - 32, ty - 108, cx + 32, ty - 84), fill=215, outline=INK, width=4)
        d.ellipse((cx - 10, ty - 122, cx + 10, ty - 104), fill=INK)
        # Handle (left) & spout (right)
        d.arc((cx - 94, ty - 84, cx - 42, ty - 20), 90, 270, fill=INK, width=7)
        d.polygon([(cx + 52, ty - 56), (cx + 96, ty - 96), (cx + 102, ty - 84), (cx + 56, ty - 34)], fill=236, outline=INK, width=4)
        if st == "steaming":
            for sx in (cx + 95, cx + 112, cx + 80):
                pts = [(sx, ty - 106), (sx - 10, ty - 134), (sx + 10, ty - 160), (sx - 6, ty - 188)]
                d.line(pts, fill=INK, width=4)
        return (cx - 100, ty - 195, cx + 125, ty + 6)
    elif tp in ("pie", "pastry_tray"):
        # Plate / pie tin
        d.ellipse((cx - 96, ty - 54, cx + 96, ty + 6), fill=235, outline=INK, width=5)
        if st == "whole":
            d.ellipse((cx - 82, ty - 48, cx + 82, ty - 4), fill=210, outline=INK, width=4)
            # Lattice crust
            for dx in range(-50, 55, 25):
                d.line((cx + dx - 18, ty - 44, cx + dx + 18, ty - 8), fill=INK, width=3)
                d.line((cx + dx + 18, ty - 44, cx + dx - 18, ty - 8), fill=INK, width=3)
        elif st == "one_missing":
            d.pieslice((cx - 82, ty - 48, cx + 82, ty - 4), 25, 335, fill=210, outline=INK, width=4)
            # Crumbs in missing wedge
            for dx, dy in [(42, -24), (56, -18), (48, -32), (62, -26)]:
                d.ellipse((cx + dx - 3, ty + dy - 3, cx + dx + 3, ty + dy + 3), fill=INK)
        elif st == "half_eaten":
            d.pieslice((cx - 82, ty - 52, cx + 82, ty - 4), 90, 270, fill=210, outline=INK, width=4)
            d.line((cx, ty - 52, cx, ty - 4), fill=INK, width=4)
            for dx, dy in [(22, -20), (40, -30), (54, -18), (30, -36)]:
                d.ellipse((cx + dx - 4, ty + dy - 4, cx + dx + 4, ty + dy + 4), fill=INK)
        elif st == "crumbs_only":
            for dx, dy in [(-45, -24), (-18, -30), (8, -18), (36, -26), (52, -16), (-28, -14), (18, -34)]:
                d.ellipse((cx + dx - 4, ty + dy - 4, cx + dx + 4, ty + dy + 4), fill=INK)
        return (cx - 102, ty - 62, cx + 102, ty + 14)
    elif tp == "candle":
        # Brass candlestick holder
        d.ellipse((cx - 46, ty - 18, cx + 46, ty + 6), fill=210, outline=INK, width=4)
        d.rectangle((cx - 14, ty - 34, cx + 14, ty - 12), fill=210, outline=INK, width=4)
        if st == "stub_melted":
            d.rectangle((cx - 18, ty - 62, cx + 18, ty - 32), fill=WHITE, outline=INK, width=4)
            # Melted wax drips
            d.ellipse((cx - 28, ty - 44, cx - 10, ty - 20), fill=WHITE, outline=INK, width=3)
            d.ellipse((cx + 10, ty - 48, cx + 26, ty - 18), fill=WHITE, outline=INK, width=3)
            d.line((cx, ty - 62, cx + 4, ty - 74), fill=INK, width=4)
            return (cx - 52, ty - 85, cx + 52, ty + 12)
        else:
            d.rectangle((cx - 16, ty - 156, cx + 16, ty - 32), fill=WHITE, outline=INK, width=4)
            d.line((cx, ty - 156, cx, ty - 172), fill=INK, width=4)
            if st == "tall_lit":
                d.polygon([(cx, ty - 216), (cx - 16, ty - 182), (cx, ty - 170), (cx + 16, ty - 182)], fill=235, outline=INK, width=4)
                for a in range(-60, 65, 30):
                    rad = math.radians(a - 90)
                    d.line((cx + int(24 * math.cos(rad)), ty - 190 + int(24 * math.sin(rad)),
                            cx + int(42 * math.cos(rad)), ty - 190 + int(42 * math.sin(rad))), fill=INK, width=3)
            return (cx - 52, ty - 225, cx + 52, ty + 12)
    elif tp == "book":
        if st == "open_flat":
            d.polygon([(cx - 88, ty - 14), (cx - 72, ty - 64), (cx, ty - 52), (cx, ty - 4)], fill=WHITE, outline=INK, width=4)
            d.polygon([(cx + 88, ty - 14), (cx + 72, ty - 64), (cx, ty - 52), (cx, ty - 4)], fill=WHITE, outline=INK, width=4)
            for dy in (-44, -32, -20):
                d.line((cx - 62, ty + dy, cx - 12, ty + dy + 6), fill=MID, width=2)
                d.line((cx + 12, ty + dy + 6, cx + 62, ty + dy), fill=MID, width=2)
        else:  # closed_stack
            for i, w_ in enumerate([82, 74, 68]):
                yb = ty - i * 26
                d.rectangle((cx - w_, yb - 24, cx + w_, yb), fill=230 - i * 15, outline=INK, width=4)
                d.line((cx - w_ + 18, yb - 12, cx + w_ - 18, yb - 12), fill=INK, width=2)
        return (cx - 94, ty - 88, cx + 94, ty + 8)
    elif tp == "lamp":
        # Base
        d.ellipse((cx - 42, ty - 20, cx + 42, ty + 4), fill=190, outline=INK, width=4)
        d.rectangle((cx - 10, ty - 100, cx + 10, ty - 16), fill=190, outline=INK, width=4)
        # Shade
        d.polygon([(cx - 66, ty - 95), (cx - 42, ty - 165), (cx + 42, ty - 165), (cx + 66, ty - 95)],
                  fill=WHITE if st == "on_glowing" else 200, outline=INK, width=5)
        if st == "on_glowing":
            for a in range(-150, -25, 25):
                rad = math.radians(a)
                d.line((cx + int(76 * math.cos(rad)), ty - 130 + int(60 * math.sin(rad)),
                        cx + int(102 * math.cos(rad)), ty - 130 + int(82 * math.sin(rad))), fill=INK, width=4)
            # Downward light rays
            for dx in (-44, 0, 44):
                d.line((cx + dx, ty - 88, cx + int(dx * 1.4), ty - 30), fill=MID, width=3)
        return (cx - 105, ty - 200, cx + 105, ty + 10)
    elif tp == "envelope":
        d.rectangle((cx - 78, ty - 70, cx + 78, ty - 2), fill=WHITE, outline=INK, width=4)
        if st == "torn_open":
            d.polygon([(cx - 78, ty - 70), (cx - 10, ty - 116), (cx + 18, ty - 98), (cx + 78, ty - 70)], fill=236, outline=INK, width=4)
            # Letter peeking out
            d.rectangle((cx - 56, ty - 94, cx + 56, ty - 68), fill=WHITE, outline=INK, width=3)
        else:
            d.line((cx - 78, ty - 70, cx, ty - 28), fill=INK, width=4)
            d.line((cx + 78, ty - 70, cx, ty - 28), fill=INK, width=4)
        if st == "stamped":
            d.rectangle((cx + 38, ty - 62, cx + 68, ty - 34), fill=210, outline=INK, width=3)
        elif st == "unstamped":
            # Dashed empty stamp corner to be crystal clear? No, just clean blank corner + address lines!
            for dy in (-32, -20, -10):
                d.line((cx - 54, ty + dy, cx + 14, ty + dy), fill=MID, width=3)
        return (cx - 86, ty - 122, cx + 86, ty + 8)
    elif tp == "vase":
        d.polygon([(cx - 34, ty - 2), (cx - 52, ty - 66), (cx - 28, ty - 116), (cx + 28, ty - 116), (cx + 52, ty - 66), (cx + 34, ty - 2)],
                  fill=236, outline=INK, width=5)
        # Flowers
        for dx, dy in [(-32, -162), (0, -178), (34, -158)]:
            d.line((cx, ty - 116, cx + dx, ty + dy), fill=INK, width=4)
            d.ellipse((cx + dx - 18, ty + dy - 18, cx + dx + 18, ty + dy + 18), fill=WHITE, outline=INK, width=4)
            d.ellipse((cx + dx - 6, ty + dy - 6, cx + dx + 6, ty + dy + 6), fill=INK)
        if st == "cracked":
            d.line([(cx + 6, ty - 112), (cx - 14, ty - 80), (cx + 12, ty - 54), (cx - 8, ty - 16)], fill=INK, width=6)
        return (cx - 64, ty - 200, cx + 64, ty + 8)
    elif tp == "cup":
        if st == "two_cups":
            for ox in (-56, 56):
                d.rectangle((cx + ox - 30, ty - 64, cx + ox + 30, ty - 4), fill=WHITE, outline=INK, width=4)
                d.arc((cx + ox + 20, ty - 54, cx + ox + 48, ty - 18), -90, 90, fill=INK, width=5)
                d.ellipse((cx + ox - 42, ty - 10, cx + ox + 42, ty + 6), fill=225, outline=INK, width=4)
            return (cx - 105, ty - 75, cx + 105, ty + 12)
        elif st == "broken":
            d.polygon([(cx - 46, ty - 4), (cx - 38, ty - 56), (cx - 6, ty - 42), (cx - 12, ty - 4)], fill=WHITE, outline=INK, width=4)
            d.polygon([(cx + 4, ty - 4), (cx + 12, ty - 38), (cx + 46, ty - 28), (cx + 42, ty - 4)], fill=WHITE, outline=INK, width=4)
            d.polygon([(cx - 18, ty - 2), (cx + 6, ty - 14), (cx + 18, ty + 4)], fill=230, outline=INK, width=3)
            return (cx - 56, ty - 66, cx + 56, ty + 12)
        else:
            d.rectangle((cx - 36, ty - 70, cx + 36, ty - 4), fill=WHITE, outline=INK, width=5)
            d.arc((cx + 26, ty - 60, cx + 58, ty - 20), -90, 90, fill=INK, width=6)
            d.ellipse((cx - 50, ty - 10, cx + 50, ty + 6), fill=225, outline=INK, width=4)
            if st == "full_steaming":
                for sx in (cx - 14, cx + 4, cx + 20):
                    d.line([(sx, ty - 80), (sx - 10, ty - 108), (sx + 10, ty - 134), (sx - 6, ty - 160)], fill=INK, width=4)
            return (cx - 60, ty - 170, cx + 66, ty + 12)
    elif tp == "glasses":
        d.ellipse((cx - 66, ty - 44, cx - 10, ty - 2), fill=WHITE, outline=INK, width=5)
        d.ellipse((cx + 10, ty - 44, cx + 66, ty - 2), fill=WHITE, outline=INK, width=5)
        d.arc((cx - 12, ty - 34, cx + 12, ty - 14), 180, 360, fill=INK, width=5)
        d.line((cx - 66, ty - 28, cx - 90, ty - 54), fill=INK, width=4)
        d.line((cx + 66, ty - 28, cx + 90, ty - 54), fill=INK, width=4)
        return (cx - 96, ty - 62, cx + 96, ty + 6)
    elif tp == "knitting":
        if st == "tangled_yarn":
            d.ellipse((cx - 48, ty - 64, cx + 48, ty - 4), fill=232, outline=INK, width=4)
            # Wild loops
            d.arc((cx - 88, ty - 90, cx + 20, ty - 10), 0, 290, fill=INK, width=4)
            d.arc((cx - 20, ty - 104, cx + 92, ty - 8), 40, 340, fill=INK, width=4)
            d.line((cx - 75, ty - 22, cx + 78, ty - 86), fill=INK, width=5)
            d.line((cx - 64, ty - 88, cx + 68, ty - 18), fill=INK, width=5)
        else:
            d.ellipse((cx - 46, ty - 86, cx + 46, ty - 4), fill=232, outline=INK, width=5)
            for dy in (-68, -48, -28):
                d.arc((cx - 42, ty + dy - 16, cx + 42, ty + dy + 16), 20, 160, fill=INK, width=3)
            d.line((cx - 68, ty - 80, cx + 68, ty - 20), fill=INK, width=5)
            d.ellipse((cx - 74, ty - 86, cx - 60, ty - 72), fill=INK)
        return (cx - 96, ty - 110, cx + 96, ty + 8)
    elif tp == "scale":
        # Pillar
        d.rectangle((cx - 44, ty - 14, cx + 44, ty + 4), fill=200, outline=INK, width=4)
        d.rectangle((cx - 10, ty - 124, cx + 10, ty - 14), fill=200, outline=INK, width=4)
        tilt = -26 if st == "tilted_left" else 0
        lx, ly = cx - 84, ty - 114 - tilt
        rx, ry = cx + 84, ty - 114 + tilt
        d.line((lx, ly, rx, ry), fill=INK, width=7)
        for px, py in [(lx, ly), (rx, ry)]:
            d.line((px, py, px - 24, py + 48), fill=INK, width=3)
            d.line((px, py, px + 24, py + 48), fill=INK, width=3)
            d.pieslice((px - 34, py + 32, px + 34, py + 64), 0, 180, fill=225, outline=INK, width=4)
        return (cx - 122, ty - 154, cx + 122, ty + 10)
    elif tp == "chess":
        if st == "packed_away":
            d.rectangle((cx - 76, ty - 52, cx + 76, ty - 2), fill=215, outline=INK, width=5)
            d.line((cx - 76, ty - 34, cx + 76, ty - 34), fill=INK, width=4)
            d.rectangle((cx - 14, ty - 42, cx + 14, ty - 26), fill=WHITE, outline=INK, width=3)
            ctext(d, cx, ty - 18, "CHESS", font("sans", 22))
        else:
            # Chessboard + pieces mid-game
            d.polygon([(cx - 100, ty - 4), (cx - 74, ty - 56), (cx + 74, ty - 56), (cx + 100, ty - 4)], fill=WHITE, outline=INK, width=5)
            for i in range(1, 4):
                y = ty - 4 - i * 13
                d.line((cx - 100 + i * 6, y, cx + 100 - i * 6, y), fill=INK, width=2)
            for px, py, col in [(-46, -24, INK), (-12, -40, WHITE), (24, -22, INK), (48, -38, WHITE), (0, -16, INK)]:
                d.polygon([(cx + px - 10, ty + py), (cx + px, ty + py - 34), (cx + px + 10, ty + py)], fill=col, outline=INK, width=3)
                d.ellipse((cx + px - 8, ty + py - 44, cx + px + 8, ty + py - 28), fill=col, outline=INK, width=3)
        return (cx - 106, ty - 96, cx + 106, ty + 8)
    return (cx - 50, ty - 80, cx + 50, ty)

# ------------------------------------------------------------------ main prop renderer
def draw_prop(d, p):
    tp = p["type"]
    box = SLOTS[p["slot"]]
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    sub_bboxes = {}

    if tp == "sky":
        draw_weather(d, box, p["weather"])
        return box, sub_bboxes

    elif tp == "window":
        # Curtains
        d.rectangle((x0 - 24, y0 - 12, x1 + 24, y0 + 12), fill=190, outline=INK, width=4)
        d.rectangle((x0, y0, x1, y1), fill=WHITE, outline=INK, width=6)
        inner = (x0 + 18, y0 + 18, x1 - 18, y1 - 18)
        draw_weather(d, inner, p["weather"])
        # Mullions
        d.rectangle(inner, outline=INK, width=5)
        d.line((cx, inner[1], cx, inner[3]), fill=INK, width=6)
        d.line((inner[0], cy, inner[2], cy), fill=INK, width=6)
        # Sill
        d.rectangle((x0 - 18, y1 - 4, x1 + 18, y1 + 22), fill=225, outline=INK, width=5)
        return (x0 - 24, y0 - 14, x1 + 24, y1 + 24), sub_bboxes

    elif tp == "wall_clock":
        r = min(x1 - x0, y1 - y0) // 2 - 12
        draw_clock_face(d, cx, cy, r, p["time"])
        return (cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), sub_bboxes

    elif tp == "clock_tower":
        # Brick/stone tower
        d.rectangle((cx - 120, y0 + 95, cx + 120, y1 + 40), fill=236, outline=INK, width=5)
        # Steep roof
        d.polygon([(cx - 138, y0 + 95), (cx, y0 - 10), (cx + 138, y0 + 95)], fill=185, outline=INK, width=5)
        hatch_rect(d, (cx - 115, y0 + 100, cx + 115, y1 + 35), step=26, fill=215, width=2, diag=False)
        draw_clock_face(d, cx, y0 + 235, 92, p["time"])
        return (cx - 110, y0 + 130, cx + 110, y0 + 340), sub_bboxes

    elif tp == "calendar":
        d.rectangle((x0 + 20, y0 + 18, x1 - 20, y1 - 18), fill=WHITE, outline=INK, width=5)
        d.rectangle((x0 + 20, y0 + 18, x1 - 20, y0 + 82), fill=INK)
        # Rings
        for rx in (x0 + 68, cx, x1 - 68):
            d.ellipse((rx - 10, y0 + 4, rx + 10, y0 + 32), fill=WHITE, outline=INK, width=4)
        parts = p["text"].split()
        mon = parts[0]
        day = parts[1] if len(parts) > 1 else ""
        ctext(d, cx, y0 + 52, mon, font("bold", 38), fill=WHITE)
        ctext(d, cx, y0 + 178, day, font("bold", 94), fill=INK)
        return (x0 + 14, y0 + 4, x1 - 14, y1 - 12), sub_bboxes

    elif tp == "thermometer":
        d.rounded_rectangle((cx - 72, y0 + 10, cx + 72, y1 - 10), 20, fill=WHITE, outline=INK, width=5)
        # Mercury tube
        d.rectangle((cx - 38, y0 + 36, cx - 22, y1 - 74), fill=235, outline=INK, width=3)
        temp_num = int(p["temp"].split()[0])
        frac = max(0.15, min(0.92, (temp_num - 15) / 80.0))
        top_m = int((y1 - 74) - frac * ((y1 - 74) - (y0 + 42)))
        d.rectangle((cx - 35, top_m, cx - 25, y1 - 74), fill=INK)
        d.ellipse((cx - 48, y1 - 84, cx - 12, y1 - 48), fill=INK, outline=INK, width=3)
        ctext(d, cx + 22, cy - 10, p["temp"].replace(" ", "°"), font("sans", 44), fill=INK)
        return (cx - 78, y0 + 4, cx + 78, y1 - 4), sub_bboxes

    elif tp == "door_sign":
        # Glass door panel + hanging sign
        d.rectangle((x0 + 10, y0, x1 - 10, y1), fill=244, outline=INK, width=5)
        d.rectangle((x0 + 34, y0 + 28, x1 - 34, y1 - 110), fill=WHITE, outline=INK, width=4)
        # Hanging strings
        d.line((cx, y0 + 82, cx - 72, y0 + 150), fill=INK, width=4)
        d.line((cx, y0 + 82, cx + 72, y0 + 150), fill=INK, width=4)
        d.ellipse((cx - 8, y0 + 74, cx + 8, y0 + 90), fill=INK)
        d.rounded_rectangle((cx - 106, y0 + 148, cx + 106, y0 + 258), 14, fill=INK if p["sign"] == "CLOSED" else WHITE, outline=INK, width=5)
        ctext(d, cx, y0 + 203, p["sign"], font("bold", 44), fill=WHITE if p["sign"] == "CLOSED" else INK)
        return (cx - 114, y0 + 140, cx + 114, y0 + 266), sub_bboxes

    elif tp == "shop_front":
        d.rectangle((x0, y0 + 40, x1, y1 + 80), fill=242, outline=INK, width=5)
        # Awning
        d.rectangle((x0 - 12, y0 + 40, x1 + 12, y0 + 118), fill=210, outline=INK, width=5)
        for sx in range(x0, x1, 44):
            d.rectangle((sx, y0 + 40, sx + 22, y0 + 118), fill=165)
        ctext(d, cx, y0 + 20, p.get("label", "SHOP"), font("bold", 34), fill=INK)
        # Shop window + sign
        d.rectangle((x0 + 28, y0 + 146, x1 - 28, y1 - 20), fill=WHITE, outline=INK, width=4)
        d.rounded_rectangle((cx - 98, y0 + 196, cx + 98, y0 + 288), 12, fill=INK if p["sign"] == "CLOSED" else WHITE, outline=INK, width=5)
        ctext(d, cx, y0 + 242, p["sign"], font("bold", 40), fill=WHITE if p["sign"] == "CLOSED" else INK)
        return (cx - 106, y0 + 188, cx + 106, y0 + 296), sub_bboxes

    elif tp == "chalkboard":
        d.rectangle((x0 + 12, y0 + 30, x1 - 12, y0 + 290), fill=42, outline=INK, width=10)
        d.rectangle((x0 + 24, y0 + 42, x1 - 24, y0 + 278), outline=180, width=3)
        ctext(d, cx, y0 + 100, "TODAY'S BOARD", font("sans", 28), fill=210)
        ctext(d, cx, y0 + 190, p["text"], font("bold", 48), fill=WHITE)
        return (x0 + 6, y0 + 24, x1 - 6, y0 + 296), sub_bboxes

    elif tp == "departure_board":
        d.rectangle((x0 - 20, y0 + 20, x1 + 20, y0 + 260), fill=36, outline=INK, width=8)
        d.line((x0 - 20, y0 + 90, x1 + 20, y0 + 90), fill=180, width=3)
        ctext(d, cx, y0 + 55, "NEXT DEPARTURE", font("sans", 32), fill=220)
        ctext(d, cx, y0 + 178, p["text"], font("bold", 46), fill=WHITE)
        return (x0 - 26, y0 + 14, x1 + 26, y0 + 266), sub_bboxes

    elif tp == "fireplace":
        # Mantel & surround
        d.rectangle((x0 - 15, y0 + 40, x1 + 15, y0 + 82), fill=215, outline=INK, width=5)
        d.rectangle((x0 + 10, y0 + 82, x1 - 10, y1 + 40), fill=232, outline=INK, width=5)
        # Hearth opening
        hx0, hy0, hx1, hy1 = x0 + 68, y0 + 160, x1 - 68, y1 + 40
        d.rectangle((hx0, hy0, hx1, hy1), fill=44 if p["state"] == "unlit_cold" else 70, outline=INK, width=5)
        # Logs
        d.rounded_rectangle((hx0 + 36, hy1 - 56, hx1 - 36, hy1 - 18), 12, fill=140, outline=INK, width=4)
        if p["state"] == "blazing":
            d.polygon([(cx - 54, hy1 - 44), (cx - 24, hy0 + 42), (cx, hy1 - 80), (cx + 28, hy0 + 28), (cx + 56, hy1 - 44)],
                      fill=WHITE, outline=INK, width=4)
            d.polygon([(cx - 26, hy1 - 44), (cx, hy0 + 96), (cx + 26, hy1 - 44)], fill=220, outline=INK, width=3)
        elif p["state"] == "embers":
            for ex in range(hx0 + 54, hx1 - 46, 36):
                d.ellipse((ex - 10, hy1 - 48, ex + 10, hy1 - 28), fill=230, outline=INK, width=3)
                d.line((ex, hy1 - 54, ex - 6, hy1 - 88), fill=210, width=3)
        return (hx0 - 12, hy0 - 12, hx1 + 12, hy1 + 12), sub_bboxes

    elif tp == "bookshelf":
        d.rectangle((x0, y0 + 20, x1, y1 + 30), fill=218, outline=INK, width=6)
        for row in range(3):
            sy = y0 + 40 + row * 145
            d.rectangle((x0 + 16, sy, x1 - 16, sy + 128), fill=246, outline=INK, width=4)
            # Books across shelf
            bx = x0 + 24
            idx = 0
            while bx < x1 - 50:
                bw = 26 + (idx * 7) % 16
                bh = 96 + (idx * 11) % 24
                if p["state"] == "missing_gap" and row == 1 and 2 <= idx <= 4:
                    bx += bw + 4
                    idx += 1
                    continue
                d.rectangle((bx, sy + 126 - bh, bx + bw, sy + 126), fill=190 + (idx % 3) * 20, outline=INK, width=3)
                bx += bw + 4
                idx += 1
        return (x0 - 8, y0 + 14, x1 + 8, y1 + 36), sub_bboxes

    elif tp in ("table_center", "desk_center"):
        ty = y0 + 140
        # Tabletop
        d.rectangle((x0, ty, x1, ty + 34), fill=215, outline=INK, width=5)
        if tp == "desk_center":
            d.rectangle((x0 + 26, ty + 34, x0 + 210, y1), fill=226, outline=INK, width=5)
            d.rectangle((x1 - 210, ty + 34, x1 - 26, y1), fill=226, outline=INK, width=5)
            for dy in (ty + 80, ty + 180, ty + 280):
                d.ellipse((x0 + 110, dy, x0 + 126, dy + 16), fill=INK)
                d.ellipse((x1 - 126, dy, x1 - 110, dy + 16), fill=INK)
        else:
            # 4 legs
            for lx in (x0 + 36, x1 - 68):
                d.rectangle((lx, ty + 34, lx + 32, y1), fill=210, outline=INK, width=5)
        pos_map = {"left": x0 + 180, "center": cx, "right": x1 - 180}
        for it in p.get("items", []):
            ib = draw_table_item(d, it, pos_map[it["pos"]], ty)
            if "fact" in it:
                sub_bboxes[it["fact"]] = ib
        return box, sub_bboxes

    elif tp == "side_table":
        ty = y0 + 180
        d.rectangle((x0 + 10, ty, x1 - 10, ty + 28), fill=215, outline=INK, width=5)
        d.rectangle((x0 + 34, ty + 28, x0 + 58, y1 - 20), fill=210, outline=INK, width=4)
        d.rectangle((x1 - 58, ty + 28, x1 - 34, y1 - 20), fill=210, outline=INK, width=4)
        pos_map = {"left": x0 + 96, "center": cx, "right": x1 - 96}
        for it in p.get("items", []):
            ib = draw_table_item(d, it, pos_map[it["pos"]], ty)
            if "fact" in it:
                sub_bboxes[it["fact"]] = ib
        return box, sub_bboxes

    elif tp == "umbrella_stand":
        # Stand cylinder
        d.rectangle((cx - 56, y1 - 180, cx + 56, y1 - 12), fill=216, outline=INK, width=5)
        d.ellipse((cx - 56, y1 - 196, cx + 56, y1 - 164), fill=236, outline=INK, width=4)
        # Umbrella inside
        d.polygon([(cx - 24, y1 - 180), (cx - 10, y1 - 320), (cx + 16, y1 - 320), (cx + 28, y1 - 180)], fill=170, outline=INK, width=4)
        d.arc((cx - 12, y1 - 365, cx + 38, y1 - 305), 180, 360, fill=INK, width=7)
        if p["state"] == "wet_puddle":
            # Big puddle + water drops
            d.ellipse((cx - 115, y1 - 38, cx + 115, y1 + 18), fill=205, outline=INK, width=4)
            for dx, dy in [(-36, -240), (34, -220), (-26, -150), (42, -130)]:
                d.polygon([(cx + dx, y1 + dy - 16), (cx + dx - 8, y1 + dy), (cx + dx + 8, y1 + dy)], fill=INK)
        return (cx - 120, y1 - 375, cx + 120, y1 + 22), sub_bboxes

    elif tp == "cat":
        st = p["state"]
        if st == "none":
            return (0, 0, 0, 0), sub_bboxes
        if st == "sleeping_rug":
            d.ellipse((cx - 72, y1 - 120, cx + 72, y1 - 30), fill=195, outline=INK, width=5)
            d.ellipse((cx - 88, y1 - 106, cx - 26, y1 - 48), fill=215, outline=INK, width=4)
            # Ears
            d.polygon([(cx - 80, y1 - 98), (cx - 72, y1 - 126), (cx - 58, y1 - 104)], fill=215, outline=INK, width=3)
            d.polygon([(cx - 52, y1 - 104), (cx - 42, y1 - 126), (cx - 34, y1 - 96)], fill=215, outline=INK, width=3)
            # Closed sleeping eyes + Zzz
            d.arc((cx - 74, y1 - 84, cx - 58, y1 - 72), 0, 180, fill=INK, width=3)
            d.arc((cx - 54, y1 - 84, cx - 38, y1 - 72), 0, 180, fill=INK, width=3)
            ctext(d, cx + 32, y1 - 148, "Z z z", font("italic", 34), fill=INK)
            return (cx - 96, y1 - 170, cx + 82, y1 - 20), sub_bboxes
        else:
            # Sitting cat
            by = y1 - 30 if st != "on_windowsill" else cy + 70
            d.ellipse((cx - 44, by - 110, cx + 44, by), fill=195, outline=INK, width=5)
            d.ellipse((cx - 34, by - 166, cx + 34, by - 100), fill=215, outline=INK, width=4)
            d.polygon([(cx - 30, by - 154), (cx - 24, by - 188), (cx - 8, by - 162)], fill=215, outline=INK, width=4)
            d.polygon([(cx + 8, by - 162), (cx + 24, by - 188), (cx + 30, by - 154)], fill=215, outline=INK, width=4)
            d.ellipse((cx - 16, by - 140, cx - 8, by - 132), fill=INK)
            d.ellipse((cx + 8, by - 140, cx + 16, by - 132), fill=INK)
            d.arc((cx + 36, by - 90, cx + 96, by - 10), -60, 110, fill=INK, width=7)
            if st == "by_bowl":
                d.polygon([(cx - 110, by), (cx - 96, by - 28), (cx - 52, by - 28), (cx - 42, by)], fill=230, outline=INK, width=4)
            return (cx - 114, by - 196, cx + 102, by + 10), sub_bboxes

    elif tp == "garden_gate":
        # Fence posts on sides
        d.rectangle((x0, y0 + 80, x0 + 34, y1), fill=215, outline=INK, width=5)
        d.rectangle((x1 - 34, y0 + 80, x1, y1), fill=215, outline=INK, width=5)
        if p["state"] == "closed":
            for px in range(x0 + 48, x1 - 54, 42):
                d.polygon([(px, y1 - 10), (px, y0 + 135), (px + 14, y0 + 105), (px + 28, y0 + 135), (px + 28, y1 - 10)],
                          fill=WHITE, outline=INK, width=4)
            d.rectangle((x0 + 34, y0 + 210, x1 - 34, y0 + 236), fill=228, outline=INK, width=4)
            d.rectangle((x0 + 34, y1 - 110, x1 - 34, y1 - 84), fill=228, outline=INK, width=4)
            # Latch
            d.rectangle((x1 - 54, y0 + 204, x1 - 18, y0 + 242), fill=INK)
        else:
            # Gate swung wide open (foreshortened to left)
            d.polygon([(x0 + 34, y0 + 115), (x0 + 145, y0 + 160), (x0 + 145, y1 + 36), (x0 + 34, y1 - 10)],
                      fill=240, outline=INK, width=5)
            d.line((x0 + 34, y0 + 210, x0 + 145, y0 + 250), fill=INK, width=5)
            d.line((x0 + 34, y1 - 95, x0 + 145, y1 - 50), fill=INK, width=5)
            # Wide open path arrow/stones in middle
            for sy in (y1 - 80, y1 - 30):
                d.ellipse((cx - 42, sy, cx + 42, sy + 28), fill=225, outline=INK, width=3)
        return (x0 - 8, y0 + 75, x1 + 8, y1 + 42), sub_bboxes

    elif tp == "watering_can":
        if p["state"] == "tipped_puddle":
            # Tipped on side + puddle
            d.ellipse((cx - 120, y1 - 54, cx + 110, y1 + 14), fill=205, outline=INK, width=4)
            d.rectangle((cx - 72, y1 - 134, cx + 24, y1 - 44), fill=220, outline=INK, width=5)
            d.line((cx + 24, y1 - 74, cx + 96, y1 - 48), fill=INK, width=10)
            d.ellipse((cx + 86, y1 - 66, cx + 114, y1 - 32), fill=220, outline=INK, width=4)
            d.arc((cx - 110, y1 - 130, cx - 50, y1 - 50), 90, 270, fill=INK, width=7)
        else:
            d.rectangle((cx - 54, y1 - 170, cx + 44, y1 - 30), fill=225, outline=INK, width=5)
            d.line((cx + 44, y1 - 70, cx + 108, y1 - 140), fill=INK, width=10)
            d.ellipse((cx + 96, y1 - 156, cx + 128, y1 - 120), fill=225, outline=INK, width=4)
            d.arc((cx - 94, y1 - 164, cx - 34, y1 - 64), 90, 270, fill=INK, width=7)
            d.arc((cx - 46, y1 - 216, cx + 36, y1 - 136), 180, 360, fill=INK, width=7)
        return (cx - 124, y1 - 224, cx + 132, y1 + 18), sub_bboxes

    elif tp == "basket":
        d.polygon([(cx - 88, y1 - 130), (cx - 68, y1 - 24), (cx + 68, y1 - 24), (cx + 88, y1 - 130)], fill=225, outline=INK, width=5)
        hatch_rect(d, (cx - 68, y1 - 124, cx + 68, y1 - 28), step=18, fill=165, width=2)
        d.arc((cx - 72, y1 - 220, cx + 72, y1 - 56), 180, 360, fill=INK, width=8)
        if p["state"] == "full_apples":
            for ax, ay in [(-46, -138), (-14, -152), (22, -148), (50, -136), (-26, -124), (10, -126)]:
                d.ellipse((cx + ax - 22, y1 + ay - 22, cx + ax + 22, y1 + ay + 22), fill=190, outline=INK, width=4)
                d.line((cx + ax, y1 + ay - 22, cx + ax + 4, y1 + ay - 32), fill=INK, width=3)
        elif p["state"] == "bread_loaves":
            for lx in (-34, 24):
                d.ellipse((cx + lx - 38, y1 - 166, cx + lx + 38, y1 - 108), fill=236, outline=INK, width=4)
                d.line((cx + lx - 16, y1 - 152, cx + lx + 6, y1 - 134), fill=INK, width=3)
        return (cx - 96, y1 - 228, cx + 96, y1 - 14), sub_bboxes

    elif tp == "mailbox":
        d.rectangle((cx - 14, y1 - 210, cx + 14, y1), fill=200, outline=INK, width=5)
        d.rounded_rectangle((cx - 78, y1 - 310, cx + 78, y1 - 205), 36, fill=232, outline=INK, width=5)
        d.line((cx - 32, y1 - 310, cx - 32, y1 - 205), fill=INK, width=4)
        st = p["state"]
        if st == "flag_up":
            d.line((cx + 28, y1 - 255, cx + 28, y1 - 365), fill=INK, width=7)
            d.rectangle((cx + 28, y1 - 365, cx + 78, y1 - 332), fill=INK)
        elif st == "flag_down":
            d.line((cx + 28, y1 - 255, cx + 94, y1 - 255), fill=INK, width=7)
            d.rectangle((cx + 68, y1 - 255, cx + 98, y1 - 228), fill=INK)
        elif st == "overflowing":
            for dx, dy in [(-112, -290), (-98, -264), (-118, -238)]:
                d.rectangle((cx + dx, y1 + dy, cx + dx + 68, y1 + dy + 34), fill=WHITE, outline=INK, width=4)
        elif st == "empty":
            # Open front door showing empty dark interior
            d.rectangle((cx - 110, y1 - 210, cx - 78, y1 - 135), fill=220, outline=INK, width=4)
            d.ellipse((cx - 76, y1 - 296, cx - 36, y1 - 216), fill=45, outline=INK, width=4)
        return (cx - 124, y1 - 374, cx + 106, y1 - 130), sub_bboxes

    elif tp == "porch_steps":
        # Cozy front door above steps
        d.rectangle((cx - 88, y0 + 20, cx + 88, y0 + 185), fill=226, outline=INK, width=5)
        d.rectangle((cx - 64, y0 + 42, cx + 64, y0 + 115), fill=WHITE, outline=INK, width=3)
        d.ellipse((cx + 56, y0 + 132, cx + 70, y0 + 146), fill=INK)
        # Three wide steps
        for i in range(3):
            sy = y0 + 180 + i * 95
            d.rectangle((x0 - 40 - i * 35, sy, x1 + 40 + i * 35, sy + 95), fill=242 - i * 8, outline=INK, width=5)
        st = p.get("ground", "") or p.get("footprints", "")
        if st == "cat_prints":
            for px, py in [(cx - 70, y0 + 230), (cx - 20, y0 + 315), (cx + 35, y0 + 405), (cx + 80, y0 + 445)]:
                d.ellipse((px - 10, py - 8, px + 10, py + 8), fill=INK)
                for tx, ty in [(-12, -14), (-4, -18), (6, -18), (14, -12)]:
                    d.ellipse((px + tx - 4, py + ty - 4, px + tx + 4, py + ty + 4), fill=INK)
        elif st == "muddy_boots":
            for px, py in [(cx - 60, y0 + 225), (cx + 10, y0 + 320), (cx - 25, y0 + 415)]:
                d.rounded_rectangle((px - 18, py - 24, px + 18, py + 12), 10, fill=INK)
                d.rectangle((px - 15, py + 16, px + 15, py + 34), fill=INK)
        elif st == "wet_puddles":
            d.ellipse((cx - 130, y0 + 390, cx + 90, y0 + 455), fill=190, outline=INK, width=4)
        elif st == "fallen_leaves":
            for lx, ly in [(cx - 120, y0 + 225), (cx + 90, y0 + 235), (cx - 40, y0 + 325), (cx + 130, y0 + 410), (cx - 90, y0 + 420)]:
                d.polygon([(lx - 22, ly), (lx, ly - 16), (lx + 24, ly), (lx, ly + 16)], fill=200, outline=INK, width=3)
                d.line((lx - 22, ly, lx + 24, ly), fill=INK, width=2)
        return (x0 - 80, y0 + 175, x1 + 80, y0 + 480), sub_bboxes

    elif tp == "ground":
        st = p["state"]
        if st == "wet_puddles":
            for px, py, rx, ry in [(340, 1260, 150, 48), (780, 1340, 180, 56), (560, 1190, 120, 38)]:
                d.ellipse((px - rx, py - ry, px + rx, py + ry), fill=195, outline=INK, width=4)
                d.arc((px - rx + 24, py - ry + 12, px + rx - 24, py + ry - 12), 190, 350, fill=WHITE, width=3)
        elif st == "snow_covered":
            d.rectangle(box, fill=WHITE, outline=INK, width=4)
            for sx in range(120, 1100, 220):
                d.arc((sx - 100, 1180, sx + 140, 1280), 180, 360, fill=MID, width=3)
                d.arc((sx - 60, 1320, sx + 180, 1420), 180, 360, fill=MID, width=3)
        elif st == "fallen_leaves":
            for lx, ly in [(220, 1240), (420, 1320), (640, 1210), (880, 1290), (980, 1390), (310, 1390)]:
                d.polygon([(lx - 26, ly), (lx, ly - 18), (lx + 26, ly), (lx, ly + 18)], fill=200, outline=INK, width=3)
        else:  # dry_pavement
            for sy in (1220, 1340):
                d.line((60, sy, W - 60, sy), fill=190, width=3)
            for sx in (300, 600, 900):
                d.line((sx, 1120, sx, 1455), fill=190, width=3)
        return (120, 1140, 1080, 1440), sub_bboxes

    elif tp == "bicycle":
        wy = y1 - 120
        rx, lx, r = cx + 140, cx - 140, 96
        # Back wheel (always inflated)
        d.ellipse((lx - r, wy - r, lx + r, wy + r), outline=INK, width=10)
        for a in range(0, 180, 30):
            rad = math.radians(a)
            d.line((lx - int(r * math.cos(rad)), wy - int(r * math.sin(rad)),
                    lx + int(r * math.cos(rad)), wy + int(r * math.sin(rad))), fill=MID, width=2)
        # Front wheel
        if p["state"] == "flat_front_tire":
            # Squashed flat bottom with spokes
            for a in range(180, 360, 30):
                rad = math.radians(a)
                d.line((rx, wy, rx + int((r - 6) * math.cos(rad)), wy + int((r - 6) * math.sin(rad))), fill=MID, width=2)
            d.arc((rx - r, wy - r, rx + r, wy + r - 18), 165, 375, fill=INK, width=10)
            d.line((rx - r + 4, wy + r - 38, rx + r - 4, wy + r - 38), fill=INK, width=12)
            d.line((rx - 68, wy + r - 28, rx + 68, wy + r - 28), fill=INK, width=6)
        else:
            d.ellipse((rx - r, wy - r, rx + r, wy + r), outline=INK, width=10)
            for a in range(0, 180, 30):
                rad = math.radians(a)
                d.line((rx - int(r * math.cos(rad)), wy - int(r * math.sin(rad)),
                        rx + int(r * math.cos(rad)), wy + int(r * math.sin(rad))), fill=MID, width=2)
        # Frame
        d.line((lx, wy, cx - 10, wy), fill=INK, width=8)
        d.line((lx, wy, cx - 55, wy - 120), fill=INK, width=8)
        d.line((cx - 55, wy - 120, cx + 96, wy - 120), fill=INK, width=8)
        d.line((cx - 10, wy, cx + 96, wy - 120), fill=INK, width=8)
        d.line((rx, wy, cx + 84, wy - 170), fill=INK, width=8)
        # Handlebars & seat
        d.line((cx + 62, wy - 170, cx + 114, wy - 170), fill=INK, width=8)
        d.rectangle((cx - 88, wy - 144, cx - 26, wy - 124), fill=INK)
        if p["state"] == "flat_front_tire":
            return (rx - r - 18, wy - r - 12, rx + r + 18, wy + r + 8), sub_bboxes
        return (lx - r - 10, wy - 180, rx + r + 10, wy + r + 10), sub_bboxes

    elif tp == "park_bench":
        by = y1 - 150
        d.rectangle((x0, by - 95, x1, by - 25), fill=224, outline=INK, width=5)
        d.line((x0, by - 60, x1, by - 60), fill=INK, width=4)
        d.rectangle((x0 - 10, by - 10, x1 + 10, by + 22), fill=210, outline=INK, width=5)
        d.rectangle((x0 + 18, by + 22, x0 + 40, y1), fill=INK)
        d.rectangle((x1 - 40, by + 22, x1 - 18, y1), fill=INK)
        if p.get("item") == "paint_bucket":
            d.rectangle((cx - 38, by - 80, cx + 38, by - 10), fill=WHITE, outline=INK, width=4)
            d.arc((cx - 38, by - 110, cx + 38, by - 50), 180, 360, fill=INK, width=4)
        elif p.get("item") == "umbrella_open":
            d.pieslice((cx - 90, by - 120, cx + 90, by + 10), 180, 360, fill=195, outline=INK, width=5)
            d.line((cx, by - 120, cx, by - 10), fill=INK, width=6)
        return (x0 - 14, by - 130, x1 + 14, y1 + 4), sub_bboxes

    elif tp == "birdcage":
        # Dome cage hanging from top
        d.line((cx, y0, cx, y0 + 55), fill=INK, width=5)
        d.pieslice((cx - 96, y0 + 55, cx + 96, y0 + 235), 180, 360, fill=WHITE, outline=INK, width=5)
        d.rectangle((cx - 96, y0 + 145, cx + 96, y0 + 365), fill=WHITE, outline=INK, width=5)
        for bx in range(cx - 64, cx + 70, 32):
            d.line((bx, y0 + 75, bx, y0 + 365), fill=INK, width=3)
        d.rectangle((cx - 106, y0 + 365, cx + 106, y0 + 390), fill=200, outline=INK, width=5)
        if p["state"] == "door_open_empty":
            # Open little door swung out to right
            d.rectangle((cx + 30, y0 + 225, cx + 90, y0 + 330), fill=WHITE, outline=INK, width=4)
            d.rectangle((cx + 96, y0 + 225, cx + 154, y0 + 330), fill=236, outline=INK, width=5)
        else:
            # Cute bird perched inside
            d.line((cx - 60, y0 + 285, cx + 60, y0 + 285), fill=INK, width=5)
            d.ellipse((cx - 32, y0 + 236, cx + 26, y0 + 282), fill=200, outline=INK, width=4)
            d.ellipse((cx + 12, y0 + 216, cx + 44, y0 + 248), fill=215, outline=INK, width=4)
            d.polygon([(cx + 42, y0 + 228), (cx + 58, y0 + 234), (cx + 42, y0 + 240)], fill=INK)
        return (cx - 110, y0 + 50, cx + 160, y0 + 396), sub_bboxes

    elif tp == "potted_plant":
        st = p["state"]
        if st == "tipped_soil":
            # Pot on its side + dark spilled soil
            d.ellipse((cx - 120, y1 - 68, cx + 30, y1 - 4), fill=95, outline=INK, width=4)
            d.polygon([(cx - 10, y1 - 124), (cx + 106, y1 - 104), (cx + 106, y1 - 22), (cx - 10, y1 - 4)], fill=215, outline=INK, width=5)
            d.line((cx - 10, y1 - 64, cx - 78, y1 - 92), fill=INK, width=5)
            d.ellipse((cx - 102, y1 - 112, cx - 64, y1 - 76), fill=220, outline=INK, width=3)
        else:
            d.polygon([(cx - 68, y1 - 140), (cx - 48, y1 - 20), (cx + 48, y1 - 20), (cx + 68, y1 - 140)], fill=215, outline=INK, width=5)
            d.rectangle((cx - 76, y1 - 160, cx + 76, y1 - 136), fill=200, outline=INK, width=5)
            if st == "wilted_dry":
                for sx, ex, ey in [(-24, -84, -108), (0, -48, -196), (24, 88, -112)]:
                    d.line((cx + sx, y1 - 160, cx + sx, y1 - 220), fill=INK, width=4)
                    d.line((cx + sx, y1 - 220, cx + ex, y1 + ey), fill=INK, width=4)
            else:
                for dx, dy in [(-46, -246), (0, -276), (48, -244)]:
                    d.line((cx, y1 - 160, cx + dx, y1 + dy), fill=INK, width=5)
                    d.ellipse((cx + dx - 26, y1 + dy - 26, cx + dx + 26, y1 + dy + 26), fill=WHITE, outline=INK, width=4)
                    d.ellipse((cx + dx - 9, y1 + dy - 9, cx + dx + 9, y1 + dy + 9), fill=INK)
        return (cx - 124, y1 - 306, cx + 114, y1), sub_bboxes

    elif tp == "easel":
        # Tripod legs
        d.line((cx, y0 + 20, cx - 140, y1), fill=INK, width=10)
        d.line((cx, y0 + 20, cx + 140, y1), fill=INK, width=10)
        d.line((cx, y0 + 20, cx, y1 - 40), fill=MID, width=8)
        # Canvas
        cx0, cy0, cx1, cy1 = cx - 155, y0 + 70, cx + 155, y0 + 340
        d.rectangle((cx0, cy0, cx1, cy1), fill=WHITE, outline=INK, width=6)
        d.rectangle((cx0 - 20, cy1, cx1 + 20, cy1 + 24), fill=210, outline=INK, width=5)
        if p["state"] == "wet_landscape":
            d.polygon([(cx0 + 14, cy1 - 14), (cx - 48, cy0 + 86), (cx + 18, cy1 - 14)], fill=200, outline=INK, width=4)
            d.polygon([(cx - 14, cy1 - 14), (cx + 68, cy0 + 60), (cx1 - 14, cy1 - 14)], fill=175, outline=INK, width=4)
            d.ellipse((cx - 110, cy0 + 32, cx - 64, cy0 + 78), fill=240, outline=INK, width=4)
        elif p["state"] == "paint_spilled":
            # Tipped paint jar & big dark splash on floor beneath easel!
            d.ellipse((cx - 115, y1 - 58, cx + 115, y1 + 12), fill=110, outline=INK, width=5)
            d.rectangle((cx + 58, y1 - 92, cx + 114, y1 - 44), fill=230, outline=INK, width=4)
            return (cx - 125, y1 - 102, cx + 125, y1 + 20), sub_bboxes
        return (cx0 - 24, cy0 - 10, cx1 + 24, cy1 + 30), sub_bboxes

    elif tp == "broom":
        d.line((cx + 20, y0 + 20, cx - 14, y1 - 110), fill=INK, width=9)
        d.polygon([(cx - 56, y1 - 10), (cx - 32, y1 - 114), (cx + 8, y1 - 114), (cx + 32, y1 - 10)], fill=225, outline=INK, width=5)
        for bx in range(cx - 40, cx + 22, 14):
            d.line((bx, y1 - 90, bx - 6, y1 - 14), fill=INK, width=2)
        return (cx - 64, y0 + 16, cx + 42, y1 - 4), sub_bboxes

    elif tp == "key_hook":
        d.rounded_rectangle((cx - 88, cy - 55, cx + 88, cy + 55), 14, fill=225, outline=INK, width=5)
        ctext(d, cx, cy - 30, "KEYS", font("sans", 26), fill=INK)
        for hx in (cx - 40, cx + 40):
            d.arc((hx - 10, cy - 6, hx + 10, cy + 20), 0, 180, fill=INK, width=5)
        if p["state"] == "on_hook":
            for hx in (cx - 40, cx + 40):
                d.ellipse((hx - 12, cy + 12, hx + 12, cy + 36), fill=WHITE, outline=INK, width=4)
                d.line((hx, cy + 36, hx, cy + 78), fill=INK, width=5)
                d.line((hx, cy + 62, hx + 14, cy + 62), fill=INK, width=4)
                d.line((hx, cy + 74, hx + 14, cy + 74), fill=INK, width=4)
        return (cx - 96, cy - 62, cx + 96, cy + 86), sub_bboxes

    elif tp == "coat_rack":
        d.line((cx, y0 + 20, cx, y1 - 18), fill=INK, width=10)
        d.line((cx - 72, y1 - 12, cx + 72, y1 - 12), fill=INK, width=10)
        d.line((cx, y1 - 46, cx - 58, y1 - 12), fill=INK, width=8)
        d.line((cx, y1 - 46, cx + 58, y1 - 12), fill=INK, width=8)
        # Hooks
        for dx in (-44, 44):
            d.line((cx, y0 + 70, cx + dx, y0 + 36), fill=INK, width=6)
        if p["state"] == "scarf_hanging":
            d.polygon([(cx + 12, y0 + 52), (cx + 58, y0 + 52), (cx + 76, y0 + 245), (cx + 28, y0 + 245)], fill=205, outline=INK, width=4)
            for sy in range(y0 + 78, y0 + 240, 26):
                d.line((cx + 18, sy, cx + 68, sy), fill=INK, width=4)
        elif p["state"] == "raincoat_wet":
            d.polygon([(cx - 56, y0 + 62), (cx + 56, y0 + 62), (cx + 76, y0 + 280), (cx - 76, y0 + 280)], fill=190, outline=INK, width=5)
            d.ellipse((cx - 88, y1 - 36, cx + 88, y1 + 8), fill=205, outline=INK, width=4)
        return (cx - 94, y0 + 16, cx + 94, y1 + 10), sub_bboxes

    elif tp == "radio":
        rx0, ry0, rx1, ry1 = cx - 98, cy - 30, cx + 98, cy + 105
        d.rounded_rectangle((rx0, ry0, rx1, ry1), 22, fill=215, outline=INK, width=5)
        d.rectangle((rx0 + 20, ry0 + 24, rx1 - 68, ry1 - 24), fill=175, outline=INK, width=4)
        for gy in range(ry0 + 36, ry1 - 28, 16):
            d.line((rx0 + 24, gy, rx1 - 72, gy), fill=INK, width=3)
        d.ellipse((rx1 - 54, ry0 + 28, rx1 - 22, ry0 + 60), fill=WHITE, outline=INK, width=4)
        d.ellipse((rx1 - 54, ry0 + 72, rx1 - 22, ry0 + 104), fill=WHITE, outline=INK, width=4)
        if p["state"] == "playing_notes":
            for nx, ny in [(cx - 50, ry0 - 44), (cx + 12, ry0 - 66), (cx + 68, ry0 - 38)]:
                d.ellipse((nx - 12, ny - 8, nx + 6, ny + 8), fill=INK)
                d.line((nx + 4, ny, nx + 4, ny - 36), fill=INK, width=4)
                d.line((nx + 4, ny - 36, nx + 20, ny - 28), fill=INK, width=5)
        return (rx0 - 10, ry0 - 110, rx1 + 10, ry1 + 10), sub_bboxes

    return box, sub_bboxes


def render_scene(puzzle):
    im = Image.new("L", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    draw_background(d, puzzle["setting"])

    clue_fact = puzzle["clue_fact"]
    clue_bbox = None

    # Render props in back-to-front order: sky/ground first, then back/wall, then mid/table/floor
    order = {"sky": 0, "ground": 1, "back_left": 2, "back_center": 2, "back_right": 2,
             "wall_left": 3, "wall_right": 3, "table": 4, "mid_center": 4, "mid_left": 4, "mid_right": 4,
             "floor_left": 5, "floor_right": 5}
    for p in sorted(puzzle["props"], key=lambda x: order.get(x["slot"], 3)):
        bb, sub = draw_prop(d, p)
        if p.get("fact") == clue_fact:
            clue_bbox = bb
        if clue_fact in sub:
            clue_bbox = sub[clue_fact]

    draw_frame(d)
    assert clue_bbox is not None, f"Puzzle {puzzle['id']}: clue_bbox not found for {clue_fact}"
    return im, clue_bbox


def render_solution_thumb(im, clue_bbox, size=(560, 700)):
    """Smaller copy of the scene with the contradicting detail circled boldly."""
    out = im.copy()
    d = ImageDraw.Draw(out)
    x0, y0, x1, y1 = clue_bbox
    pad = 18
    cx0, cy0, cx1, cy1 = max(24, x0 - pad), max(24, y0 - pad), min(W - 24, x1 + pad), min(H - 24, y1 + pad)
    # Bold white halo + thick black dashed/double circle so it pops cleanly in B&W print!
    d.ellipse((cx0 - 6, cy0 - 6, cx1 + 6, cy1 + 6), outline=WHITE, width=22)
    d.ellipse((cx0, cy0, cx1, cy1), outline=INK, width=14)
    d.ellipse((cx0 - 12, cy0 - 12, cx1 + 12, cy1 + 12), outline=INK, width=4)
    return out.resize(size, Image.Resampling.LANCZOS)


def render_all(out_dir):
    import json, sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from puzzles import EXAMPLE, ALL_PUZZLES
    os.makedirs(out_dir, exist_ok=True)
    meta = {}
    for p in [EXAMPLE] + ALL_PUZZLES:
        im, bb = render_scene(p)
        key = "example" if p["id"] == 0 else f"p{p['id']:02d}"
        im.save(os.path.join(out_dir, f"scene-{key}.png"), dpi=(300, 300))
        sol = render_solution_thumb(im, bb)
        sol.save(os.path.join(out_dir, f"sol-{key}.png"), dpi=(300, 300))
        meta[key] = {"clue_bbox": [int(v) for v in bb], "clue_fact": p["clue_fact"]}
    with open(os.path.join(out_dir, "scene-meta.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"Rendered {len(meta)} scenes + solution thumbs to {out_dir}")


if __name__ == "__main__":
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    render_all(os.path.join(root, "illustrations"))
