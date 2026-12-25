"""KDP full-wrap paperback cover for Tea and Clues at Tidewhistle Cove: 6x9 trim, 0.125in bleed,
white paper B&W spine = pages x 0.002252in. Front echoes the Kindle cover (dusk teal sky, lighthouse,
harbour cottages, teacup with question-mark steam) redrawn as pale ink line art.
Reads ../build-info.json for the page count -> ../tidewhistle-cove-paperback-cover.pdf (+ phone copy)."""
import json, random, os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [("Crimson", "Crimson Text/CrimsonText-Regular.ttf"), ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
             ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"), ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"),
             ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"), ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf")]:
    try: pdfmetrics.registerFont(TTFont(n, G + p))
    except Exception as e: print("font", n, e)
from reportlab.lib.fonts import addMapping
addMapping("Crimson", 0, 0, "Crimson"); addMapping("Crimson", 0, 1, "Crimson-I")
addMapping("Crimson", 1, 0, "Crimson-B"); addMapping("Crimson", 1, 1, "Crimson-B")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
info = json.load(open(os.path.join(ROOT, "build-info.json")))
PAGES = info["pages"]
BLEED = 0.125
TW, TH = 6.0, 9.0
SPINE = PAGES * 0.002252
CW = BLEED + TW + SPINE + TW + BLEED
CH = BLEED + TH + BLEED
BG = (16, 52, 64)          # deep dusk teal, as on the Kindle cover
NIGHT = colors.Color(*[b / 255 for b in BG])
SPINEC = colors.HexColor("#0c2c38")
CREAM = colors.HexColor("#faf2de")
PALE = colors.HexColor("#e2f0ec")
GOLD = colors.HexColor("#f0c46e")
SOFT = colors.HexColor("#9fc3c4")
X_BACK, X_SPINE, X_FRONT = BLEED, BLEED + TW, BLEED + TW + SPINE
TITLE = "Tea and Clues at Tidewhistle Cove"
SUBTITLE = "30 Cozy Mini-Mysteries to Solve by Ear: Gentle Seaside Whodunits Where Nobody Gets Hurt, with the Answer After Every Case"


