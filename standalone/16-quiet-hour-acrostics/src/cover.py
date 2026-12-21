"""KDP full-wrap paperback cover for The Quiet Hour Acrostics: 6x9 trim, 0.125in bleed, white paper B&W spine = pages x 0.002252in.
Reads ../build-info.json and ../data.json -> ../standalone-16-quiet-hour-acrostics-cover.pdf"""
import json, os, re, sys
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [("Crimson", "Crimson Text/CrimsonText-Regular.ttf"), ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
             ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"), ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"),
             ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"), ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"),
             ("Plex-M", "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf")]:
    pdfmetrics.registerFont(TTFont(n, G + p))
addMapping("Crimson", 0, 0, "Crimson"); addMapping("Crimson", 0, 1, "Crimson-I")
addMapping("Crimson", 1, 0, "Crimson-B"); addMapping("Crimson", 1, 1, "Crimson-B")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
info = json.load(open(os.path.join(ROOT, "build-info.json")))
EX = json.load(open(os.path.join(ROOT, "data.json")))["example"]
PAGES = info["pages"]
BLEED = 0.125
TW, TH = 6.0, 9.0
SPINE = PAGES * 0.002252
CW = BLEED + TW + SPINE + TW + BLEED
CH = BLEED + TH + BLEED
BG = (0x2a, 0x2f, 0x2b)   # deep lamplit green-charcoal
NIGHT = colors.Color(BG[0] / 255, BG[1] / 255, BG[2] / 255)
SPINEC = colors.HexColor("#232824")
PALE = colors.HexColor("#e6e2d6")
SOFT = colors.HexColor("#b9b4a4")
GLOW = colors.HexColor("#f1e3b8")
X_BACK, X_SPINE, X_FRONT = BLEED, BLEED + TW, BLEED + TW + SPINE
LET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def scene_image():
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "illustrations", "cover-scene.png")).convert("L")
    inv = im.point(lambda v: 255 - v)
    rgb = Image.merge("RGB", [inv.point(lambda v, b=b: int(b + (232 - b) * v / 255)) for b in BG])
    path = os.path.join(ROOT, "tmp", "cover-scene-night.png")
    rgb.save(path, dpi=(300, 300))
    return path


def layout(P):
    owner = {}
    for ci, nums in enumerate(P["numbers"]):
        for n in nums: owner[n] = LET[ci]
    txt = re.sub("[^A-Z]", "", P["passage"].upper())
    cells, n = [], 0
    for wi, wd in enumerate(re.findall("[A-Za-z']+", P["passage"])):
        if wi: cells.append(("B",))
        for ch in re.sub("[^A-Za-z]", "", wd).upper():
            n += 1
            cells.append(("L", n, owner[n], ch))
    return cells


def mini_diagram(c, x, ytop, width, cols=11):
    """The worked example's diagram, solved, in pale lines."""
    cells = layout(EX)
    rows, cur = [], []
    for cl in cells:
        if not cur and cl[0] == "B": continue
        cur.append(cl)
        if len(cur) == cols: rows.append(cur); cur = []
    if cur: rows.append(cur)
    cell = width / cols
    for r, row in enumerate(rows):
        for q, cl in enumerate(row):
            cx, cy = x + q * cell, ytop - (r + 1) * cell
            if cl[0] == "B":
                c.setFillColor(SOFT); c.rect(cx, cy, cell, cell, stroke=0, fill=1); continue
            _, n, L, ch = cl
            c.setStrokeColor(PALE); c.setLineWidth(0.6); c.rect(cx, cy, cell, cell, stroke=1, fill=0)
            c.setFillColor(SOFT); c.setFont("Plex", cell * 0.24)
            c.drawString(cx + cell * 0.07, cy + cell * 0.72, str(n))
            c.drawRightString(cx + cell * 0.93, cy + cell * 0.72, L)
            c.setFillColor(GLOW); c.setFont("Plex-M", cell * 0.5)
            c.drawCentredString(cx + cell / 2, cy + cell * 0.14, ch)
    c.setStrokeColor(PALE); c.setLineWidth(1.0)
    c.rect(x, ytop - len(rows) * cell, cols * cell, len(rows) * cell, stroke=1, fill=0)
    return len(rows) * cell


