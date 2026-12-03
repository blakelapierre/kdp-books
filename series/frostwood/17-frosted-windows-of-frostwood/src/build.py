"""Builds the 6x9 interior PDF (grayscale, no bleed, mirrored margins, embedded fonts).
Same fonts / palette / page furniture as the other Frostwood Puzzle Books."""
import json, sys, math, os
sys.path.insert(0, ".")
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.platypus.flowables import Flowable
from reportlab.lib.fonts import addMapping
from names import NAMES

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [("Crimson", "Crimson Text/CrimsonText-Regular.ttf"), ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
             ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"), ("Crimson-SB", "Crimson Text/CrimsonText-SemiBold.ttf"),
             ("Crimson-BI", "Crimson Text/CrimsonText-BoldItalic.ttf"),
             ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"), ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"),
             ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"), ("Plex-M", "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf")]:
    pdfmetrics.registerFont(TTFont(n, G + p))
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
from reportlab import rl_config
rl_config.canvas_basefontname = "Crimson"
ParagraphStyle.defaults["fontName"] = "Crimson"; ParagraphStyle.defaults["bulletFontName"] = "Crimson"
addMapping("Crimson", 0, 0, "Crimson"); addMapping("Crimson", 0, 1, "Crimson-I"); addMapping("Crimson", 1, 0, "Crimson-B"); addMapping("Crimson", 1, 1, "Crimson-BI")

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "..", "data.json")))
BANDS = ["Easy", "Medium", "Hard", "Expert"]
ALL = [p for b in BANDS for p in D[b]]
EX = D["Example"][0]
NP = len(ALL)
assert [p["num"] for p in ALL] == list(range(1, NP + 1))
# the worked-example text below describes exactly this puzzle
assert EX["n"] == 5 and EX["grid"] == [[5, 2, 4, 4, 5], [1, 4, 3, 1, 5], [3, 5, 4, 5, 1], [1, 4, 2, 5, 4], [3, 1, 5, 1, 2]], EX["grid"]
assert EX["sol"] == [[0, 0, 1, 0, 1], [1, 0, 0, 0, 0], [0, 0, 0, 1, 0], [0, 1, 0, 0, 0], [1, 0, 0, 1, 0]], EX["sol"]

W, H = 6 * inch, 9 * inch
INNER, OUTER, TOP, BOT = 0.75 * inch, 0.55 * inch, 0.7 * inch, 0.75 * inch
DARK = colors.Color(0.17, 0.17, 0.17); MID = colors.Color(0.45, 0.45, 0.45); FROST = colors.Color(0.62, 0.62, 0.62)
INK = colors.Color(0.1, 0.1, 0.1); GRIDC = colors.Color(0.55, 0.55, 0.55); SHADE = colors.Color(0.42, 0.42, 0.42)
TITLE = "Frosted Windows of Frostwood"
TW = W - INNER - OUTER; TH = H - TOP - BOT

PARTS = {
 "Easy": ("Part One", "The Lodge Windows", 1,
          "Six-by-six windows from the rooms of the lodge. The basic rules and a sharp eye for twins are all you need to frost them."),
 "Medium": ("Part Two", "The Village Lanes", 2,
            "Eight-by-eight cottage windows from the village. Now and then the plain rules run out, and a short \u201cwhat if?\u201d in pencil shows which pane must frost."),
 "Hard": ("Part Three", "The Frostwood Express", 3,
          "Ten-by-ten windows from the carriages and stations of the mountain railway, each needing a few what-if steps along the way."),
 "Expert": ("Part Four", "The Mountain Huts", 4,
            "Twelve-by-twelve windows from the huts below the peaks, the largest in the book, each needing several what-if steps. Take your time and keep a soft eraser close."),
}
VIEW = [NAMES[b][i] for b in BANDS for i in range(len(D[b]))]


class Doc(BaseDocTemplate):
    def handle_pageBegin(self):
        p = self.page + 1
        left = INNER if p % 2 == 1 else OUTER
        for t in self.pageTemplates:
            for f in t.frames:
                f._x1 = left; f._geom()
        super().handle_pageBegin()
    def afterFlowable(self, fl):
        if getattr(fl, "section", None) is not None: self.section = fl.section
        if getattr(fl, "mark", None): self.marks[fl.mark] = self.page


