"""KDP full-wrap paperback cover for The Little Mysteries of Juniper Lane.
6x9 trim, 0.125 in bleed, white paper B&W spine = pages * 0.002252 in."""
import json
import os
import shutil
import subprocess

from PIL import Image
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.fonts import addMapping
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [
    ("Crimson", "Crimson Text/CrimsonText-Regular.ttf"),
    ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
    ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"),
    ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"),
    ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"),
    ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"),
    ("Plex-M", "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf"),
]:
    pdfmetrics.registerFont(TTFont(n, G + p))
addMapping("Crimson", 0, 0, "Crimson")
addMapping("Crimson", 0, 1, "Crimson-I")
addMapping("Crimson", 1, 0, "Crimson-B")
addMapping("Crimson", 1, 1, "Crimson-B")

info = json.load(open(os.path.join(ROOT, "build-info.json")))
PAGES = info["pages"]
BLEED = 0.125
TW, TH = 6.0, 9.0
SPINE = PAGES * 0.002252
CW = BLEED + TW + SPINE + TW + BLEED
CH = BLEED + TH + BLEED

# Warm deep Juniper Slate / Navy-Forest palette
BG_RGB = (0x24, 0x30, 0x38)
BG = colors.Color(BG_RGB[0] / 255, BG_RGB[1] / 255, BG_RGB[2] / 255)
SPINE_BG = colors.HexColor("#1d272e")
CREAM = colors.HexColor("#f2ead8")
SOFT = colors.HexColor("#c4baa6")
GOLD = colors.HexColor("#e8c474")
PANEL = colors.HexColor("#2c3a44")

X_BACK = BLEED
X_SPINE = BLEED + TW
X_FRONT = BLEED + TW + SPINE


def tinted_cover_scene():
    im = Image.open(os.path.join(ROOT, "illustrations", "cover-scene.png")).convert("L")
    inv = im.point(lambda v: 255 - v)
    # Map black ink -> warm cream, white paper -> BG_RGB
    tgt = (0xf2, 0xea, 0xd8)
    rgb = Image.merge("RGB", [
        inv.point(lambda v, b=b, t=t: int(b + (t - b) * v / 255))
        for b, t in zip(BG_RGB, tgt)
    ])
    os.makedirs(os.path.join(ROOT, "tmp"), exist_ok=True)
    path = os.path.join(ROOT, "tmp", "cover-scene-slate.png")
    rgb.save(path, dpi=(300, 300))
    return path


def draw_front(c, x0, scene_path):
    I = inch
    cx = (x0 + TW / 2) * I
    # Decorative double border frame (well inside 0.25 in safety margin)
    m = 0.42
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.1)
    c.rect((x0 + m) * I, (BLEED + m) * I, (TW - 2 * m) * I, (TH - 2 * m) * I, stroke=1, fill=0)
    c.setStrokeColor(SOFT)
    c.setLineWidth(0.45)
    c.rect((x0 + m + 0.08) * I, (BLEED + m + 0.08) * I, (TW - 2 * m - 0.16) * I, (TH - 2 * m - 0.16) * I, stroke=1, fill=0)

    # Top kicker
    c.setFillColor(GOLD)
    c.setFont("Plex-M", 9.5)
    c.drawCentredString(cx, (BLEED + TH - 0.92) * I, "36 COZY SOLVE-IT-YOURSELF MINI-MYSTERIES")

    # Title
    c.setFillColor(CREAM)
    c.setFont("PlayfairSC", 14)
    c.drawCentredString(cx, (BLEED + TH - 1.38) * I, "THE LITTLE MYSTERIES OF")
    c.setFont("PlayfairSC-B", 31)
    c.drawCentredString(cx, (BLEED + TH - 1.98) * I, "JUNIPER LANE")

    # Divider
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)
    c.line(cx - 1.45 * I, (BLEED + TH - 2.18) * I, cx + 1.45 * I, (BLEED + TH - 2.18) * I)

    # Tagline
    c.setFillColor(SOFT)
    c.setFont("Crimson-I", 12)
    c.drawCentredString(cx, (BLEED + TH - 2.48) * I, "A charming market town. 36 fair clues. One logical answer.")

    # Cover ink illustration
    sw, sh = 4.45 * I, 3.20 * I
    c.drawImage(scene_path, cx - sw / 2, (BLEED + 2.45) * I, width=sw, height=sh, preserveAspectRatio=True)

    # Bottom feature line
    c.setFillColor(SOFT)
    c.setFont("Plex", 9.0)
    c.drawCentredString(cx, (BLEED + 1.88) * I, "WITH HINTS, FULL SOLUTIONS & DETECTIVE'S NOTES")

    # Author
    c.setFillColor(GOLD)
    c.setFont("PlayfairSC-B", 15.5)
    c.drawCentredString(cx, (BLEED + 1.10) * I, "BLAKE LA PIERRE")


