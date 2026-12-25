"""Builds KDP full-wrap paperback cover for Something Doesn't Add Up (6x9 trim, 0.125 in bleed, 110 pp white B&W spine).
Reads ../build-info.json -> writes:
  ../something-doesnt-add-up-cover.pdf
  ../cover-something-doesnt-add-up.pdf (phone copy, identical bytes)
  ../previews/cover-full-wrap.png
  ../previews/cover-with-kdp-guides.png
"""
import json, os, shutil, subprocess
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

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

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
ILL = os.path.join(ROOT, "illustrations")
PREV = os.path.join(ROOT, "previews")
TMP = os.path.join(ROOT, "tmp")
os.makedirs(PREV, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

info = json.load(open(os.path.join(ROOT, "build-info.json")))
PAGES = info["pages"]
BLEED = 0.125
TW, TH = 6.0, 9.0
SPINE = PAGES * 0.002252
CW = BLEED + TW + SPINE + TW + BLEED
CH = BLEED + TH + BLEED

X_BACK = BLEED
X_SPINE = BLEED + TW
X_FRONT = BLEED + TW + SPINE

NAVY = colors.HexColor("#1f2a3c")
SPINE_BG = colors.HexColor("#182130")
CREAM = colors.HexColor("#f8f2e4")
GOLD = colors.HexColor("#e2bc6b")
CRIMSON = colors.HexColor("#b83a34")
SOFT = colors.HexColor("#cbd5e1")
INK = colors.HexColor("#1a1f2c")

def make_front_card():
    """Creates a warm cream-tinted version of Mystery 1 scene with a subtle crimson clue ring for the front cover."""
    im = Image.open(os.path.join(ILL, "scene-p01.png")).convert("L")
    # Crop top half (clock tower & bakery OPEN sign) so it fills a handsome square-ish vignette card!
    im = im.crop((20, 20, 1180, 960))
    # Tint onto warm cream paper
    r = im.point(lambda v: int(28 + (248 - 28) * v / 255))
    g = im.point(lambda v: int(34 + (242 - 34) * v / 255))
    b = im.point(lambda v: int(48 + (228 - 48) * v / 255))
    rgb = Image.merge("RGB", (r, g, b))
    d = ImageDraw.Draw(rgb)
    # Crimson detective circle around the 2:15 clock face (shifted by -20,-20 from crop)
    d.ellipse((460, 195, 700, 435), outline=(184, 58, 52), width=14)
    # Magnifying glass handle off bottom-right of circle
    d.line((665, 398, 765, 498), fill=(184, 58, 52), width=22)
    out = os.path.join(TMP, "cover-front-art.png")
    rgb.save(out, dpi=(300, 300))
    return out

def draw_cover(pdf_path, guides=False):
    c = canvas.Canvas(pdf_path, pagesize=(CW * inch, CH * inch))
    c.setTitle("Something Doesn't Add Up — Paperback Cover")
    c.setAuthor("Blake La Pierre")

    # Full bleed background
    c.setFillColor(NAVY)
    c.rect(0, 0, CW * inch, CH * inch, fill=1, stroke=0)
    # Slightly darker spine band
    c.setFillColor(SPINE_BG)
    c.rect(X_SPINE * inch, 0, SPINE * inch, CH * inch, fill=1, stroke=0)

    # ---------------- FRONT COVER
    fx = (X_FRONT + TW / 2) * inch
    # Outer gold trim border on front
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.4)
    c.rect((X_FRONT + 0.36) * inch, (BLEED + 0.36) * inch, (TW - 0.72) * inch, (TH - 0.72) * inch)
    c.setLineWidth(0.5)
    c.rect((X_FRONT + 0.44) * inch, (BLEED + 0.44) * inch, (TW - 0.88) * inch, (TH - 0.88) * inch)

    # Kicker
    c.setFont("Plex-M", 10.5)
    c.setFillColor(GOLD)
    c.drawCentredString(fx, (BLEED + TH - 0.88) * inch, "COZY PICTURE MYSTERIES")

    # Main Title
    c.setFont("PlayfairSC-B", 29)
    c.setFillColor(CREAM)
    c.drawCentredString(fx, (BLEED + TH - 1.48) * inch, "Something")
    c.drawCentredString(fx, (BLEED + TH - 1.94) * inch, "Doesn't Add Up")

    # Subtitle
    c.setFont("Crimson-I", 13.5)
    c.setFillColor(GOLD)
    c.drawCentredString(fx, (BLEED + TH - 2.38) * inch, "40 Cozy Spot-the-Clue Picture Mysteries")

    # Front art card
    art_path = make_front_card()
    card_w = 4.35 * inch
    card_h = 3.52 * inch
    card_x = fx - card_w / 2
    card_y = (BLEED + 2.55) * inch
    c.setFillColor(GOLD)
    c.roundRect(card_x - 4, card_y - 4, card_w + 8, card_h + 8, 6, fill=1, stroke=0)
    c.drawImage(art_path, card_x, card_y, card_w, card_h)

    # Hook line below art
    c.setFont("Crimson", 12)
    c.setFillColor(CREAM)
    c.drawCentredString(fx, (BLEED + 2.08) * inch, "“He swore he painted until sunset —")
    c.drawCentredString(fx, (BLEED + 1.84) * inch, "so why does the clock say 2:15?”")

    c.setStrokeColor(GOLD)
    c.setLineWidth(0.7)
    c.line(fx - 1.3 * inch, (BLEED + 1.52) * inch, fx + 1.3 * inch, (BLEED + 1.52) * inch)

    # Author
    c.setFont("PlayfairSC-B", 15.5)
    c.setFillColor(CREAM)
    c.drawCentredString(fx, (BLEED + 0.96) * inch, "Blake La Pierre")

    # ---------------- SPINE (0.2477 in wide -> 7.5pt centered vertically, rotated -90 deg)
    c.saveState()
    c.translate((X_SPINE + SPINE / 2) * inch, (CH / 2) * inch)
    c.rotate(-90)
    c.setFont("PlayfairSC-B", 7.8)
    c.setFillColor(CREAM)
    c.drawCentredString(0, -2.6, "SOMETHING DOESN'T ADD UP   ·   BLAKE LA PIERRE")
    c.restoreState()

    # ---------------- BACK COVER
    bx0 = (X_BACK + 0.55) * inch
    bw = (TW - 1.10) * inch
    bcx = (X_BACK + TW / 2) * inch

    c.setStrokeColor(GOLD)
    c.setLineWidth(1.0)
    c.rect((X_BACK + 0.36) * inch, (BLEED + 0.36) * inch, (TW - 0.72) * inch, (TH - 0.72) * inch)

    c.setFont("PlayfairSC-B", 17)
    c.setFillColor(GOLD)
    c.drawCentredString(bcx, (BLEED + TH - 1.10) * inch, "One Tiny Detail Gives")
    c.drawCentredString(bcx, (BLEED + TH - 1.40) * inch, "the Fibber Away.")

    st_back = ParagraphStyle("bk", fontName="Crimson", fontSize=11, leading=15.2, textColor=CREAM, alignment=TA_LEFT)
    st_bul = ParagraphStyle("bl", fontName="Crimson", fontSize=10.5, leading=14.4, textColor=SOFT, alignment=TA_LEFT)
    y = (BLEED + TH - 1.85) * inch
    for para in [
        "A missing slice of cherry pie. A forgotten garden gate. A suspiciously dry umbrella on a supposedly rainy morning. In <i>Something Doesn't Add Up</i>, every mystery is a cozy little puzzle you solve with your own eyes.",
        "Read the short story and each suspect's statement on the left-hand page, then study the full-page illustration on the right. Every honest neighbor's story matches the drawing — except one. Spot the contradiction, circle the clue, and catch the fibber!",
    ]:
        p = Paragraph(para, st_back)
        _, ph = p.wrap(bw, 5 * inch)
        p.drawOn(c, bx0, y - ph)
        y -= ph + 10

    y -= 6
    c.setFont("Plex-M", 10)
    c.setFillColor(GOLD)
    c.drawString(bx0, y, "INSIDE THIS BOOK:")
    y -= 14
    for b in [
        "• 40 original cozy picture mysteries in 4 escalating levels",
        "• Facing 2-page spreads: story & statements left, large B&amp;W scene right",
        "• Gentle, screen-free fun — no violence, just clever everyday clues",
        "• Complete solutions with every giveaway detail circled and explained",
    ]:
        p = Paragraph(b, st_bul)
        _, ph = p.wrap(bw, 3 * inch)
        p.drawOn(c, bx0, y - ph)
        y -= ph + 5

    # Clean empty barcode area (2.0 x 1.2 in) at bottom-right of back cover, 0.35 in from trim/spine
    bc_w, bc_h = 2.0 * inch, 1.2 * inch
    bc_x = (X_SPINE - 0.45) * inch - bc_w
    bc_y = (BLEED + 0.50) * inch
    c.setFillColor(colors.white)
    c.rect(bc_x, bc_y, bc_w, bc_h, fill=1, stroke=0)

    # Small colophon on bottom-left of back cover
    c.setFont("Plex", 8.5)
    c.setFillColor(SOFT)
    c.drawString(bx0, (BLEED + 0.78) * inch, "PUZZLES & GAMES · COZY MYSTERIES")
    c.drawString(bx0, (BLEED + 0.58) * inch, "BLAKE LA PIERRE")

    if guides:
        c.setStrokeColor(colors.cyan)
        c.setLineWidth(0.7)
        c.setDash(4, 3)
        # Trim box
        c.rect(BLEED * inch, BLEED * inch, (TW * 2 + SPINE) * inch, TH * inch)
        # Spine fold lines
        c.line(X_SPINE * inch, 0, X_SPINE * inch, CH * inch)
        c.line(X_FRONT * inch, 0, X_FRONT * inch, CH * inch)
        # Safe margin guides (0.25 in inside trim)
        c.setStrokeColor(colors.magenta)
        c.rect((X_BACK + 0.25) * inch, (BLEED + 0.25) * inch, (TW - 0.5) * inch, (TH - 0.5) * inch)
        c.rect((X_FRONT + 0.25) * inch, (BLEED + 0.25) * inch, (TW - 0.5) * inch, (TH - 0.5) * inch)

    c.save()

def main():
    out_main = os.path.join(ROOT, "something-doesnt-add-up-cover.pdf")
    out_phone = os.path.join(ROOT, "cover-something-doesnt-add-up.pdf")
    out_guides = os.path.join(TMP, "cover-guides.pdf")
    draw_cover(out_main, guides=False)
    shutil.copyfile(out_main, out_phone)
    draw_cover(out_guides, guides=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", out_main, os.path.join(PREV, "cover-full-wrap")], check=True)
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-singlefile", out_guides, os.path.join(PREV, "cover-with-kdp-guides")], check=True)
    print(f"BUILT COVER: {out_main} ({CW:.4f} x {CH:.4f} in, spine {SPINE:.4f} in)")

if __name__ == "__main__":
    main()