def snowflake(c, x, y, r, col, lw=0.09):
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(r * lw); c.setLineCap(1)
    for i in range(6):
        a = math.pi / 3 * i; c.line(x, y, x + r * math.cos(a), y + r * math.sin(a))
        bx, by = x + r * 0.55 * math.cos(a), y + r * 0.55 * math.sin(a)
        for s in (-1, 1):
            b = a + s * math.pi / 4; c.line(bx, by, bx + r * 0.3 * math.cos(b), by + r * 0.3 * math.sin(b))
    c.restoreState()


def frost_icon(c, x, y, s):
    """A tiny 2x2 window, one pane frosted (shaded), centred on (x, y)."""
    b = s * 0.36; c.saveState(); c.setLineWidth(0.5); c.setStrokeColor(GRIDC)
    c.setFillColor(SHADE); c.rect(x - b, y, b, b, stroke=0, fill=1); c.rect(x, y - b, b, b, stroke=0, fill=1)
    c.rect(x - b, y - b, 2 * b, 2 * b, stroke=1, fill=0); c.line(x, y - b, x, y + b); c.line(x - b, y, x + b, y)
    c.restoreState()


def page_end(c, doc):
    p = doc.page; kind = getattr(doc, "pkind", {}).get(p, "normal")
    if kind == "blank":
        draw_ill(c, "v_moon", (INNER if p % 2 else OUTER) + (TW - 1.9 * inch) / 2, BOT + TH / 2 - 0.42 * inch, 1.9 * inch, 0.85 * inch); return
    if kind in ("title", "nofolio"): return
    c.saveState()
    c.setFont("Crimson", 9); c.setFillColor(MID)
    c.drawCentredString(W / 2 + ((INNER - OUTER) / 2 if p % 2 else -(INNER - OUTER) / 2), 0.42 * inch, str(p))
    if kind != "opener":
        c.setFont("PlayfairSC", 7.5); c.setFillColor(MID)
        hdr = TITLE if p % 2 == 0 else getattr(doc, "section", "")
        if p % 2 == 0: c.drawString(OUTER, H - 0.42 * inch, hdr)
        else: c.drawRightString(W - OUTER, H - 0.42 * inch, hdr)
    c.restoreState()


class Kind(Flowable):
    def __init__(s, kind=None, section=None, mark=None): s.kind = kind; s.section = section; s.mark = mark; s.width = s.height = 0
    def wrap(s, aw, ah): return 0, 0
    def draw(s):
        doc = s.canv._doctemplate
        if s.kind: doc.pkind[doc.page] = s.kind


body = ParagraphStyle("b", fontName="Crimson", fontSize=11.2, leading=15, alignment=TA_JUSTIFY, firstLineIndent=14, textColor=INK)
body0 = ParagraphStyle("b0", parent=body, firstLineIndent=0)
h1 = ParagraphStyle("h1", fontName="PlayfairSC-B", fontSize=20, leading=24, alignment=TA_CENTER, textColor=DARK, spaceAfter=2)
kick = ParagraphStyle("k", fontName="PlayfairSC", fontSize=9.5, leading=12, alignment=TA_CENTER, textColor=MID, spaceAfter=4)
small = ParagraphStyle("s", fontName="Crimson-I", fontSize=10, leading=13, alignment=TA_CENTER, textColor=colors.Color(.3, .3, .3))
bullet = ParagraphStyle("li", parent=body0, alignment=TA_LEFT, leftIndent=14, firstLineIndent=-12, spaceAfter=3)
FL = "<font name='DejaVu' color='#9e9e9e' size='9'>❄</font>&nbsp;&nbsp;"


class Flake(Flowable):
    def __init__(s, r=6): s.r = r; s.width = 0; s.height = 2 * r + 6
    def wrap(s, aw, ah): s.aw = aw; return aw, s.height
    def draw(s):
        c = s.canv; c.setStrokeColor(FROST); c.setLineWidth(0.5)
        c.line(s.aw / 2 - 60, s.r + 3, s.aw / 2 - s.r - 6, s.r + 3); c.line(s.aw / 2 + s.r + 6, s.r + 3, s.aw / 2 + 60, s.r + 3)
        snowflake(c, s.aw / 2, s.r + 3, s.r, DARK)
