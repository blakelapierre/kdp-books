"""Builds the 6x9 interior PDF (grayscale, no bleed, mirrored margins, embedded fonts) for the
HARDCOVER edition of Lantern Walks of Frostwood (book 19). Same fonts / palette / page furniture as the other Frostwood Puzzle Books."""
import json, sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
assert EX["pearls"] == [[0, 0, "b"], [1, 3, "b"], [3, 1, "w"], [3, 2, "w"], [4, 4, "b"]], EX["pearls"]
assert EX["sol"]["h"] == [[1, 1, 1, 1], [0, 1, 1, 0], [1, 0, 0, 0], [1, 1, 1, 0], [1, 1, 1, 1]], EX["sol"]["h"]
assert EX["sol"]["v"] == [[1, 0, 0, 0, 1], [1, 1, 0, 1, 1], [0, 0, 0, 1, 1], [1, 0, 0, 0, 1]], EX["sol"]["v"]

W, H = 6 * inch, 9 * inch
INNER, OUTER, TOP, BOT = 0.75 * inch, 0.55 * inch, 0.7 * inch, 0.75 * inch
DARK = colors.Color(0.17, 0.17, 0.17); MID = colors.Color(0.45, 0.45, 0.45); FROST = colors.Color(0.62, 0.62, 0.62)
INK = colors.Color(0.1, 0.1, 0.1); XC = colors.Color(0.42, 0.42, 0.42)
TITLE = "Lantern Walks of Frostwood"
TW = W - INNER - OUTER; TH = H - TOP - BOT

PARTS = {
 "Easy": ("Part One", "The Village Lanes", 1,
          "Six-by-six walks around the village on lantern night. Every walk can be finished with the first rules: a black lantern that can only turn one way, a white lantern that can only run one way, and a square with only one way left to go."),
 "Medium": ("Part Two", "The Lodge Grounds", 2,
            "Eight-by-eight walks through the lodge gardens and around the skating pond. Now you will also need the loop rule: never join the two ends of one path if that closes a small loop that leaves lanterns outside."),
 "Hard": ("Part Three", "The Railway", 3,
          "Ten-by-ten walks along the platforms and sidings of the Frostwood Express. Each one needs one to three careful what-if steps: pencil in a step, follow it until something breaks, then rub it out."),
 "Expert": ("Part Four", "The Mountain Path", 4,
            "Twelve-by-twelve walks up the mountain to the huts under the peaks. Each one needs six to ten what-if steps, with long chains of reasoning between them."),
}
PREP = {"Easy": "", "Medium": "", "Hard": "", "Expert": ""}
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