def front(c, ox, scene):
    I = inch
    W = TW * I
    c.saveState()
    cp = c.beginPath(); cp.rect(ox * I, 0, (TW + BLEED) * I, CH * I); c.clipPath(cp, stroke=0, fill=0)
    c.translate(ox * I, BLEED * I)
    sw = 5.1 * I; sh = sw * 1200 / 1560
    c.drawImage(scene, (W - sw) / 2, 0.95 * I, sw, sh)
    c.setFillColor(PALE); c.setFont("PlayfairSC", 11)
    c.drawCentredString(W / 2, 8.25 * I, "50 Cozy Crostic Puzzles for Adults")
    c.setStrokeColor(SOFT); c.setLineWidth(0.8)
    c.line(2.0 * I, 8.1 * I, 4.0 * I, 8.1 * I)
    c.setFillColor(GLOW); c.setFont("PlayfairSC", 20)
    c.drawCentredString(W / 2, 7.62 * I, "The")
    c.setFillColor(colors.white); c.setFont("PlayfairSC-B", 44)
    c.drawCentredString(W / 2, 6.95 * I, "Quiet Hour")
    c.setFont("PlayfairSC-B", 38)
    c.drawCentredString(W / 2, 6.32 * I, "Acrostics")
    c.setFont("Crimson-I", 16); c.setFillColor(GLOW)
    c.drawCentredString(W / 2, 5.85 * I, "Little Stories of Home to Reveal, Letter by Letter")
    c.setFont("PlayfairSC", 9.5); c.setFillColor(SOFT)
    c.drawCentredString(W / 2, 5.5 * I, "Gentle · Steady · Deep · Original Passages · Full Solutions")
    c.setFont("Crimson-I", 14); c.setFillColor(PALE)
    c.drawCentredString(W / 2, 0.45 * I, "Blake La Pierre")
    c.restoreState()


BLURB = [
    "<b>Pour a cup of tea, settle into your favorite chair, and let a little story appear.</b>",
    "An acrostic (also called a crostic or quote puzzle) is a crossword and a hidden message rolled into one. "
    "Answer a list of ordinary clues, copy each letter into the numbered square that matches its box, and a short passage "
    "slowly comes to light, word by word. Read down the first letters of the answers and you'll find the passage's title.",
    "Every passage in this book was written for it: a small, quiet scene from home, like a kettle before breakfast, "
    "rain on the roof, or a cat who has claimed the best chair. None are famous quotations, so there is nothing to look up.",
]
FEATS = [
    "50 acrostics in three levels: 18 Gentle, 18 Steady and 14 Deep",
    "Each puzzle on a two-page spread: clues on the left, diagram on the right",
    "How-to page, solving tips and a fully worked example",
    "Notes pages at the end of each section",
    "Every puzzle checked by computer, with full solutions at the back",
    "Black-and-white ink illustrations",
]