def draw_back(c):
    I = inch
    x = (X_BACK + 0.58) * I
    w = (TW - 1.16) * I
    y = (BLEED + TH - 0.85) * I

    c.setFillColor(GOLD)
    c.setFont("PlayfairSC-B", 14)
    c.drawString(x, y, "STEP ONTO JUNIPER LANE")
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.7)
    c.line(x, y - 8, x + w, y - 8)
    y -= 24

    st = ParagraphStyle("b", fontName="Crimson", fontSize=10.8, leading=14.4, textColor=CREAM, alignment=TA_LEFT)
    st_it = ParagraphStyle("bi", fontName="Crimson-I", fontSize=10.2, leading=13.8, textColor=GOLD, alignment=TA_LEFT)

    paras = [
        "Welcome to Juniper Lane—a cobbled inland market town of warm bakeries, friendly shopkeepers, and small everyday puzzles waiting to be untangled over a cup of tea.",
        "When a sealed tin of prize scones vanishes, a clocktower chime doesn't add up, or a neighbour lets slip a secret nobody told them, bookshop owner <b>Clara Finch</b> opens her pocket notebook. Now it is your turn to spot the clue before turning to the back.",
        "<b>Inside this cozy paperback:</b>",
        "&bull; <b>36 original two-page mysteries</b> across Spring, Summer, Autumn, and Winter",
        "&bull; <b>Five classic mystery hooks:</b> Who took it? Who's fibbing? What's wrong with this story? Who knew the secret? Who could reach it?",
        "&bull; <b>100% cozy and non-violent</b>—no scary scenes, just clever clues and kind neighbours",
        "&bull; <b>Built-in Detective's Notes</b> on every spread, plus a Hints section and Full Solutions explaining the logic",
        "&bull; <b>Black-and-white ink illustrations</b> for every case and a hand-drawn Map of Juniper Lane",
    ]
    for para in paras:
        p = Paragraph(para, st)
        _, ph = p.wrap(w, 1000)
        p.drawOn(c, x, y - ph)
        y -= ph + 7

    # Mini teaser box above barcode area
    y -= 6
    teaser = (
        "<i>&ldquo;Beatrice told nobody what flavour she had baked inside the sealed blue tin. "
        "Yet one helper sighed that everyone was looking forward to her apricot and ginger scones&hellip;&rdquo;</i>"
    )
    pt = Paragraph(teaser, st_it)
    _, th = pt.wrap(w - 18, 1000)
    c.setFillColor(PANEL)
    c.setStrokeColor(SOFT)
    c.setLineWidth(0.5)
    c.roundRect(x, y - th - 14, w, th + 14, 4, stroke=1, fill=1)
    pt.drawOn(c, x + 9, y - th - 7)

    # Empty white-outlined barcode placeholder area (KDP places barcode at bottom-right of back cover)
    # Kept completely clear of text: [X_BACK + TW - 0.25 - 2.0, BLEED + 0.25, 2.0, 1.2]


def render_cover(out_path, guides=False):
    I = inch
    scene = tinted_cover_scene()
    c = canvas.Canvas(out_path, pagesize=(CW * I, CH * I), initialFontName="Crimson")
    c.setTitle("The Little Mysteries of Juniper Lane — KDP Cover")
    c.setAuthor("Blake La Pierre")

    # Full background with bleed
    c.setFillColor(BG)
    c.rect(0, 0, CW * I, CH * I, stroke=0, fill=1)

    # Spine fill
    c.setFillColor(SPINE_BG)
    c.rect(X_SPINE * I, 0, SPINE * I, CH * I, stroke=0, fill=1)

    # Spine text (pages >= 79, safety margin 0.0625 in each side)
    assert PAGES >= 79
    fs = 7.0
    cap = 0.71 * fs
    assert cap <= (SPINE - 2 * 0.0625) * 72 + 0.01, (cap, SPINE)
    c.saveState()
    c.translate((X_SPINE + SPINE / 2) * I, (BLEED + TH / 2) * I)
    c.rotate(-90)
    c.setFont("PlayfairSC-B", fs)
    c.setFillColor(CREAM)
    c.drawCentredString(-0.75 * I, -cap / 2, "THE LITTLE MYSTERIES OF JUNIPER LANE")
    c.setFillColor(GOLD)
    c.drawCentredString(3.10 * I, -cap / 2, "BLAKE LA PIERRE")
    c.restoreState()

    draw_back(c)
    draw_front(c, X_FRONT, scene)

    bx, by = X_BACK + TW - 0.25 - 2.0, BLEED + 0.25
    if guides:
        c.setLineWidth(0.7)
        c.setStrokeColor(colors.red)
        c.rect(BLEED * I, BLEED * I, (CW - 2 * BLEED) * I, TH * I)
        c.setStrokeColor(colors.magenta)
        c.line(X_SPINE * I, 0, X_SPINE * I, CH * I)
        c.line(X_FRONT * I, 0, X_FRONT * I, CH * I)
        c.setStrokeColor(colors.yellow)
        c.rect(bx * I, by * I, 2.0 * I, 1.2 * I)
        c.setStrokeColor(colors.cyan)
        c.rect((X_SPINE + 0.0625) * I, BLEED * I, (SPINE - 0.125) * I, TH * I)

    c.showPage()
    c.save()
    return {
        "pages": PAGES,
        "spine_in": round(SPINE, 6),
        "width_in": round(CW, 6),
        "height_in": CH,
        "bleed_in": BLEED,
        "barcode_box_in": [round(bx, 4), by, 2.0, 1.2],
        "spine_text_pt": fs,
    }


def main():
    out = os.path.join(ROOT, "the-little-mysteries-of-juniper-lane-cover.pdf")
    phone = os.path.join(ROOT, "cover-the-little-mysteries-of-juniper-lane.pdf")
    guides_pdf = os.path.join(ROOT, "tmp", "cover-guides.pdf")
    meta = render_cover(out, guides=False)
    shutil.copyfile(out, phone)
    render_cover(guides_pdf, guides=True)
    json.dump(meta, open(os.path.join(ROOT, "cover-info.json"), "w"), indent=2)

    os.makedirs(os.path.join(ROOT, "previews"), exist_ok=True)
    subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", out, os.path.join(ROOT, "previews", "cover-full-wrap")], check=True)
    subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", guides_pdf, os.path.join(ROOT, "previews", "cover-with-kdp-guides")], check=True)
    print("Built cover PDF:", meta)


if __name__ == "__main__":
    main()
