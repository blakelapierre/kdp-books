"""Kindle front cover JPG for The Word Ladders of Frostwood — KDP ideal 1600×2560 (W×H), navy/gold Frostwood night sky.
Run from src/: python3 cover.py
"""
from __future__ import annotations
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FONTS = os.path.join(ROOT, "fonts")
OUT = os.path.join(ROOT, "frostwood-21-the-word-ladders-of-frostwood-cover.jpg")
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
    rng = random.Random(21)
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

    # a wooden word ladder standing in the snow
    WOOD, WOODD, WOODL = (166, 116, 65), (112, 73, 43), (205, 157, 94)
    top, bottom = H * .535, H * .865
    cx = W * .5
    tilef = font("IBMPlexSansCondensed-SemiBold.ttf", 112)
    draw.ellipse([cx-430, bottom-30, cx+450, bottom+45], fill=PALE)
    for sx in (-1, 1):
        xt, xb = cx + sx*355, cx + sx*405
        draw.polygon([(xt-27, top), (xt+27, top), (xb+29, bottom), (xb-29, bottom)], fill=WOOD, outline=DEEP)
        draw.line([(xt-27, top), (xb-29, bottom)], fill=DEEP, width=5)
        draw.line([(xt+27, top), (xb+29, bottom)], fill=DEEP, width=5)
        draw.line([(xt+8, top+12), (xb+8, bottom-10)], fill=WOODL, width=8)
        draw.rounded_rectangle([xt-35, top-18, xt+35, top+15], radius=12, fill=SNOW, outline=PALE, width=2)
    words = ["SNOW", "SHOW", "SLOW", "FLOW"]
    for j, word in enumerate(words):
        cy = top + 125 + j*198
        draw.rectangle([cx-390, cy+72, cx+390, cy+100], fill=WOODD, outline=DEEP, width=4)
        size, gap = 142, 22
        total = 4*size + 3*gap
        for c, ch in enumerate(word):
            x0 = cx-total/2+c*(size+gap)
            y0 = cy-size/2
            changed = j > 0 and words[j-1][c] != ch
            draw.rounded_rectangle([x0+9, y0+11, x0+size+9, y0+size+11], radius=12, fill=DEEP)
            draw.rounded_rectangle([x0, y0, x0+size, y0+size], radius=12,
                                   fill=GOLD if changed else SNOW, outline=WOODD, width=4)
            bb = draw.textbbox((0, 0), ch, font=tilef)
            draw.text((x0+size/2-(bb[2]+bb[0])/2, y0+size/2-(bb[3]+bb[1])/2), ch, font=tilef, fill=DEEP)
    # lantern on the left
    lx2, ly2 = W * 0.04 + 10, H * 0.80
    draw.rectangle([lx2 - 32, ly2 - 110, lx2 + 32, ly2], fill=DEEP)
    draw.rectangle([lx2 - 20, ly2 - 96, lx2 + 20, ly2 - 14], fill=GOLD)
    draw.polygon([(lx2 - 40, ly2 - 110), (lx2 + 40, ly2 - 110), (lx2, ly2 - 145)], fill=DEEP)
    draw.arc([lx2 - 18, ly2 - 175, lx2 + 18, ly2 - 135], 180, 360, fill=DEEP, width=6)

    playfair_b = font("PlayfairDisplaySC-Bold.ttf", 116)
    playfair = font("PlayfairDisplaySC-Regular.ttf", 42)
    playfair_sm = font("PlayfairDisplaySC-Regular.ttf", 36)
    crimson_i = font("CrimsonText-Italic.ttf", 52)
    crimson_i_sm = font("CrimsonText-Italic.ttf", 42)

    center_text(draw, 105, "CHANGE ONE LETTER AT A TIME", playfair_sm, WHITE)
    draw.line([(W / 2 - 140, 180), (W / 2 + 140, 180)], fill=GOLD, width=3)
    center_text(draw, 230, "The Word Ladders", playfair_b, WHITE)
    center_text(draw, 370, "of Frostwood", playfair_b, WHITE)
    center_text(draw, 550, "120 Cozy Word Ladder Puzzles", crimson_i, PALE)
    center_text(draw, 612, "One-Letter-Change Winter Word Games", crimson_i, PALE)
    center_text(draw, 690, "Easy to Expert · Tap for Hints and Answers", crimson_i_sm, PALE)
    center_text(draw, 755, "Phone-Friendly Kindle Edition", playfair_sm, GOLD)

    center_text(draw, H - 205, "A Frostwood Puzzle Book", playfair, NAVY)
    center_text(draw, H - 140, "Blake La Pierre", crimson_i, DIM)

    im.save(OUT, "JPEG", quality=92, optimize=True)
    info = {"width": W, "height": H, "path": os.path.basename(OUT), "bytes": os.path.getsize(OUT),
            "note": "KDP ideal ebook cover is 1600×2560 (W×H)."}
    json.dump(info, open(os.path.join(ROOT, "cover-info.json"), "w"), indent=1)
    print(info)

if __name__ == "__main__":
    main()