def heading(k, t): return [Paragraph(k, kick), Paragraph(t, h1), Flake(), Spacer(1, 8)]


GAPF = 0.0
def gsize(n, b): return n * b


def draw_grid(c, x0, ytop, b, p, frosted=None, clear=(), fs=None, lw=None):
    """(x0, ytop) = top-left corner, b = square size. frosted = set of (r, c) drawn shaded (the solution or a
    step of the worked example); clear = set of (r, c) circled as known to stay clear."""
    n = p["n"]; frosted = frosted or set()
    c.saveState()
    fs = fs or b * 0.56
    for (r, cc) in frosted:
        c.setFillColor(SHADE); c.rect(x0 + cc * b, ytop - (r + 1) * b, b, b, stroke=0, fill=1)
    c.setStrokeColor(GRIDC); c.setLineWidth(max(0.35, min(0.7, b * 0.022)))
    for i in range(1, n):
        c.line(x0 + i * b, ytop, x0 + i * b, ytop - n * b); c.line(x0, ytop - i * b, x0 + n * b, ytop - i * b)
    c.setStrokeColor(INK); c.setLineWidth(lw or max(0.8, min(1.6, b * 0.05))); c.rect(x0, ytop - n * b, n * b, n * b, stroke=1, fill=0)
    for r in range(n):
        for cc in range(n):
            fz = (r, cc) in frosted
            c.setFillColor(colors.white if fz else INK); c.setFont("Plex-M", fs)
            c.drawCentredString(x0 + cc * b + b / 2, ytop - r * b - b / 2 - fs * 0.35, str(p["grid"][r][cc]))
            if (r, cc) in clear:
                c.setStrokeColor(MID); c.setLineWidth(0.6); c.circle(x0 + cc * b + b / 2, ytop - r * b - b / 2, b * 0.36, stroke=1, fill=0)
    c.restoreState()


def sol_set(p): return {(r, cc) for r in range(p["n"]) for cc in range(p["n"]) if p["sol"][r][cc]}


def rating(c, x, y, k, r=4.2, gap=11):
    for i in range(4):
        snowflake(c, x - (3 - i) * gap, y, r, DARK if i < k else colors.Color(.78, .78, .78), lw=0.12)


STEP = {"Easy": 0.44 * inch, "Medium": 0.37 * inch, "Hard": 0.44 * inch, "Expert": 0.38 * inch}


class PuzzleBlock(Flowable):
    def __init__(s, p, h): s.p = p; s.h = h; s.width = TW; s.height = h
    def wrap(s, aw, ah): return TW, s.h
    def draw(s):
        c = s.canv; p = s.p; cs = STEP[p["band"]]
        gw = gh = gsize(p["n"], cs)
        full = s.h > TH / 2
        foot = 0.42 * inch if full else 0
        hdr = 0.3 * inch; gap = 0.16 * inch
        block = hdr + gap + gh
        ytop = s.h if full else s.h - max(0, (s.h - block) / 2 - 2)
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 15); c.drawString(0, ytop - 13, f"No. {p['num']}")
        wno = pdfmetrics.stringWidth(f"No. {p['num']}", "PlayfairSC-B", 15)
        c.setFont("Crimson-I", 10.5); c.setFillColor(MID)
        c.drawString(wno + 8, ytop - 13, VIEW[p["num"] - 1][0].upper() + VIEW[p["num"] - 1][1:])
        rating(c, TW - 5, ytop - 9, PARTS[p["band"]][2])
        c.setFont("Plex", 7.5); c.setFillColor(MID)
        c.drawRightString(TW - 50, ytop - 12, f"{p['band'].upper()} · {p['n']}×{p['n']}")
        c.setStrokeColor(FROST); c.setLineWidth(0.5); c.line(0, ytop - 20, TW, ytop - 20)
        gtop = ytop - hdr - gap
        draw_grid(c, (TW - gw) / 2, gtop, cs, p)
        if full:
            free_lo, free_hi = foot, gtop - gh - 6
            vh = min(0.85 * inch, free_hi - free_lo - 6)
            if vh >= 0.5 * inch:
                draw_ill(c, VIGNETTES[p["num"] % len(VIGNETTES)], 0, free_lo + (free_hi - free_lo - vh) / 2, TW, vh)
            yb = 6; c.setStrokeColor(FROST); c.setLineWidth(0.5); c.line(0, yb + 16, TW, yb + 16)
            c.setFont("PlayfairSC", 8.5); c.setFillColor(MID)
            c.drawString(0, yb, "Started"); c.line(40, yb - 1, 120, yb - 1)
            c.drawString(140, yb, "Finished"); c.line(182, yb - 1, 245, yb - 1)
            c.drawRightString(TW - 26, yb, "Panes frosted"); frost_icon(c, TW - 10, yb + 3, 18)


