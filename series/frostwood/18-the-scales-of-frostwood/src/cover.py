"""Kindle front cover JPG for The Scales of Frostwood — KDP ideal 1600×2560 (W×H), navy/gold Frostwood night sky.
Run from src/: python3 cover.py
"""
from __future__ import annotations
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FONTS = os.path.join(ROOT, "fonts")
OUT = os.path.join(ROOT, "frostwood-18-the-scales-of-frostwood-cover.jpg")
W, H = 1600, 2560  # KDP ideal ebook cover (width × height)

NAVY = (31, 58, 95)
DEEP = (21, 41, 63)
SLATE = (44, 77, 116)
GOLD = (255, 210, 122)
PALE = (219, 230, 241)
SNOW = (244, 247, 251)
WHITE = (255, 255, 255)
DIM = (58, 77, 102)

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

def snowflake(draw, x, y, r, fill):
    for i in range(6):
        a = math.pi / 3 * i + math.pi / 6
        draw.line([(x, y), (x + r * math.cos(a), y + r * math.sin(a))], fill=fill, width=max(1, int(r * 0.12)))

def cover_pine(draw, x, y, h, fill=DEEP):
    for k in range(3):
        yy = y - k * h * 0.28
        ww = h * (0.42 - k * 0.1)
        draw.polygon([(x - ww, yy), (x, yy - h * 0.5), (x + ww, yy)], fill=fill)

def center_text(draw, y, text, fnt, fill):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) / 2, y), text, font=fnt, fill=fill)