def lantern_icon(c, x, y, s):
    """A tiny hand lantern centred on (x, y)."""
    c.saveState(); c.setStrokeColor(INK); c.setFillColor(colors.white); c.setLineWidth(max(0.6, s * 0.06)); c.setLineJoin(1); c.setLineCap(1)
    w = s * 0.4; h = s * 0.5; yb = y - s * 0.38
    p = c.beginPath(); p.moveTo(x - w / 2, yb); p.lineTo(x + w / 2, yb); p.lineTo(x + w * 0.42, yb + h); p.lineTo(x - w * 0.42, yb + h); p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(INK)
    p = c.beginPath(); p.moveTo(x - w * 0.55, yb + h); p.lineTo(x + w * 0.55, yb + h); p.lineTo(x, yb + h + s * 0.2); p.close(); c.drawPath(p, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(x - w * 0.12, yb + h * 0.2); p.lineTo(x + w * 0.12, yb + h * 0.2); p.lineTo(x, yb + h * 0.7); p.close(); c.drawPath(p, stroke=0, fill=1)
    c.arc(x - w * 0.22, yb + h + s * 0.12, x + w * 0.22, yb + h + s * 0.36, 0, 180)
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



MARGIN = 0.0   # no clues outside the grid


def grid_size(p, s):
    n = p["n"]; return n * s, n * s


def sol_edges(p, part=None):
    """Walk edges as ((r, c), (r2, c2)) pairs; part = optional set of ("h"/"v", r, c) to draw instead."""
    n = p["n"]; out = []
    if part is not None:
        for k, r, c in part: out.append(((r, c), (r, c + 1)) if k == "h" else ((r, c), (r + 1, c)))
        return out
    for r in range(n):
        for c in range(n - 1):
            if p["sol"]["h"][r][c]: out.append(((r, c), (r, c + 1)))
    for r in range(n - 1):
        for c in range(n):
            if p["sol"]["v"][r][c]: out.append(((r, c), (r + 1, c)))
    return out


def draw_walk(c, x0, ytop, s, p, show=False, part=None):
    """(x0, ytop) = top-left corner of the grid. show: draw the solved walk; part: draw only these edges."""
    n = p["n"]
    X = lambda cc: x0 + cc * s; Y = lambda rr: ytop - rr * s
    c.saveState(); c.setLineCap(1); c.setLineJoin(1)
    c.setStrokeColor(FROST); c.setLineWidth(max(0.35, s * 0.014))
    for i in range(1, n):
        c.line(X(i), Y(0), X(i), Y(n)); c.line(X(0), Y(i), X(n), Y(i))
    c.setStrokeColor(INK); c.setLineWidth(max(1.0, s * 0.05)); c.rect(X(0), Y(n), n * s, n * s, stroke=1, fill=0)
    if show or part is not None:
        es = sol_edges(p, part)
        c.setStrokeColor(INK); c.setLineWidth(max(1.3, s * 0.12)); c.setLineCap(1)
        for (r1, c1), (r2, c2) in es:
            c.line(X(c1) + s / 2, Y(r1) - s / 2, X(c2) + s / 2, Y(r2) - s / 2)
    rad = s * 0.3
    for r, cc, k in p["pearls"]:
        cx, cy = X(cc) + s / 2, Y(r) - s / 2
        c.setLineWidth(max(0.8, s * 0.06)); c.setStrokeColor(INK)
        c.setFillColor(INK if k == "b" else colors.white)
        c.circle(cx, cy, rad, stroke=1, fill=1)
    c.restoreState()


def rating(c, x, y, k, r=4.2, gap=11):
    for i in range(4):
        snowflake(c, x - (3 - i) * gap, y, r, DARK if i < k else colors.Color(.78, .78, .78), lw=0.12)



STEP = {"Easy": 0.46 * inch, "Medium": 0.36 * inch, "Hard": 0.305 * inch, "Expert": 0.37 * inch}



class PuzzleBlock(Flowable):
    def __init__(s, p, h): s.p = p; s.h = h; s.width = TW; s.height = h
    def wrap(s, aw, ah): return TW, s.h
    def draw(s):
        c = s.canv; p = s.p; cs = STEP[p["band"]]
        gw, gh = grid_size(p, cs)
        full = s.h > TH / 2
        foot = 0.42 * inch if full else 0
        hdr = 0.3 * inch; gap = 0.2 * inch
        block = hdr + gap + gh
        if full: ytop = s.h
        else: ytop = s.h - max(0, (s.h - block) / 2 - 2)
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 15); c.drawString(0, ytop - 13, f"No. {p['num']}")
        wno = pdfmetrics.stringWidth(f"No. {p['num']}", "PlayfairSC-B", 15)
        c.setFont("Crimson-I", 10.5); c.setFillColor(MID)
        c.drawString(wno + 8, ytop - 13, PREP[p["band"]] + VIEW[p["num"] - 1])
        rating(c, TW - 5, ytop - 9, PARTS[p["band"]][2])
        c.setFont("Plex", 7.5); c.setFillColor(MID)
        c.drawRightString(TW - 50, ytop - 12, f"{p['band'].upper()} · {p['n']}×{p['n']}")
        c.setStrokeColor(FROST); c.setLineWidth(0.5); c.line(0, ytop - 20, TW, ytop - 20)
        gtop = ytop - hdr - gap
        draw_walk(c, (TW - gw) / 2, gtop, cs, p)
        if full:
            free_lo, free_hi = foot, gtop - gh - 6
            vh = min(0.85 * inch, free_hi - free_lo - 6)
            if vh >= 0.5 * inch:
                draw_ill(c, VIGNETTES[p["num"] % len(VIGNETTES)], 0, free_lo + (free_hi - free_lo - vh) / 2, TW, vh)
            yb = 6; c.setStrokeColor(FROST); c.setLineWidth(0.5); c.line(0, yb + 16, TW, yb + 16)
            c.setFont("PlayfairSC", 8.5); c.setFillColor(MID)
            c.drawString(0, yb, "Started"); c.line(40, yb - 1, 120, yb - 1)
            c.drawString(146, yb, "Finished"); c.line(190, yb - 1, 250, yb - 1)
            c.drawRightString(TW - 22, yb, f"{len(p['pearls'])} lanterns"); lantern_icon(c, TW - 9, yb + 3, 14)