class SolutionBlock(Flowable):
    def __init__(s, p, w, h, cell): s.p = p; s.width = w; s.height = h; s.cell = cell
    def wrap(s, aw, ah): return s.width, s.height
    def draw(s):
        c = s.canv; p = s.p; cs = s.cell
        gw = gsize(p["n"], cs)
        c.setFont("PlayfairSC-B", 10); c.setFillColor(DARK); c.drawString(0, s.height - 10, f"No. {p['num']}")
        draw_grid(c, (s.width - gw) / 2, s.height - 15, cs, p, frosted=sol_set(p), fs=max(4.6, cs * 0.56), lw=0.7)


# worked example: 1-based rows/columns in the text
def rc(cells): return {(r - 1, c - 1) for (r, c) in cells}
EX_STEP3 = (rc({(2, 1), (5, 1), (1, 5), (1, 3)}), rc({(3, 1), (4, 1), (1, 1), (2, 2), (5, 2), (1, 4), (2, 5), (1, 2), (2, 3)}))


class Example(Flowable):
    def __init__(s, panels, cell, cap):
        s.panels = panels; s.cell = cell; s.cap = cap; s.width = TW
        s.height = gsize(EX["n"], cell) + 24
    def wrap(s, aw, ah): return TW, s.height
    def draw(s):
        c = s.canv; cs = s.cell; k = len(s.panels)
        gw = gsize(EX["n"], cs)
        gap = (TW - k * gw - 16) / max(k - 1, 1); x = 8
        for i, (fz, cl) in enumerate(s.panels):
            draw_grid(c, x, s.height - 4, cs, EX, frosted=fz, clear=cl)
            c.setFont("Crimson-I", 9); c.setFillColor(MID); c.drawCentredString(x + gw / 2, 2, s.cap[i])
            x += gw + gap


class RuleArt(Flowable):
    """Three tiny grids: a finished 3x3 (yes), two clear 2s in a row (no), frosted squares touching (no)."""
    def __init__(s): s.width = TW; s.height = 1.0 * inch
    def wrap(s, aw, ah): return TW, s.height
    def draw(s):
        c = s.canv; b = 0.22 * inch
        def cross(x, y):
            c.setStrokeColor(INK); c.setLineWidth(1.6); d = 4.2
            c.line(x - d, y - d, x + d, y + d); c.line(x - d, y + d, x + d, y - d)
        ok = dict(n=3, grid=[[2, 1, 2], [3, 2, 1], [1, 3, 3]]); ok_f = {(0, 2), (2, 1)}
        dup = dict(n=3, grid=[[2, 1, 2], [3, 2, 1], [1, 3, 3]]); dup_f = {(2, 1)}
        tch = dict(n=3, grid=[[2, 1, 2], [3, 2, 1], [1, 3, 3]]); tch_f = {(0, 2), (1, 2), (2, 1)}
        grids = [(ok, ok_f, "A finished window: yes"), (dup, dup_f, "Two clear 2s in a row: no"), (tch, tch_f, "Frost touching frost: no")]
        cols = [TW * 0.17, TW * 0.5, TW * 0.83]; gw = gsize(3, b)
        ytop = s.height - 2
        for (p, f, cap), cx in zip(grids, cols):
            draw_grid(c, cx - gw / 2, ytop, b, p, frosted=f, fs=b * 0.58, lw=0.9)
            c.setFont("Crimson-I", 9); c.setFillColor(MID); c.drawCentredString(cx, 2, cap)
        cross(cols[1] + gw / 2 + 9, ytop - b / 2)          # beside the bad row
        cross(cols[2] + gw / 2 + 9, ytop - b)              # beside the touching frosted squares


