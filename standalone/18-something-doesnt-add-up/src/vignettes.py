"""Draws cozy B&W ink vignettes for title page, section openers, solutions opener, thank-you page, and cover scene."""
import math, os
from PIL import Image, ImageDraw, ImageFont

INK = 24
MID = 110
PALE = 236
WHITE = 253

def draw_magnifying_glass(d, cx, cy, r=110):
    # Handle
    d.line((cx + int(r * 0.7), cy + int(r * 0.7), cx + int(r * 1.75), cy + int(r * 1.75)), fill=INK, width=26)
    d.line((cx + int(r * 0.7), cy + int(r * 0.7), cx + int(r * 1.75), cy + int(r * 1.75)), fill=190, width=12)
    # Rim
    d.ellipse((cx - r - 12, cy - r - 12, cx + r + 12, cy + r + 12), fill=215, outline=INK, width=6)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=5)
    # Subtle clock inside lens
    for i in range(12):
        a = math.radians(i * 30 - 90)
        d.line((cx + int((r - 22) * math.cos(a)), cy + int((r - 22) * math.sin(a)),
                cx + int((r - 8) * math.cos(a)), cy + int((r - 8) * math.sin(a))), fill=INK, width=4 if i % 3 == 0 else 2)
    d.line((cx, cy, cx + int(r * 0.52), cy - int(r * 0.12)), fill=INK, width=7)
    d.line((cx, cy, cx - int(r * 0.18), cy - int(r * 0.65)), fill=INK, width=5)
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=INK)

def draw_teacup_vignette(d, cx, cy):
    d.ellipse((cx - 120, cy + 50, cx + 120, cy + 92), fill=232, outline=INK, width=5)
    d.pieslice((cx - 86, cy - 40, cx + 86, cy + 72), 0, 180, fill=WHITE, outline=INK, width=5)
    d.rectangle((cx - 86, cy - 40, cx + 86, cy + 16), fill=WHITE, outline=INK, width=5)
    d.arc((cx + 72, cy - 28, cx + 128, cy + 36), -90, 90, fill=INK, width=8)
    for sx in (cx - 28, cx, cx + 28):
        d.line([(sx, cy - 56), (sx - 12, cy - 92), (sx + 12, cy - 126), (sx - 8, cy - 160)], fill=INK, width=4)

def draw_lantern_vignette(d, cx, cy):
    d.arc((cx - 48, cy - 170, cx + 48, cy - 90), 180, 360, fill=INK, width=7)
    d.polygon([(cx - 64, cy - 90), (cx, cy - 134), (cx + 64, cy - 90)], fill=200, outline=INK, width=5)
    d.rectangle((cx - 56, cy - 90, cx + 56, cy + 70), fill=WHITE, outline=INK, width=5)
    d.rectangle((cx - 70, cy + 70, cx + 70, cy + 96), fill=200, outline=INK, width=5)
    d.polygon([(cx, cy - 44), (cx - 18, cy + 8), (cx, cy + 28), (cx + 18, cy + 8)], fill=230, outline=INK, width=4)
    for a in range(0, 360, 45):
        rad = math.radians(a)
        d.line((cx + int(76 * math.cos(rad)), cy - 10 + int(76 * math.sin(rad)),
                cx + int(106 * math.cos(rad)), cy - 10 + int(106 * math.sin(rad))), fill=MID, width=3)

def draw_notebook_vignette(d, cx, cy):
    d.rounded_rectangle((cx - 96, cy - 115, cx + 96, cy + 115), 14, fill=WHITE, outline=INK, width=5)
    for ry in range(cy - 92, cy + 100, 32):
        d.ellipse((cx - 108, ry - 8, cx - 84, ry + 8), fill=WHITE, outline=INK, width=4)
    for ly in range(cy - 70, cy + 95, 28):
        d.line((cx - 64, ly, cx + 68, ly), fill=MID, width=3)
    # Pencil diagonally across
    d.line((cx + 20, cy + 95, cx + 130, cy - 75), fill=INK, width=16)
    d.line((cx + 20, cy + 95, cx + 130, cy - 75), fill=225, width=8)
    d.polygon([(cx + 12, cy + 108), (cx + 14, cy + 86), (cx + 30, cy + 96)], fill=INK)

def draw_house_vignette(d, cx, cy):
    d.polygon([(cx - 115, cy - 10), (cx, cy - 115), (cx + 115, cy - 10)], fill=205, outline=INK, width=5)
    d.rectangle((cx - 95, cy - 10, cx + 95, cy + 100), fill=WHITE, outline=INK, width=5)
    d.rectangle((cx - 24, cy + 20, cx + 24, cy + 100), fill=220, outline=INK, width=4)
    for wx in (cx - 72, cx + 38):
        d.rectangle((wx, cy + 14, wx + 34, cy + 52), fill=236, outline=INK, width=4)
    # Chimney + smoke
    d.rectangle((cx + 46, cy - 106, cx + 74, cy - 52), fill=205, outline=INK, width=4)
    d.line([(cx + 60, cy - 116), (cx + 72, cy - 142), (cx + 54, cy - 166)], fill=MID, width=4)

def make_vignette(kind, out_path, size=(560, 420)):
    im = Image.new("L", size, WHITE)
    d = ImageDraw.Draw(im)
    cx, cy = size[0] // 2, size[1] // 2
    if kind == "title":
        draw_magnifying_glass(d, cx - 35, cy - 25, 105)
    elif kind == "sec1":
        draw_teacup_vignette(d, cx, cy + 20)
    elif kind == "sec2":
        draw_house_vignette(d, cx, cy + 20)
    elif kind == "sec3":
        draw_notebook_vignette(d, cx, cy)
    elif kind == "sec4":
        draw_lantern_vignette(d, cx, cy + 15)
    elif kind == "solutions":
        draw_magnifying_glass(d, cx - 30, cy - 20, 95)
    elif kind == "thanks":
        draw_teacup_vignette(d, cx, cy + 20)
    im.save(out_path, dpi=(300, 300))

def build_all(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for k in ["title", "sec1", "sec2", "sec3", "sec4", "solutions", "thanks"]:
        make_vignette(k, os.path.join(out_dir, f"vig-{k}.png"))
    print("Built 7 decorative vignettes in", out_dir)

if __name__ == "__main__":
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    build_all(os.path.join(root, "illustrations"))