class SolutionBlock(Flowable):
    def __init__(s, p, w, h, cell): s.p = p; s.width = w; s.height = h; s.cell = cell
    def wrap(s, aw, ah): return s.width, s.height
    def draw(s):
        c = s.canv; p = s.p; cs = s.cell
        gw, gh = grid_size(p, cs)
        c.setFont("PlayfairSC-B", 10); c.setFillColor(DARK); c.drawString(0, s.height - 10, f"No. {p['num']}")
        draw_walk(c, (s.width - gw) / 2, s.height - 14, cs, p, show=True)



# partway picture: after step 3 (the three black lanterns and their legs)
EX_PART = {("h", 0, 0), ("h", 0, 1), ("v", 0, 0), ("v", 1, 0),          # step 1: top-left black
           ("h", 4, 3), ("h", 4, 2), ("v", 3, 4), ("v", 2, 4),          # step 2: bottom-right black
           ("v", 1, 3), ("v", 2, 3), ("h", 1, 2), ("h", 1, 1)}          # step 3: the middle black
assert all((EX["sol"]["h"] if k == "h" else EX["sol"]["v"])[r][c] == 1 for k, r, c in EX_PART)


class Example(Flowable):
    def __init__(s, panels, cell, cap):
        s.panels = panels; s.cell = cell; s.cap = cap; s.width = TW
        s.height = grid_size(EX, cell)[1] + 20
    def wrap(s, aw, ah): return TW, s.height
    def draw(s):
        c = s.canv; cs = s.cell; k = len(s.panels)
        gw, gh = grid_size(EX, cs)
        gap = (TW - k * gw - 24) / max(k - 1, 1); x = 12
        for i, part in enumerate(s.panels):
            c.setStrokeColor(FROST); c.setLineWidth(0.5); c.roundRect(x - 6, 13, gw + 12, gh + 6, 4, stroke=1, fill=0)
            if part == "all": draw_walk(c, x, s.height - 3, cs, EX, show=True)
            else: draw_walk(c, x, s.height - 3, cs, EX, part=part)
            c.setFont("Crimson-I", 9); c.setFillColor(MID); c.drawCentredString(x + gw / 2, 2, s.cap[i])
            x += gw + gap