def main():
    rng = random.Random(19)
    im = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(im)

    for _ in range(70):
        x, y = rng.uniform(30, W - 30), rng.uniform(40, H * 0.48)
        r = rng.uniform(3, 11)
        a = int(rng.uniform(50, 140))
        snowflake(draw, x, y, r, (255, 255, 255, a) if False else (255, 255, 255))
        # soft: draw small white dots with varying presence
    # redraw flakes more softly as small crosses
    im = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(im)
    for _ in range(55):
        x, y = rng.uniform(40, W - 40), rng.uniform(50, H * 0.5)
        r = rng.uniform(4, 12)
        col = tuple(int(255 * rng.uniform(0.35, 0.85)) for _ in range(3))
        # blend toward navy
        col = tuple(int(NAVY[i] + (255 - NAVY[i]) * (col[0] / 255) * 0.55) for i in range(3))
        snowflake(draw, x, y, r, col)

    peaks = [(0, H * 0.62), (W * 0.2, H * 0.48), (W * 0.38, H * 0.55), (W * 0.55, H * 0.38),
             (W * 0.72, H * 0.52), (W * 0.9, H * 0.44), (W, H * 0.58), (W, H), (0, H)]
    draw.polygon(peaks, fill=SLATE)
    for (px, py, s) in [(W * 0.2, H * 0.48, 55), (W * 0.55, H * 0.38, 80), (W * 0.9, H * 0.44, 50)]:
        draw.polygon([(px, py), (px - s, py + s * 0.75), (px + s, py + s * 0.75)], fill=WHITE)

    lx, ly, lw, lh = W * 0.42, H * 0.45, W * 0.16, H * 0.055
    draw.rectangle([lx, ly, lx + lw, ly + lh], fill=DEEP)
    draw.polygon([(lx - 6, ly), (lx + lw / 2, ly - H * 0.028), (lx + lw + 6, ly)], fill=DEEP)
    for i in range(4):
        for j in range(2):
            draw.rectangle([lx + 14 + i * 26, ly + 10 + j * 22, lx + 14 + i * 26 + 12, ly + 10 + j * 22 + 12], fill=GOLD)

    fg = [(0, H * 0.72), (W * 0.35, H * 0.69), (W * 0.65, H * 0.73), (W, H * 0.7), (W, H), (0, H)]
    draw.polygon(fg, fill=SNOW)
    for x, hh in [(W * 0.1, 160), (W * 0.18, 120), (W * 0.26, 175), (W * 0.78, 140), (W * 0.86, 185), (W * 0.94, 130)]:
        cover_pine(draw, x, H * 0.72, hh)

    # the old brass balance in the snow: mugs of cocoa on one pan, numbered brass weights on the other
    BRASS, BRASSD = (214, 170, 80), (150, 110, 40)
    cx, base = W * 0.5, H * 0.855
    numf = font("PlayfairDisplaySC-Bold.ttf", 46)
    # plinth and post
    draw.rectangle([cx - 260, base - 50, cx + 260, base], fill=(120, 80, 45), outline=DEEP, width=5)
    draw.polygon([(cx - 90, base - 50), (cx + 90, base - 50), (cx + 30, base - 120), (cx - 30, base - 120)], fill=BRASSD, outline=DEEP)
    by = base - 560
    draw.rectangle([cx - 18, by, cx + 18, base - 120], fill=BRASS, outline=DEEP, width=4)
    # beam, pointer and pivot
    bw = 1040
    draw.rectangle([cx - bw / 2, by - 14, cx + bw / 2, by + 14], fill=BRASS, outline=DEEP, width=5)
    draw.polygon([(cx - 26, by - 10), (cx + 26, by - 10), (cx, by - 120)], fill=BRASS, outline=DEEP)
    draw.ellipse([cx - 26, by - 26, cx + 26, by + 26], fill=GOLD, outline=DEEP, width=5)
    for sx in (-1, 1):
        px = cx + sx * bw * 0.44
        draw.ellipse([px - 14, by - 14, px + 14, by + 14], fill=GOLD, outline=DEEP, width=4)
        py = by + 330
        for dx in (-150, 0, 150):
            draw.line([(px, by), (px + dx, py)], fill=DEEP, width=5)
        draw.chord([px - 170, py - 60, px + 170, py + 60], 0, 180, fill=BRASS, outline=DEEP, width=5)
        draw.ellipse([px - 170, py - 18, px + 170, py + 18], fill=GOLD, outline=DEEP, width=4)
        if sx < 0:
            cols = [(178, 58, 52), (60, 110, 80)]
            for i, mx in enumerate((px - 75, px + 75)):
                top = py - 130
                draw.ellipse([mx + 32, top + 28, mx + 82, top + 92], outline=DEEP, width=10)
                draw.rounded_rectangle([mx - 50, top, mx + 50, py - 4], radius=12, fill=cols[i], outline=DEEP, width=5)
                draw.ellipse([mx - 50, top - 12, mx + 50, top + 12], fill=(92, 58, 40), outline=DEEP, width=4)
                for dx in (-18, 16):
                    pts = [(mx + dx + 9 * math.sin(t / 9), top - 24 - t) for t in range(0, 80, 3)]
                    draw.line(pts, fill=PALE, width=5)
        else:
            for (wx, ww, wh, lab) in ((px - 85, 120, 120, "8"), (px + 50, 90, 90, "4"), (px + 128, 56, 56, "")):
                y1 = py - 4
                draw.polygon([(wx - ww / 2, y1), (wx + ww / 2, y1), (wx + ww * 0.36, y1 - wh * 0.8), (wx - ww * 0.36, y1 - wh * 0.8)], fill=BRASS, outline=DEEP)
                r = wh * 0.13
                draw.ellipse([wx - r, y1 - wh * 0.8 - 2 * r, wx + r, y1 - wh * 0.8 + 2], fill=BRASSD, outline=DEEP, width=3)
                if lab:
                    bb = draw.textbbox((0, 0), lab, font=numf)
                    draw.text((wx - (bb[2] - bb[0]) / 2 - bb[0], y1 - wh * 0.42 - (bb[3] - bb[1]) / 2 - bb[1]), lab, font=numf, fill=DEEP)
    # lantern on the left
    lx2, ly2 = W * 0.04 + 10, H * 0.80
    draw.rectangle([lx2 - 32, ly2 - 110, lx2 + 32, ly2], fill=DEEP)
    draw.rectangle([lx2 - 20, ly2 - 96, lx2 + 20, ly2 - 14], fill=GOLD)
    draw.polygon([(lx2 - 40, ly2 - 110), (lx2 + 40, ly2 - 110), (lx2, ly2 - 145)], fill=DEEP)
    draw.arc([lx2 - 18, ly2 - 175, lx2 + 18, ly2 - 135], 180, 360, fill=DEEP, width=6)

    playfair_b = font("PlayfairDisplaySC-Bold.ttf", 92)
    playfair = font("PlayfairDisplaySC-Regular.ttf", 32)
    playfair_sm = font("PlayfairDisplaySC-Regular.ttf", 26)
    crimson_i = font("CrimsonText-Italic.ttf", 36)
    crimson_i_sm = font("CrimsonText-Italic.ttf", 30)

    center_text(draw, 120, "WHAT DOES EACH ONE WEIGH?", playfair_sm, WHITE)
    draw.line([(W / 2 - 140, 170), (W / 2 + 140, 170)], fill=GOLD, width=3)
    center_text(draw, 220, "The Scales", playfair_b, WHITE)
    center_text(draw, 330, "of Frostwood", playfair_b, WHITE)
    center_text(draw, 470, "120 Cozy Balance Scale Logic Puzzles", crimson_i, PALE)
    center_text(draw, 520, "Winter Weighing Brain Teasers", crimson_i, PALE)
    center_text(draw, 590, "Easy to Expert · Tap for Hints and Answers", crimson_i_sm, PALE)
    center_text(draw, 650, "Phone-Friendly Kindle Edition", playfair_sm, GOLD)

    center_text(draw, H - 200, "A Frostwood Puzzle Book", playfair, NAVY)
    center_text(draw, H - 140, "Blake La Pierre", crimson_i, DIM)

    im.save(OUT, "JPEG", quality=92, optimize=True)
    info = {"width": W, "height": H, "path": os.path.basename(OUT), "bytes": os.path.getsize(OUT),
            "note": "KDP ideal ebook cover is 1600×2560 (W×H)."}
    json.dump(info, open(os.path.join(ROOT, "cover-info.json"), "w"), indent=1)
    print(info)

if __name__ == "__main__":
    main()