ILL = os.path.join(HERE, "..", "illustrations")
VIGNETTES = ["v_window", "v_lantern", "v_mug", "v_carriage", "v_cottage"]
def ill(name): return os.path.join(ILL, name + ".png")

def draw_ill(c, name, x, y, w, h):
    """Place a 300 DPI ink illustration (made by illustrations.py) inside the box, keeping its aspect ratio."""
    from reportlab.lib.utils import ImageReader
    img = ImageReader(ill(name)); iw, ih = img.getSize()
    sc = min(w / iw, h / ih); dw, dh = iw * sc, ih * sc
    c.drawImage(ill(name), x + (w - dw) / 2, y + (h - dh) / 2, dw, dh)

class Art(Flowable):
    def __init__(s, name, w, h): s.name = name; s.width = w; s.height = h
    def wrap(s, aw, ah): return s.width, s.height
    def draw(s): draw_ill(s.canv, s.name, 0, 0, s.width, s.height)


EX_STEPS = [
    "Column 1 reads 5, 1, 3, 1, 3 from the top. Of the two <b>1</b>s, at least one must be frosted, and frost never touches frost, so the square between them (row 3) stays clear. For the same reason the square between the two <b>3</b>s (row 4) stays clear.",
    "Row 4, column 1 is a clear <b>1</b>, so the other <b>1</b> in column 1 (row 2) must be frosted. Row 3, column 1 is a clear <b>3</b>, so the <b>3</b> in row 5 is frosted too.",
    "Squares beside frost stay clear: row 1 and row 3 of column 1, and the squares to the right of both frosted panes. Row 1 then starts with a clear <b>5</b>, so the <b>5</b> at the end of row 1 is frosted, and its neighbours stay clear. That clear <b>4</b> in row 1, column 4 frosts the <b>4</b> beside it, whose neighbours stay clear as well. (This is the middle picture.)",
    "Row 2, column 2 is a clear <b>4</b>, so the <b>4</b> two squares below it, in row 4, is frosted. Its neighbours stay clear, among them the <b>5</b> in row 3, column 2, which frosts the other <b>5</b> in row 3 (column 4).",
    "Row 2, column 4 sits beside that frost, so it is a clear <b>1</b>, and the <b>1</b> at the bottom of column 4 is frosted.",
    "No square left has a clear twin in its row or column, so they all stay clear. Check: no number repeats among the clear squares of any row or column, no frosted panes touch, and the clear squares join up in one piece.",
]