class RuleArt(Flowable):
    """Three small pictures: the white lantern rule, the black lantern rule, and one closed walk."""
    def __init__(s): s.width = TW; s.height = 1.0 * inch
    def wrap(s, aw, ah): return TW, s.height
    def draw(s):
        c = s.canv; st = 0.19 * inch
        def mini(cx, cols, rows, path, pearls, cap, closed=False):
            x0 = cx - cols * st / 2; ytop = s.height - 4
            P = lambda cc, r: (x0 + (cc + 0.5) * st, ytop - (r + 0.5) * st)
            c.saveState(); c.setStrokeColor(FROST); c.setLineWidth(0.4)
            for i in range(1, cols): c.line(x0 + i * st, ytop, x0 + i * st, ytop - rows * st)
            for j in range(1, rows): c.line(x0, ytop - j * st, x0 + cols * st, ytop - j * st)
            c.setStrokeColor(INK); c.setLineWidth(0.9); c.rect(x0, ytop - rows * st, cols * st, rows * st, stroke=1, fill=0)
            c.setLineWidth(2.0); c.setLineCap(1); c.setLineJoin(1)
            pts = [P(*q) for q in path]
            if closed: pts.append(pts[0])
            pp = c.beginPath(); pp.moveTo(*pts[0])
            for q in pts[1:]: pp.lineTo(*q)
            c.drawPath(pp, stroke=1, fill=0)
            for cc, r, k in pearls:
                x, y = P(cc, r); c.setLineWidth(0.9); c.setFillColor(INK if k == "b" else colors.white); c.circle(x, y, st * 0.3, stroke=1, fill=1)
            c.setFont("Crimson-I", 9); c.setFillColor(MID); c.drawCentredString(cx, 2, cap)
            c.restoreState()
        cols = [TW * 0.17, TW * 0.5, TW * 0.83]
        mini(cols[0], 4, 4, [(0, 1), (1, 1), (2, 1), (2, 3)], [(1, 1, "w")], "white: straight, turn next door")
        mini(cols[1], 4, 4, [(3, 0), (1, 0), (1, 3)], [(1, 0, "b")], "black: turn, then straight on")
        mini(cols[2], 4, 4, [(0, 0), (3, 0), (3, 3), (1, 3), (1, 2), (0, 2)], [(0, 0, "b"), (2, 0, "w"), (3, 3, "b"), (0, 1, "w")],
             "one closed walk", closed=True)

ILL = os.path.join(HERE, "..", "illustrations")
VIGNETTES = ["v_lantern", "v_poles", "v_lamppost", "v_mug", "v_string", "v_sled"]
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


EX_PANELS = [set(), EX_PART, "all"]
EX_STEPS = [
    "Start with the <b>black lantern</b> in the top-left corner. The walk must turn on it, and the only turn that stays on the grid is right and down. Both legs run straight on through the next square, so draw two steps along the top row and two steps down the first column.",
    "The <b>black lantern</b> in the bottom-right corner works the same way: two steps left along the bottom row and two steps up the last column.",
    "The <b>black lantern</b> in row two, column four cannot turn up or to the right: a leg that way needs two squares and would run off the edge. So it turns left and down, two steps each way. (This is the middle picture.)",
    "Look at row four, column four. The walk arrives from above and must leave again. The squares below and to the right are already full, so it goes left, straight through both <b>white lanterns</b> to column one. Each white lantern has its turn next door, in column four or column one.",
    "Now every loose end has only one way to go. The bottom row carries on left to column one and climbs to row four. The first column turns right in row three and climbs into row two to meet the left leg of the middle black lantern.",
    "The last loose end, in the top row, runs along to the top-right corner and down the last column to meet the walk coming up. The walk is one closed loop through all five lanterns, and only the middle square is left out.",
]