def back(c):
    I = inch
    x0 = (X_BACK + 0.55) * I
    w = (TW - 1.1) * I
    c.setFillColor(colors.white); c.setFont("PlayfairSC-B", 16)
    c.drawCentredString((X_BACK + TW / 2) * I, (BLEED + 8.25) * I, "A Crossword and a Hidden Story in One")
    c.setStrokeColor(SOFT); c.setLineWidth(0.8)
    c.line((X_BACK + 2.1) * I, (BLEED + 8.05) * I, (X_BACK + 3.9) * I, (BLEED + 8.05) * I)
    st = ParagraphStyle("bl", fontName="Crimson", fontSize=11.5, leading=15, textColor=colors.white, alignment=TA_JUSTIFY, spaceAfter=7)
    fl = [Paragraph(t, st) for t in BLURB]
    li = ParagraphStyle("li", parent=st, alignment=TA_LEFT, fontSize=11, leading=14, leftIndent=14, firstLineIndent=-12, spaceAfter=3, textColor=PALE)
    fl += [Paragraph("•&nbsp;&nbsp;" + t, li) for t in FEATS]
    f = Frame(x0, (BLEED + 2.3) * I, w, 5.6 * I, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, showBoundary=0)
    f.addFromList(fl, c)
    assert not fl, "back cover text overflow"
    # worked-example diagram, kept left of the barcode box (barcode starts at x = X_BACK + 3.75)
    gx = (X_BACK + 0.55) * I
    gh = mini_diagram(c, gx, (BLEED + 1.95) * I, 2.75 * I, cols=11)
    c.setFillColor(SOFT); c.setFont("Crimson-I", 9)
    c.drawCentredString(gx + 1.375 * I, (BLEED + 1.95) * I - gh - 0.18 * I, "The worked example, solved: \u201c%s\u201d" % EX["passage"])
    c.setFont("PlayfairSC", 8.5); c.setFillColor(SOFT)
    c.drawString((X_BACK + 0.55) * I, (BLEED + 0.3) * I, "Puzzles & Games")


def main(out=None, guides=False):
    if out is None:
        out = os.path.join(ROOT, "standalone-16-quiet-hour-acrostics-cover.pdf")
    I = inch
    scene = scene_image()
    c = canvas.Canvas(out, pagesize=(CW * I, CH * I), initialFontName="Crimson")
    c.setTitle("The Quiet Hour Acrostics — KDP cover")
    c.setAuthor("Blake La Pierre")
    c.setFillColor(NIGHT); c.rect(0, 0, CW * I, CH * I, stroke=0, fill=1)
    back(c)
    c.setFillColor(SPINEC); c.rect(X_SPINE * I, 0, SPINE * I, CH * I, stroke=0, fill=1)
    assert PAGES >= 79
    fs = 8.5
    cap = 0.71 * fs
    assert cap <= (SPINE - 2 * 0.0625) * 72 + 0.01, (cap, SPINE)
    c.saveState()
    c.translate((X_SPINE + SPINE / 2) * I, (BLEED + TH / 2) * I)
    c.rotate(-90)
    c.setFont("PlayfairSC-B", fs); c.setFillColor(colors.white)
    c.drawCentredString(-0.6 * I, -cap / 2, "THE QUIET HOUR ACROSTICS")
    c.setFillColor(GLOW)
    c.drawCentredString(2.0 * I, -cap / 2, "50 COZY CROSTICS")
    c.setFillColor(PALE)
    c.drawCentredString(3.45 * I, -cap / 2, "BLAKE LA PIERRE")
    c.restoreState()
    front(c, X_FRONT, scene)
    bx, by = X_BACK + TW - 0.25 - 2.0, BLEED + 0.25
    if guides:
        c.setLineWidth(0.6)
        c.setStrokeColor(colors.red); c.rect(BLEED * I, BLEED * I, (CW - 2 * BLEED) * I, TH * I)
        c.setStrokeColor(colors.magenta); c.line(X_SPINE * I, 0, X_SPINE * I, CH * I); c.line(X_FRONT * I, 0, X_FRONT * I, CH * I)
        c.setStrokeColor(colors.yellow); c.rect(bx * I, by * I, 2.0 * I, 1.2 * I)
        c.setStrokeColor(colors.cyan)
        c.rect((X_SPINE + 0.0625) * I, BLEED * I, (SPINE - 0.125) * I, TH * I)
    c.showPage(); c.save()
    return dict(pages=PAGES, spine_in=round(SPINE, 6), width_in=round(CW, 6), height_in=CH, bleed_in=BLEED,
                barcode_box_in=[round(bx, 4), by, 2.0, 1.2], spine_text_pt=fs)


if __name__ == "__main__":
    m = main()
    os.makedirs(os.path.join(ROOT, "previews"), exist_ok=True)
    main(os.path.join(ROOT, "tmp", "cover-guides.pdf"), guides=True)
    print(m)
    json.dump(m, open(os.path.join(ROOT, "cover-info.json"), "w"), indent=1)