def build(recto_fix):
    S = []
    def recto(tag):
        S.append(PageBreak())
        if tag in recto_fix: S.extend([Kind("blank"), PageBreak()])
        S.append(Kind(mark=tag))
    S += [Kind("title"), Spacer(1, 2.2 * inch),
          Paragraph("Frosted Windows<br/>of Frostwood", ParagraphStyle("ht", fontName="PlayfairSC-B", fontSize=26, leading=30, alignment=TA_CENTER, textColor=DARK)),
          Spacer(1, 10), Flake(), Spacer(1, 0.5 * inch), Art("v_window", TW, 0.85 * inch),
          PageBreak(), Kind("title"), Spacer(1, 0.05 * inch), Art("frontispiece", TW, 7.0 * inch), Spacer(1, 6),
          Paragraph("The lodge window seat on a snowy night", ParagraphStyle("fc", parent=small, fontSize=10)),
          PageBreak()]
    S += [Kind("title"), Spacer(1, 0.5 * inch),
          Paragraph("A Window-Frost Puzzle Book", ParagraphStyle("t0", parent=kick, fontSize=11, textColor=MID)),
          Spacer(1, 10),
          Paragraph("Frosted Windows<br/>of Frostwood", ParagraphStyle("tt", fontName="PlayfairSC-B", fontSize=38, leading=42, alignment=TA_CENTER, textColor=DARK)),
          Spacer(1, 14),
          Paragraph(f"{NP} Hitori logic puzzles<br/>from the lodge to the mountain huts", ParagraphStyle("t2", parent=small, fontSize=13, leading=17)),
          Spacer(1, 0.4 * inch), Art("title", TW, 2.6 * inch), Spacer(1, 0.4 * inch),
          Paragraph("A Frostwood Puzzle Book", ParagraphStyle("t3", parent=kick, fontSize=10, textColor=DARK)),
          Paragraph("Blake La Pierre", ParagraphStyle("t4", parent=small, fontSize=11))]
    S += [PageBreak(), Kind("nofolio"), Spacer(1, 3.6 * inch)]
    cs = ParagraphStyle("cp", parent=body0, fontSize=9, leading=12, alignment=TA_LEFT)
    for t in [f"<i>Frosted Windows of Frostwood: {NP} Hitori Logic Puzzles</i>",
              "Copyright © 2026 Blake La Pierre. All rights reserved.",
              "No part of this book may be reproduced in any form without written permission from the author, except for brief quotations in reviews. Readers are welcome to photocopy puzzle pages for their own personal use while solving.",
              "Frostwood, its lodge, village, railway and mountain huts are imaginary. Any resemblance to real places is coincidental.",
              "First edition, 2026",
              "Set in Crimson Text, Playfair Display SC and IBM Plex Sans Condensed, used under the SIL Open Font License."]:
        S += [Paragraph(t, cs), Spacer(1, 6)]
    recto("contents")
    S += [Kind(section="Contents"), Spacer(1, 0.3 * inch)] + heading("Frosted Windows of Frostwood", "Contents")
    S.append(("TOC",))
    S += [Spacer(1, 0.35 * inch),
          Paragraph("On the coldest nights in Frostwood, frost creeps across the window panes: at the lodge, in the village, on the carriages of the Frostwood Express and up at the mountain huts. "
                    "Every window in this book is a grid of numbered panes. Frost over some of them so that no number shows twice in any row or column, no two frosted panes touch, and the clear panes still join up so you can see out. "
                    f"There are {NP} windows. Every puzzle has exactly one solution, and every one can be solved by logic alone, with no guessing.",
                    ParagraphStyle("in", parent=small, fontSize=10.5, leading=14))]
    recto("howto")
    S += [Kind(section="How to Play"), Spacer(1, 0.05 * inch)] + heading("Before You Begin", "How to Play")[:-1] + [Spacer(1, 2)]
    hb = ParagraphStyle("hb", parent=bullet, fontSize=10.2, leading=13.0, spaceAfter=2.0)
    S += [Paragraph("Each puzzle is a window: a square grid of panes, each with a number. Some numbers appear more than once in a row or column. Frost over (shade in) some of the panes so that:",
                    ParagraphStyle("hb0", parent=body0, fontSize=10.6, leading=13.8)), Spacer(1, 2)]
    for t in ["<b>No number shows twice</b> among the clear panes of any row or any column.",
              "<b>Frosted panes never touch</b> side by side (touching at a corner is fine).",
              "<b>All the clear panes join up</b> into one piece, moving from pane to pane side by side, so you can still see out of the window.",
              "Shade the frosted panes in pencil. It helps to draw a small circle around a pane you know stays clear."]:
        S.append(Paragraph(FL + t, hb))
    S += [Spacer(1, 3), RuleArt(), Spacer(1, 5),
          Paragraph("<b>Useful Tricks</b>", ParagraphStyle("x", parent=body0, alignment=TA_CENTER, textColor=DARK)), Spacer(1, 2)]
    for t in ["<b>Beside frost.</b> Every pane next to a frosted pane stays clear. Circle it.",
              "<b>Clear twins.</b> When you circle a number, every other copy of it in that row and column must be frosted.",
              "<b>Between twins.</b> In A&nbsp;B&nbsp;A, one of the two As is frosted, so B in the middle stays clear. Two twins side by side mean one of them is clear, so any other copy of that number in the line is frosted.",
              "<b>Only one.</b> A number with no twin left in its row or column stays clear.",
              "<b>Don\u2019t wall it off.</b> Never frost a pane that would cut the clear panes into two pieces.",
              "<b>What if?</b> From Part Two on, pencil in a frost and follow it until something breaks, then rub it out: that pane stays clear."]:
        S.append(Paragraph(FL + t, hb))
    S += [PageBreak(), Kind(section="How to Play"), Spacer(1, 0.05 * inch)] + heading("Let’s Frost a Window", "A Worked Example")
    S.append(Example([(set(), set()), EX_STEP3, (sol_set(EX), set())], 0.27 * inch, ["The puzzle", "After step 3", "Solved"]))
    S.append(Spacer(1, 8))
    S.append(Paragraph("This little 5×5 window uses the numbers 1 to 5. Rows count from the top and columns from the left. Circles mark panes known to stay clear.",
                       ParagraphStyle("exi", parent=body0, fontSize=10.3, leading=13.3, spaceAfter=3)))
    ex = ParagraphStyle("exs", parent=bullet, fontSize=10.1, leading=12.9, spaceAfter=2.2)
    for i, t in enumerate(EX_STEPS, 1):
        S.append(Paragraph(f"<font name='PlayfairSC-B' color='#2b2b2b'>{i}.</font>&nbsp;&nbsp;" + t, ex))
    S.append(Spacer(1, 3))
    S.append(Paragraph("Seven panes are frosted and the window is done. Solutions are at the back of the book.", ParagraphStyle("sm2", parent=small, fontSize=9.5)))
    for band in BANDS:
        part, place, k, blurb = PARTS[band]; ps = D[band]
        recto(band)
        S += [Kind("opener"), Kind(section=f"{part} · {place}"), Spacer(1, 0.9 * inch)] + heading(f"{part} · {band} · {ps[0]['n']}×{ps[0]['n']}", place)
        S += [Paragraph(f"Puzzles {ps[0]['num']} to {ps[-1]['num']}", ParagraphStyle("pn", parent=small, fontSize=11)), Spacer(1, 14),
              Paragraph(blurb, ParagraphStyle("bl", parent=small, fontSize=11, leading=15)), Spacer(1, 0.4 * inch),
              Art("opener-" + band.lower(), TW, 2.4 * inch)]
        S.append(PageBreak())
        if band in ("Easy", "Medium"):
            for i in range(0, len(ps), 2):
                S += [PuzzleBlock(ps[i], TH / 2 - 1)]
                if i + 1 < len(ps): S.append(PuzzleBlock(ps[i + 1], TH / 2 - 1))
                S.append(PageBreak())
        else:
            for p in ps: S += [PuzzleBlock(p, TH - 2), PageBreak()]
        S.pop()
    recto("solutions")
    S += [Kind("opener"), Kind(section="Solutions"), Spacer(1, 2.4 * inch)] + heading("The Glazier’s Notebook", "Solutions")
    S.append(Paragraph("Each solution shows the full window with the frosted panes shaded.", small))
    for group, (cols, rows) in ((("Easy", "Medium"), (3, 4)), (("Hard",), (2, 3)), (("Expert",), (2, 3))):
        ps = [p for b in group for p in D[b]]
        per = cols * rows; bw = TW / cols; bh = (TH - 4) / rows
        for i in range(0, len(ps), per):
            chunk = ps[i:i + per]
            S += [PageBreak(), Kind(section=f"Solutions · Nos. {chunk[0]['num']}–{chunk[-1]['num']}")]
            grid = []
            for r in range(rows):
                row = []
                for j in range(i + r * cols, i + r * cols + cols):
                    if j < len(ps):
                        q = ps[j]; cell = min((bw - 14), (bh - 22)) / (q["n"] + (q["n"] - 1) * GAPF)
                        row.append(SolutionBlock(q, bw - 6, bh - 4, cell))
                    else: row.append("")
                grid.append(row)
            t = Table(grid, colWidths=[bw] * cols, rowHeights=[bh] * rows)
            t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Crimson", 10), ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                                   ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            S.append(t)
    recto("about")
    S += [Kind("nofolio"), Spacer(1, 0.05 * inch)] + heading("Thank You for Puzzling", "Frosted Windows of Frostwood")
    S.append(Paragraph("If you enjoyed frosting the windows of Frostwood, a short review helps other puzzlers find the book. "
                       "We read every one, usually from the lodge window seat with a mug of cocoa once the lamps are lit.",
                       ParagraphStyle("ty", parent=body0, alignment=TA_CENTER, fontSize=10.8, leading=14)))
    S += [Spacer(1, 0.06 * inch), Flake(), Spacer(1, 4),
          Paragraph("Also by Blake La Pierre", ParagraphStyle("ab", parent=kick, fontSize=11, textColor=DARK)),
          Paragraph("A Frostwood Puzzle Book", ParagraphStyle("ab0", parent=small, fontSize=9.5)), Spacer(1, 3)]
    for t, d in [("The Thief Stayed the Night", "A snowbound hotel mystery puzzle book: twelve cozy elimination cases."),
                 ("Frostwood Express", "200 Train Tracks logic puzzles."),
                 ("Stars over Frostwood", "180 Star Battle logic puzzles."),
                 ("Tents in Frostwood", "180 Tents and Trees logic puzzles."),
                 ("Riddles by the Frostwood Fire", "140 cozy winter riddles and text logic puzzles for Kindle."),
                 ("The Frostwood Sketchbook", "140 nonogram picture puzzles."),
                 ("Bridges of Frostwood", "180 Hashi bridges logic puzzles."),
                 ("Fences of Frostwood", "100 Slitherlink logic puzzles."),
                 ("The Lockboxes of Frostwood", "120 crack-the-code logic puzzles for Kindle."),
                 ("Snow Paths of Frostwood", "160 Nurikabe logic puzzles."),
                 ("Chimneys of Frostwood", "100 Skyscrapers logic puzzles."),
                 ("The Fibbers of Frostwood", "120 truth-teller and fibber logic puzzles for Kindle."),
                 ("The Icicles of Frostwood", "160 Futoshiki logic puzzles."),
                 ("Side by Side in Frostwood", "120 line-up logic puzzles for Kindle."),
                 ("The Quilts of Frostwood", "100 Shikaku logic puzzles.")]:
        S += [Paragraph(f"<i>{t}</i>", ParagraphStyle("ab2", parent=body0, alignment=TA_CENTER, fontSize=10.5, leading=12)),
              Paragraph(d, ParagraphStyle("ab3", parent=small, fontSize=8.3, leading=9.6))]
    pass  # no room for the thanks vignette under the 15-book list
    S.append(("PAD",))
    return S