def build(recto_fix):
    S = []
    def recto(tag):
        S.append(PageBreak())
        if tag in recto_fix: S.extend([Kind("blank"), PageBreak()])
        S.append(Kind(mark=tag))
    S += [Kind("title"), Spacer(1, 2.2 * inch),
          Paragraph("Lantern Walks<br/>of Frostwood", ParagraphStyle("ht", fontName="PlayfairSC-B", fontSize=26, leading=30, alignment=TA_CENTER, textColor=DARK)),
          Spacer(1, 10), Flake(), Spacer(1, 0.5 * inch), Art("v_poles", TW, 0.85 * inch),
          PageBreak(), Kind("title"), Spacer(1, 0.05 * inch), Art("frontispiece", TW, 7.0 * inch), Spacer(1, 6),
          Paragraph("The lodge hall on a snowy evening, lanterns lit for the walk", ParagraphStyle("fc", parent=small, fontSize=10)),
          PageBreak()]
    S += [Kind("title"), Spacer(1, 0.5 * inch),
          Paragraph("A Winter Lantern Puzzle Book", ParagraphStyle("t0", parent=kick, fontSize=11, textColor=MID)),
          Spacer(1, 10),
          Paragraph("Lantern Walks<br/>of Frostwood", ParagraphStyle("tt", fontName="PlayfairSC-B", fontSize=38, leading=42, alignment=TA_CENTER, textColor=DARK)),
          Spacer(1, 14),
          Paragraph(f"{NP} Masyu logic puzzles<br/>from the village lanes to the mountain path", ParagraphStyle("t2", parent=small, fontSize=13, leading=17)),
          Spacer(1, 0.4 * inch), Art("title", TW, 2.6 * inch), Spacer(1, 0.4 * inch),
          Paragraph("A Frostwood Puzzle Book", ParagraphStyle("t3", parent=kick, fontSize=10, textColor=DARK)),
          Paragraph("Blake La Pierre", ParagraphStyle("t4", parent=small, fontSize=11))]
    S += [PageBreak(), Kind("nofolio"), Spacer(1, 3.6 * inch)]
    cs = ParagraphStyle("cp", parent=body0, fontSize=9, leading=12, alignment=TA_LEFT)
    for t in [f"<i>Lantern Walks of Frostwood: {NP} Masyu Logic Puzzles</i>",
              "Copyright © 2026 Blake La Pierre. All rights reserved.",
              "No part of this book may be reproduced in any form without written permission from the author, except for brief quotations in reviews. Readers are welcome to photocopy puzzle pages for their own personal use while solving.",
              "Frostwood, its village, lodge, railway and mountain path are imaginary. Any resemblance to real places is coincidental.",
              "First edition, 2026. Hardcover.",
              "Set in Crimson Text, Playfair Display SC and IBM Plex Sans Condensed, used under the SIL Open Font License."]:
        S += [Paragraph(t, cs), Spacer(1, 6)]
    recto("contents")
    S += [Kind(section="Contents"), Spacer(1, 0.3 * inch)] + heading("Lantern Walks of Frostwood", "Contents")
    S.append(("TOC",))
    S += [Spacer(1, 0.35 * inch),
          Paragraph("On the long winter evenings Frostwood goes out walking by lantern light. Glowing paper lanterns and old iron lamps are set out along the village lanes, around the lodge grounds, beside the railway and up the mountain path, and every walk is one closed loop that visits each of them. "
                    f"The keepers mark their routes on squared maps, but the snow has hidden the paths: only the lanterns are left on {NP} maps. "
                    "Every puzzle has exactly one solution, and every one can be solved by logic alone.",
                    ParagraphStyle("in", parent=small, fontSize=10.5, leading=14))]
    recto("howto")
    S += [Kind(section="How to Play"), Spacer(1, 0.05 * inch)] + heading("Before You Set Out", "How to Play")[:-1] + [Spacer(1, 2)]
    hb = ParagraphStyle("hb", parent=bullet, fontSize=10.3, leading=13.2, spaceAfter=2.2)
    S += [Paragraph("Each puzzle is a square map with lanterns on some of its squares. Draw <b>one closed walk</b> through the centres of the squares, moving up, down, left and right, so that:",
                    ParagraphStyle("hb0", parent=body0, fontSize=10.6, leading=13.8)), Spacer(1, 2)]
    for t in ["The walk is a single loop. It never crosses or touches itself, and it does not have to visit every square.",
              "It passes through <b>every lantern</b>.",
              "On a <b>white lantern</b> (a glowing paper lantern) the walk goes <b>straight</b> through, and it <b>turns</b> on at least one of the two squares just before or just after it.",
              "On a <b>black lantern</b> (an iron lamp) the walk <b>turns</b>, and on both sides it goes <b>straight</b> through the next square.",
              "This puzzle is also known as <i>Masyu</i> or <i>Pearls</i>. Every map has exactly one answer."]:
        S.append(Paragraph(FL + t, hb))
    S += [Spacer(1, 3), RuleArt(), Spacer(1, 5),
          Paragraph("<b>Useful Tricks</b>", ParagraphStyle("x", parent=body0, alignment=TA_CENTER, textColor=DARK)), Spacer(1, 2)]
    for t in ["<b>Edges first.</b> A black lantern needs two squares in each direction it leaves, so one next to an edge (or one square in) must turn away from it. A white lantern on an edge must run along the edge.",
              "<b>Squares fill up.</b> A square with two walk lines is full; mark its other sides with a small cross. A square with one line and only one way out must take it.",
              "<b>Neighbours.</b> Two black lanterns side by side must point away from each other; three white lanterns in a row cannot all run along the row.",
              "<b>No small loops.</b> From Part Two on, never join the two ends of one path if that closes a loop that leaves lanterns or other path pieces outside.",
              "<b>What if?</b> In Parts Three and Four, pencil in one step and follow it until a square or a lantern breaks the rules, then rub it out: the other choice is right."]:
        S.append(Paragraph(FL + t, hb))
    S += [PageBreak(), Kind(section="How to Play"), Spacer(1, 0.05 * inch)] + heading("Let’s Walk One Map", "A Worked Example")
    S.append(Example(EX_PANELS, 0.26 * inch, ["The puzzle", "After step 3", "Solved"]))
    S.append(Spacer(1, 8))
    S.append(Paragraph(f"This little 5×5 map has {EX['nclues']} lanterns: three black and two white. Rows are counted from the top and columns from the left. Work in pencil.",
                       ParagraphStyle("exi", parent=body0, fontSize=10.4, leading=13.4, spaceAfter=3)))
    ex = ParagraphStyle("exs", parent=bullet, fontSize=10.1, leading=12.9, spaceAfter=2.2)
    for i, t in enumerate(EX_STEPS, 1):
        S.append(Paragraph(f"<font name='PlayfairSC-B' color='#2b2b2b'>{i}.</font>&nbsp;&nbsp;" + t, ex))
    S.append(Spacer(1, 4))
    S.append(Paragraph("Solutions are at the back of the book.", ParagraphStyle("sm2", parent=small, fontSize=9.5)))
    for band in BANDS:
        part, place, k, blurb = PARTS[band]; ps = D[band]
        recto(band)
        S += [Kind("opener"), Kind(section=f"{part} · {place}"), Spacer(1, 0.9 * inch)] + heading(f"{part} · {band} · {ps[0]['n']}×{ps[0]['n']}", place)
        S += [Paragraph(f"Puzzles {ps[0]['num']} to {ps[-1]['num']}", ParagraphStyle("pn", parent=small, fontSize=11)), Spacer(1, 14),
              Paragraph(blurb, ParagraphStyle("bl", parent=small, fontSize=11, leading=15)), Spacer(1, 0.4 * inch),
              Art("opener-" + band.lower(), TW, 2.4 * inch)]
        S.append(PageBreak())
        if band in ("Easy", "Medium", "Hard"):
            for i in range(0, len(ps), 2):
                S += [PuzzleBlock(ps[i], TH / 2 - 1)]
                if i + 1 < len(ps): S.append(PuzzleBlock(ps[i + 1], TH / 2 - 1))
                S.append(PageBreak())
        else:
            for p in ps: S += [PuzzleBlock(p, TH - 2), PageBreak()]
        S.pop()
    recto("solutions")
    S += [Kind("opener"), Kind(section="Solutions"), Spacer(1, 2.4 * inch)] + heading("The Keepers’ Maps", "Solutions")
    S.append(Paragraph("Each solution shows the whole walk drawn through every lantern.", small))
    for group, (cols, rows) in ((("Easy", "Medium", "Hard"), (3, 4)), (("Expert",), (2, 3))):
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
                        q = ps[j]; cell = min((bw - 10) / (q["n"] + 2 * MARGIN), (bh - 20) / (q["n"] + 2 * MARGIN))
                        row.append(SolutionBlock(q, bw - 6, bh - 4, cell))
                    else: row.append("")
                grid.append(row)
            t = Table(grid, colWidths=[bw] * cols, rowHeights=[bh] * rows)
            t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Crimson", 10), ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                                   ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            S.append(t)
    recto("about")
    S += [Kind("nofolio"), Spacer(1, 0.1 * inch)] + heading("Thank You for Puzzling", "Lantern Walks of Frostwood")
    S.append(Paragraph("If you enjoyed the lantern walks of Frostwood, a short review helps other puzzlers find the book. "
                       "The lantern keepers read every one by the lodge fire, with a mug of cocoa and their boots drying on the hearth.",
                       ParagraphStyle("ty", parent=body0, alignment=TA_CENTER)))
    S += [Spacer(1, 0.2 * inch), Flake(), Spacer(1, 4),
          Paragraph("Also by Blake La Pierre", ParagraphStyle("ab", parent=kick, fontSize=11, textColor=DARK)),
          Paragraph("A Frostwood Puzzle Book", ParagraphStyle("ab0", parent=small, fontSize=9.5)), Spacer(1, 3)]
    for t, d in [("The Thief Stayed the Night", "A snowbound hotel mystery puzzle book."),
                 ("Frostwood Express", "200 Train Tracks logic puzzles."),
                 ("Stars over Frostwood", "180 Star Battle logic puzzles."),
                 ("Tents in Frostwood", "180 Tents and Trees logic puzzles."),
                 ("Riddles by the Frostwood Fire", "140 riddles and text logic puzzles for Kindle."),
                 ("The Frostwood Sketchbook", "140 nonogram picture puzzles."),
                 ("Bridges of Frostwood", "180 Hashi bridges logic puzzles."),
                 ("Fences of Frostwood", "100 Slitherlink logic puzzles."),
                 ("The Lockboxes of Frostwood", "120 crack-the-code puzzles for Kindle."),
                 ("Snow Paths of Frostwood", "160 Nurikabe logic puzzles."),
                 ("Chimneys of Frostwood", "100 Skyscrapers logic puzzles."),
                 ("The Fibbers of Frostwood", "120 truth-teller and fibber puzzles for Kindle."),
                 ("The Icicles of Frostwood", "160 Futoshiki logic puzzles."),
                 ("Side by Side in Frostwood", "120 line-up logic puzzles for Kindle."),
                 ("The Quilts of Frostwood", "100 Shikaku logic puzzles."),
                 ("Frosted Windows of Frostwood", "160 Hitori logic puzzles."),
                 ("The Scales of Frostwood", "120 balance scale puzzles for Kindle.")]:
        S += [Paragraph(f"<i>{t}</i> · <font size='8.5' color='#555555'>{d}</font>", ParagraphStyle("ab2", parent=body0, alignment=TA_CENTER, fontSize=10.5, leading=13.2))]
    S += [Spacer(1, 0.02 * inch), Art("thanks", TW, 0.85 * inch)]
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
    doc = Doc(out, pagesize=(W, H), initialFontName="Crimson", title=f"Lantern Walks of Frostwood: {NP} Masyu Logic Puzzles", author="Blake La Pierre",
              subject="Masyu (Pearls) loop logic puzzle book", pageTemplates=[PageTemplate("normal", [fr], onPageEnd=page_end)])
    doc.pkind = {}; doc.marks = {}; doc.section = ""
    doc.build(S)
    return doc.marks, doc.page


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "frostwood-19-lantern-walks-of-frostwood-interior.pdf")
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
    json.dump(dict(pages=pages, marks=marks), open(os.path.join(HERE, "..", "build-info.json"), "w"))