def scene_image():
    """The cover scene as pale lines on the teal ground (inverted ink drawing)."""
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "illustrations", "cover-scene.png")).convert("L")
    inv = im.point(lambda v: 255 - v)
    rgb = Image.merge("RGB", [inv.point(lambda v, b=b: int(b + (244 - b) * v / 255)) for b in BG])
    path = os.path.join(ROOT, "tmp", "cover-scene-night.png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rgb.save(path, dpi=(300, 300))
    return path


def fit(c, text, font, size, maxw):
    while pdfmetrics.stringWidth(text, font, size) > maxw and size > 6: size -= 0.5
    return size


def front(c, ox, scene):
    I = inch
    W = TW * I
    c.saveState()
    cp = c.beginPath(); cp.rect(ox * I, 0, (TW + BLEED) * I, CH * I); c.clipPath(cp, stroke=0, fill=0)
    c.translate(ox * I, BLEED * I)
    sw, sh = 5.3 * I, 4.32 * I
    c.drawImage(scene, (W - sw) / 2, 0.95 * I, sw, sh)
    c.setFillColor(GOLD); c.setFont("PlayfairSC", 11.5)
    c.drawCentredString(W / 2, 8.25 * I, "30 Cozy Mini-Mysteries to Solve by Ear")
    c.setStrokeColor(SOFT); c.setLineWidth(0.8)
    c.line(1.9 * I, 8.08 * I, 4.1 * I, 8.08 * I)
    c.setFillColor(CREAM)
    c.setFont("PlayfairSC-B", fit(c, "Tea and Clues", "PlayfairSC-B", 44, 5.2 * I))
    c.drawCentredString(W / 2, 7.35 * I, "Tea and Clues")
    c.setFont("Crimson-I", 28)
    c.drawCentredString(W / 2, 6.82 * I, "at")
    c.setFont("PlayfairSC-B", fit(c, "Tidewhistle Cove", "PlayfairSC-B", 40, 5.2 * I))
    c.drawCentredString(W / 2, 6.08 * I, "Tidewhistle Cove")
    c.setFont("Crimson-I", 15); c.setFillColor(PALE)
    c.drawCentredString(W / 2, 5.62 * I, "Gentle seaside whodunits. Nobody gets hurt.")
    c.setFont("PlayfairSC", 10); c.setFillColor(GOLD)
    c.drawCentredString(W / 2, 0.72 * I, "Paperback Edition  ·  Notes Pages  ·  Solutions at the Back")
    c.setFont("PlayfairSC", 15); c.setFillColor(CREAM)
    c.drawCentredString(W / 2, 0.36 * I, "Blake La Pierre")
    c.restoreState()


BLURB = [
    "<b>Pour a cup of tea, pull up a chair by the window, and see if you can solve it before Agnes does.</b>",
    "In the little seaside village of Tidewhistle Cove, a prize cake vanishes from the summer show, a garden gnome disappears overnight, "
    "and a parrot suddenly learns a brand new phrase. Agnes Bell, who runs the Kettle and Gull tea room, notices everything and knows how everyone takes their tea.",
    "Thirty short, gentle mysteries, each one about five minutes long. Every story ends with <b>Can you solve it?</b> and a pause to think. "
    "Jot down your suspects and your guess on the notes lines, then turn to the solutions at the back of the book, where Agnes explains each answer step by step.",
]
FEATS = [
    "30 cozy mini-mysteries with one fair, clear answer each",
    "A black-and-white scene illustration for every case",
    "Notes lines after every case for your suspects, clues and guesses",
    "All solutions together at the back, so there is no peeking by accident",
    "Clue stories plus seven little logic cases: who's telling the truth, who sat where, who could have got there in time",
    "Clean and kind. No murders and nobody gets hurt, only missing treasures, small fibs and borrowed belongings",
]


def back(c, scene):
    I = inch
    x0 = (X_BACK + 0.55) * I
    w = (TW - 1.1) * I
    c.setFillColor(CREAM)
    c.setFont("PlayfairSC-B", fit(c, "Thirty Little Mysteries, One Cup of Tea", "PlayfairSC-B", 17, w))
    c.drawCentredString((X_BACK + TW / 2) * I, (BLEED + 8.3) * I, "Thirty Little Mysteries, One Cup of Tea")
    c.setStrokeColor(SOFT); c.setLineWidth(0.8)
    c.line((X_BACK + 2.1) * I, (BLEED + 8.1) * I, (X_BACK + 3.9) * I, (BLEED + 8.1) * I)
    st = ParagraphStyle("bl", fontName="Crimson", fontSize=11.5, leading=15, textColor=colors.white, alignment=TA_JUSTIFY, spaceAfter=7)
    fl = [Paragraph(t, st) for t in BLURB]
    li = ParagraphStyle("li", parent=st, alignment=TA_LEFT, fontSize=11, leading=14, leftIndent=14, firstLineIndent=-12, spaceAfter=3, textColor=PALE)
    fl += [Paragraph("•&nbsp;&nbsp;" + t, li) for t in FEATS]
    f = Frame(x0, (BLEED + 2.55) * I, w, 5.4 * I, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0, showBoundary=0)
    f.addFromList(fl, c)
    assert not fl, "back cover text overflow"
    # small scene at lower left, barcode area kept clear at lower right
    c.drawImage(scene, (X_BACK + 0.45) * I, (BLEED + 0.42) * I, 2.45 * I, 2.0 * I)
    tx = (X_BACK + 3.05) * I
    c.setFillColor(GOLD); c.setFont("PlayfairSC", 9.5)
    c.drawString(tx, (BLEED + 2.12) * I, "How it works")
    c.setFillColor(PALE); c.setFont("Crimson-I", 10.5)
    for i, t in enumerate(["Read the case.", "Answer “Can you solve it?”", "Write your notes.", "Check the back of the book."]):
        c.drawString(tx, (BLEED + 1.88 - i * 0.2) * I, t)


def main(out=None, guides=False):
    if out is None:
        out = os.path.join(ROOT, "tidewhistle-cove-paperback-cover.pdf")
    I = inch
    scene = scene_image()
    c = canvas.Canvas(out, pagesize=(CW * I, CH * I), initialFontName="Crimson")
    c.setTitle(f"{TITLE} — paperback cover")
    c.setAuthor("Blake La Pierre")
    c.setFillColor(NIGHT)
    c.rect(0, 0, CW * I, CH * I, stroke=0, fill=1)
    r = random.Random(7)
    c.setFillColor(colors.Color(1, 1, 1, alpha=0.35))
    for _ in range(70):
        x = r.uniform(0, CW); y = r.uniform(BLEED + 5.6, CH)
        if X_SPINE - 0.1 < x < X_FRONT + 0.1:
            continue
        c.circle(x * I, y * I, r.uniform(0.4, 1.1), stroke=0, fill=1)
    back(c, scene)
    c.setFillColor(SPINEC)
    c.rect(X_SPINE * I, 0, SPINE * I, CH * I, stroke=0, fill=1)
    assert PAGES >= 79, "spine text only allowed for 79+ pages"
    fs = 7.0
    cap = 0.71 * fs
    assert cap <= (SPINE - 2 * 0.0625) * 72 + 0.01, (cap, SPINE)
    c.saveState()
    c.translate((X_SPINE + SPINE / 2) * I, (BLEED + TH / 2) * I)
    c.rotate(-90)
    c.setFont("PlayfairSC-B", fs)
    c.setFillColor(CREAM)
    c.drawCentredString(-0.6 * I, -cap / 2, "TEA AND CLUES AT TIDEWHISTLE COVE")
    c.setFillColor(GOLD)
    c.drawCentredString(3.1 * I, -cap / 2, "BLAKE LA PIERRE")
    c.restoreState()
    front(c, X_FRONT, scene)
    bx, by = X_BACK + TW - 0.25 - 2.0, BLEED + 0.25
    if guides:
        c.setLineWidth(0.6)
        c.setStrokeColor(colors.red); c.rect(BLEED * I, BLEED * I, (CW - 2 * BLEED) * I, TH * I)
        c.setStrokeColor(colors.magenta); c.line(X_SPINE * I, 0, X_SPINE * I, CH * I); c.line(X_FRONT * I, 0, X_FRONT * I, CH * I)
        c.setStrokeColor(colors.yellow); c.rect(bx * I, by * I, 2.0 * I, 1.2 * I)
    c.showPage()
    c.save()
    if not guides:
        shutil.copyfile(out, os.path.join(ROOT, "cover-tidewhistle-cove-paperback.pdf"))
    return dict(pages=PAGES, spine_in=round(SPINE, 6), width_in=round(CW, 6), height_in=CH, bleed_in=BLEED,
                barcode_box_in=[round(bx, 4), by, 2.0, 1.2], spine_text_pt=fs)


if __name__ == "__main__":
    m = main()
    os.makedirs(os.path.join(ROOT, "tmp"), exist_ok=True)
    main(os.path.join(ROOT, "tmp", "tidewhistle-cove-paperback-cover-guides.pdf"), guides=True)
    print(m)
    json.dump(m, open(os.path.join(ROOT, "cover-info.json"), "w"), indent=1)