def render(recto_fix, out, toc):
    S = build(recto_fix)
    if toc.get("_odd"): S += [PageBreak(), Kind("blank")]
    for i, x in enumerate(S):
        if x == ("PAD",): S[i] = Spacer(0, 0); continue
        if isinstance(x, tuple):
            rows = [("How to Play", toc.get("howto", 0)), ("A Worked Example", toc.get("howto", 0) + 1)]
            for b in BANDS:
                part, place, k, _ = PARTS[b]; ps = D[b]
                rows.append((f"{part} · {place}<br/><font size='9.5' color='#737373'>{b} · {ps[0]['n']}×{ps[0]['n']} · Puzzles {ps[0]['num']}–{ps[-1]['num']}</font>", toc.get(b, 0)))
            rows += [("Solutions", toc.get("solutions", 0))]
            t = Table([[Paragraph(a, ParagraphStyle("tc", parent=body0, fontSize=11.5, leading=14)), str(b)] for a, b in rows], colWidths=[TW - 0.5 * inch, 0.5 * inch])
            t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Crimson", 11), ("FONT", (1, 0), (1, -1), "Crimson", 11.5), ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.3, FROST), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
            S[i] = t
    fr = Frame(INNER, BOT, TW, TH, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc = Doc(out, pagesize=(W, H), initialFontName="Crimson", title=f"Frosted Windows of Frostwood: {NP} Hitori Logic Puzzles", author="Blake La Pierre",
              subject="Hitori logic puzzle book", pageTemplates=[PageTemplate("normal", [fr], onPageEnd=page_end)])
    doc.pkind = {}; doc.marks = {}; doc.section = ""
    doc.build(S)
    return doc.marks, doc.page


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../frostwood-17-frosted-windows-of-frostwood-interior.pdf"
    fix = set(); toc = {}
    for it in range(40):
        marks, pages = render(fix, out, toc)
        bad = sorted((p, k) for k, p in marks.items() if p % 2 == 0)
        marks["_odd"] = toc.get("_odd", False) ^ (pages % 2 == 1)
        if not bad and marks == toc: break
        if bad: fix ^= {bad[0][1]}
        toc = marks
    marks.pop("_odd", None)
    print("pages", pages, "marks", marks)
    json.dump(dict(pages=pages, marks=marks), open("../build-info.json", "w"))
