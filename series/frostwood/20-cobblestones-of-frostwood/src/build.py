"""Builds the 6x9 interior PDF of Cobblestones of Frostwood (Suguru; grayscale, no bleed, mirrored margins, embedded fonts).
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
assert EX["n"] == 5 and EX["reg"] == [[4, 4, 4, 0, 0], [3, 3, 2, 0, 5], [3, 2, 2, 0, 5], [3, 2, 2, 5, 5], [3, 1, 1, 1, 5]], EX["reg"]
assert EX["given"] == [[2, 0, 1, 0, 0], [0, 5, 0, 0, 5], [0, 0, 0, 0, 0], [0, 0, 4, 0, 4], [0, 0, 1, 0, 0]], EX["given"]
assert EX["sol"] == [[2, 3, 1, 3, 2], [4, 5, 2, 4, 5], [2, 1, 3, 1, 3], [3, 5, 4, 2, 4], [1, 2, 1, 3, 1]], EX["sol"]

W, H = 6 * inch, 9 * inch
INNER, OUTER, TOP, BOT = 0.75 * inch, 0.55 * inch, 0.7 * inch, 0.75 * inch
DARK = colors.Color(0.17, 0.17, 0.17); MID = colors.Color(0.45, 0.45, 0.45); FROST = colors.Color(0.62, 0.62, 0.62)
INK = colors.Color(0.1, 0.1, 0.1); GRIDC = colors.Color(0.62, 0.62, 0.62); PENCIL = colors.Color(0.38, 0.38, 0.38)
PATCH = colors.Color(0.955, 0.955, 0.955)
TITLE = "Cobblestones of Frostwood"
TW = W - INNER - OUTER; TH = H - TOP - BOT

PARTS = {
 "Easy": ("Part One", "The Village Lanes", 1,
          "Six-by-six patches of cobblestones from the lanes of the village. The basic rules, and a look at which stones touch which, are all you need."),
 "Medium": ("Part Two", "The Lodge Courtyard", 2,
            "Seven-by-seven patches from the courtyard in front of the lodge. Here and there the plain rules run out, and you have to follow where a number can and cannot go inside its patch."),
 "Hard": ("Part Three", "The Station Yard", 3,
          "Eight-by-eight patches from the cobbled yard beside the Frostwood Express, each needing several careful steps of following the numbers around their patches."),
 "Expert": ("Part Four", "The Mountain Path", 4,
            "Nine-by-nine patches from the old cobbled path up the mountain, the largest in the book. Take your time, use a pencil, and keep a soft eraser close."),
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


def cobble_icon(c, x, y, s):
    """A tiny patch of three cobblestones numbered 1, 2, 3, centred on (x, y)."""
    b = s * 0.34; c.saveState()
    cells = [(0, 0, "1"), (1, 0, "2"), (1, 1, "3")]
    x0 = x - b; y1 = y + b
    c.setFillColor(PATCH)
    for (cc, r, _) in cells: c.rect(x0 + cc * b, y1 - (r + 1) * b, b, b, stroke=0, fill=1)
    c.setStrokeColor(INK); c.setLineWidth(0.9)
    c.rect(x0, y1 - b, b, b, stroke=1, fill=0); c.rect(x0 + b, y1 - 2 * b, b, 2 * b, stroke=1, fill=0)
    c.setFillColor(INK); c.setFont("Plex-M", b * 0.62)
    for (cc, r, t) in cells: c.drawCentredString(x0 + cc * b + b / 2, y1 - r * b - b / 2 - b * 0.22, t)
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


def gsize(n, b): return n * b


def draw_grid(c, x0, ytop, b, p, sol=False, extra=None, fs=None, lw=None, shade=True):
    """Suguru grid. (x0, ytop) = top-left corner, b = square size.
    sol=True draws the full solution (givens in black, the numbers you fill in, in gray).
    extra = dict (r, c) -> digit drawn in gray on a puzzle (steps of the worked example)."""
    n = p["n"]; reg = p["reg"]; extra = extra or {}
    c.saveState()
    fs = fs or b * 0.56
    if shade:
        # very light tint on alternate patches so the thick outlines are easy to follow
        ids = sorted({reg[r][cc] for r in range(n) for cc in range(n)})
        tint = {rid: (i % 2 == 1) for i, rid in enumerate(ids)}
        c.setFillColor(PATCH)
        for r in range(n):
            for cc in range(n):
                if tint[reg[r][cc]]: c.rect(x0 + cc * b, ytop - (r + 1) * b, b, b, stroke=0, fill=1)
    # thin lines between cells of the same patch
    c.setStrokeColor(GRIDC); c.setLineWidth(max(0.3, min(0.6, b * 0.02)))
    for r in range(n):
        for cc in range(n):
            x = x0 + cc * b; y = ytop - (r + 1) * b
            if cc + 1 < n and reg[r][cc] == reg[r][cc + 1]: c.line(x + b, y, x + b, y + b)
            if r + 1 < n and reg[r][cc] == reg[r + 1][cc]: c.line(x, y, x + b, y)
    # thick patch borders
    c.setStrokeColor(INK); c.setLineWidth(lw or max(1.0, min(2.0, b * 0.06))); c.setLineCap(0)
    for r in range(n):
        for cc in range(n):
            x = x0 + cc * b; y = ytop - (r + 1) * b
            if cc + 1 == n or reg[r][cc] != reg[r][cc + 1]: c.line(x + b, y, x + b, y + b)
            if r + 1 == n or reg[r][cc] != reg[r + 1][cc]: c.line(x, y, x + b, y)
            if cc == 0: c.line(x, y, x, y + b)
            if r == 0: c.line(x, y + b, x + b, y + b)
    for r in range(n):
        for cc in range(n):
            g = p["given"][r][cc]
            if sol:
                t = str(p["sol"][r][cc]); c.setFillColor(INK if g else PENCIL); c.setFont("Plex-M" if g else "Plex", fs)
            elif g:
                t = str(g); c.setFillColor(INK); c.setFont("Plex-M", fs)
            elif (r, cc) in extra:
                t = str(extra[(r, cc)]); c.setFillColor(PENCIL); c.setFont("Plex", fs)
            else:
                continue
            c.drawCentredString(x0 + cc * b + b / 2, ytop - r * b - b / 2 - fs * 0.35, t)
    c.restoreState()


def rating(c, x, y, k, r=4.2, gap=11):
    for i in range(4):
        snowflake(c, x - (3 - i) * gap, y, r, DARK if i < k else colors.Color(.78, .78, .78), lw=0.12)


STEP = {"Easy": 0.40 * inch, "Medium": 0.36 * inch, "Hard": 0.50 * inch, "Expert": 0.48 * inch}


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
            c.drawRightString(TW - 26, yb, "Patches of stones"); cobble_icon(c, TW - 10, yb + 3, 18)


class SolutionBlock(Flowable):
    def __init__(s, p, w, h, cell): s.p = p; s.width = w; s.height = h; s.cell = cell
    def wrap(s, aw, ah): return s.width, s.height
    def draw(s):
        c = s.canv; p = s.p; cs = s.cell
        gw = gsize(p["n"], cs)
        c.setFont("PlayfairSC-B", 10); c.setFillColor(DARK); c.drawString(0, s.height - 10, f"No. {p['num']}")
        draw_grid(c, (s.width - gw) / 2, s.height - 15, cs, p, sol=True, fs=max(5.0, cs * 0.56), lw=0.8)


def rc(cells): return {(r - 1, c - 1): v for (r, c, v) in cells}
# worked example, 1-based rows/columns: the gray numbers filled in so far
EX_STEP2 = rc([(1, 2, 3), (2, 3, 2)])
EX_STEP4 = rc([(1, 2, 3), (2, 3, 2), (1, 5, 2), (4, 2, 5)])


class Example(Flowable):
    def __init__(s, panels, cell, cap):
        s.panels = panels; s.cell = cell; s.cap = cap; s.width = TW
        s.height = gsize(EX["n"], cell) + 20
    def wrap(s, aw, ah): return TW, s.height
    def draw(s):
        c = s.canv; cs = s.cell; k = len(s.panels)
        gw = gsize(EX["n"], cs)
        gap = (TW - k * gw - 16) / max(k - 1, 1); x = 8
        for i, pnl in enumerate(s.panels):
            if pnl == "sol": draw_grid(c, x, s.height - 4, cs, EX, sol=True)
            else: draw_grid(c, x, s.height - 4, cs, EX, extra=pnl)
            c.setFont("Crimson-I", 9); c.setFillColor(MID); c.drawCentredString(x + gw / 2, 2, s.cap[i])
            x += gw + gap


class RuleArt(Flowable):
    """Three tiny grids: a finished patch layout (yes), a number twice in one patch (no), equal numbers touching at a corner (no)."""
    def __init__(s): s.width = TW; s.height = 1.0 * inch
    def wrap(s, aw, ah): return TW, s.height
    def draw(s):
        c = s.canv; b = 0.22 * inch
        def cross(x, y):
            c.setStrokeColor(INK); c.setLineWidth(1.6); d = 4.2
            c.line(x - d, y - d, x + d, y + d); c.line(x - d, y + d, x + d, y - d)
        R = [[0, 0, 1], [2, 2, 1], [2, 3, 3]]
        ok = dict(n=3, reg=R, given=[[1, 2, 1], [1, 3, 2], [2, 1, 2]], sol=[[1, 2, 1], [1, 3, 2], [2, 1, 2]])
        dup = dict(n=3, reg=R, given=[[1, 2, 1], [1, 2, 2], [2, 1, 2]], sol=None)
        tch = dict(n=3, reg=R, given=[[1, 2, 1], [3, 1, 2], [2, 1, 2]], sol=None)
        grids = [(ok, "Every patch filled: yes"), (dup, "A 2 twice in one patch: no"), (tch, "Two 1s touching at a corner: no")]
        cols = [TW * 0.17, TW * 0.5, TW * 0.83]; gw = gsize(3, b)
        ytop = s.height - 2
        for (p, cap), cx in zip(grids, cols):
            draw_grid(c, cx - gw / 2, ytop, b, p, fs=b * 0.58, lw=1.1)
            c.setFont("Crimson-I", 9); c.setFillColor(MID); c.drawCentredString(cx, 2, cap)
        cross(cols[1] + gw / 2 + 9, ytop - b)              # beside the repeated 2
        cross(cols[2] + gw / 2 + 9, ytop - b)              # beside the touching 1s


ILL = os.path.join(HERE, "..", "illustrations")
VIGNETTES = ["v_cobbles", "v_pile", "v_lamppost", "v_mug", "v_lane"]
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
    "The top-left patch has three stones and already shows a <b>2</b> and a <b>1</b>, so its empty stone, row 1, column 2, is <b>3</b>.",
    "Row 2, column 3 is in the middle five-stone patch, which already holds a <b>4</b>, so it is not 4. It touches the <b>3</b> just placed, the <b>1</b> above it and the <b>5</b> on its left, so it is not 3, 1 or 5 either. Only <b>2</b> is left.",
    "The four-stone patch in the top-right corner needs a 2. Three of its stones touch the <b>2</b> at row 2, column 3: row 1, column 4 and row 3, column 4 at the corners, and row 2, column 4 side by side. So the 2 of this patch goes on its only other stone, row 1, column 5.",
    "The five-stone patch in the middle needs a 5. The <b>5</b> at row 2, column 2 touches two of its empty stones, row 3, column 2 and row 3, column 3, and the new <b>2</b> at row 2, column 3 rules nothing out for 5. That leaves row 4, column 2, which is <b>5</b>.",
    "The top-right patch still needs 1, 3 and 4. Its top-left stone, row 1, column 4, touches the <b>1</b> at row 1, column 3, so it is not 1, and the 1 goes on row 3, column 4. In the middle patch, row 3, column 2 is the only stone left that can hold 1, because row 3, column 3 touches that new 1. Then row 3, column 3 takes the last number of its patch, <b>3</b>.",
    "The bottom-right patch holds five stones, with a 5, a 4 and now a 1, so it needs 2 and 3. Its bottom stone, row 5, column 5, touches the <b>2</b> at row 4, column 3, so it is <b>1</b> (the only number that patch still lacks besides 2 and 3, and 1 is missing). Then row 3, column 5 is <b>3</b>, the only stone of that patch that can take it.",
    "Row 2, column 1 can only be <b>4</b>: its patch already has the 5, and it touches the 2, the 3 and the 1. Row 2, column 4 is <b>4</b> for the same kind of reason, and row 4, column 4 is <b>2</b>, which makes row 5, column 4 a <b>3</b>. Row 1, column 4 is the last stone of its patch, so it is <b>3</b>.",
    "The five-stone patch on the left still needs 1, 2 and 3. Row 5, column 1 touches the 2 at row 5, column 2? No: nothing is there yet. Instead, row 5, column 1 cannot be 3? Let us finish carefully. Row 4, column 1 touches the <b>5</b> at row 4, column 2 and the <b>4</b> at row 2, column 1, and its patch has no 4 or 5 to place anyway. The stones left in that patch are rows 3, 4 and 5 of column 1, needing 1, 2 and 3. Row 5, column 1 touches nothing yet placed that removes 1; but row 3, column 1 touches the <b>1</b> at row 3, column 2, and row 4, column 1 touches it too (at the corner). So the 1 of this patch goes on row 5, column 1. Row 5, column 2 is then the last stone of the three-stone patch at the bottom, which holds a 1 and needs 2 and 3, and it touches the 1 just placed, so it is <b>2</b>. Row 4, column 1 is <b>3</b>, and row 3, column 1 is the last stone, <b>2</b>.",
    "Check: every patch holds each number from 1 up to its size exactly once, and no two stones that touch, side by side or corner to corner, share a number.",
]

EX_STEPS = [
    "The top-left patch has three stones and already shows a <b>2</b> and a <b>1</b>, so its empty stone, row 1, column 2, is <b>3</b>.",
    "Row 2, column 3 is in the middle five-stone patch, which already holds a <b>4</b>, so it is not 4. It touches the <b>3</b> just placed, the <b>1</b> above it and the <b>5</b> on its left, so it is not 3, 1 or 5 either. Only <b>2</b> is left.",
    "The four-stone patch in the top-right corner needs a 2. Three of its stones touch the <b>2</b> at row 2, column 3: row 1, column 4 and row 3, column 4 at the corners, and row 2, column 4 side by side. So the 2 of this patch goes on its only other stone, row 1, column 5.",
    "The middle patch needs a 5. The <b>5</b> at row 2, column 2 touches its empty stones in row 3, so the 5 goes on its last empty stone, row 4, column 2.",
    "The top-right patch still needs 1, 3 and 4. Its stones at row 1, column 4 and row 2, column 4 both touch the <b>1</b> at row 1, column 3, so the 1 of this patch goes on row 3, column 4.",
    "In the middle patch, the 1 goes on row 3, column 2, because the other empty stone, row 3, column 3, touches that new 1. Row 3, column 3 is then the last stone of its patch, <b>3</b>.",
    "The five-stone patch on the right still needs 1, 2 and 3. Its stones at row 3, column 5 and row 4, column 4 both touch the <b>1</b> at row 3, column 4, so its 1 goes on row 5, column 5. Row 4, column 4 also touches the <b>3</b> at row 3, column 3, so the 3 of this patch goes on row 3, column 5.",
    "Row 2, column 1 touches the <b>2</b>, the <b>3</b> and the <b>1</b>, and its patch already has a 5, so it is <b>4</b>. Row 2, column 4 touches a 1, two 2s and a 3, so it is <b>4</b> as well. Row 4, column 4 is then the last stone of its patch, <b>2</b>, and row 5, column 4 touches that 2, so it is <b>3</b>. Row 1, column 4 is the last stone of the top-right patch, <b>3</b>.",
    "The left-hand patch still needs 1, 2 and 3, on rows 3, 4 and 5 of column 1. Rows 3 and 4 both touch the <b>1</b> at row 3, column 2, so the 1 goes on row 5, column 1. Row 5, column 2 is the last stone of the bottom patch, so it is <b>2</b>. Row 4, column 1 touches that 2 and the 5 beside it, so it is <b>3</b>, and row 3, column 1 is the last stone, <b>2</b>.",
    "Check: every patch holds each number from 1 up to its size exactly once, and no two stones that touch, side by side or corner to corner, share a number.",
]


def build(recto_fix):
    S = []
    def recto(tag):
        S.append(PageBreak())
        if tag in recto_fix: S.extend([Kind("blank"), PageBreak()])
        S.append(Kind(mark=tag))
    S += [Kind("title"), Spacer(1, 2.2 * inch),
          Paragraph("Cobblestones<br/>of Frostwood", ParagraphStyle("ht", fontName="PlayfairSC-B", fontSize=26, leading=30, alignment=TA_CENTER, textColor=DARK)),
          Spacer(1, 10), Flake(), Spacer(1, 0.5 * inch), Art("v_lane", TW, 0.85 * inch),
          PageBreak(), Kind("title"), Spacer(1, 0.05 * inch), Art("frontispiece", TW, 7.0 * inch), Spacer(1, 6),
          Paragraph("The cobbled lane through the village on a snowy evening", ParagraphStyle("fc", parent=small, fontSize=10)),
          PageBreak()]
    S += [Kind("title"), Spacer(1, 0.5 * inch),
          Paragraph("A Cobblestone Number Puzzle Book", ParagraphStyle("t0", parent=kick, fontSize=11, textColor=MID)),
          Spacer(1, 10),
          Paragraph("Cobblestones<br/>of Frostwood", ParagraphStyle("tt", fontName="PlayfairSC-B", fontSize=38, leading=42, alignment=TA_CENTER, textColor=DARK)),
          Spacer(1, 14),
          Paragraph(f"{NP} Suguru logic puzzles<br/>from the village lanes to the mountain path", ParagraphStyle("t2", parent=small, fontSize=13, leading=17)),
          Spacer(1, 0.4 * inch), Art("title", TW, 2.6 * inch), Spacer(1, 0.4 * inch),
          Paragraph("A Frostwood Puzzle Book", ParagraphStyle("t3", parent=kick, fontSize=10, textColor=DARK)),
          Paragraph("Blake La Pierre", ParagraphStyle("t4", parent=small, fontSize=11))]
    S += [PageBreak(), Kind("nofolio"), Spacer(1, 3.6 * inch)]
    cs = ParagraphStyle("cp", parent=body0, fontSize=9, leading=12, alignment=TA_LEFT)
    for t in [f"<i>Cobblestones of Frostwood: {NP} Suguru Logic Puzzles</i>",
              "Copyright © 2026 Blake La Pierre. All rights reserved.",
              "No part of this book may be reproduced in any form without written permission from the author, except for brief quotations in reviews. Readers are welcome to photocopy puzzle pages for their own personal use while solving.",
              "Frostwood, its lodge, village, railway and mountain paths are imaginary. Any resemblance to real places is coincidental.",
              "First edition, 2026",
              "Set in Crimson Text, Playfair Display SC and IBM Plex Sans Condensed, used under the SIL Open Font License."]:
        S += [Paragraph(t, cs), Spacer(1, 6)]
    recto("contents")
    S += [Kind(section="Contents"), Spacer(1, 0.3 * inch)] + heading("Cobblestones of Frostwood", "Contents")
    S.append(("TOC",))
    S += [Spacer(1, 0.35 * inch),
          Paragraph("All winter long the village pavers of Frostwood are at work, laying rounded cobblestones in neat patches: along the village lanes, across the lodge courtyard, "
                    "in the station yard beside the Frostwood Express and up the old mountain path. "
                    "Every puzzle in this book is a square of cobblestones divided into patches by thick outlines. A few stones already carry a number. "
                    "Fill in the rest so that each patch holds the numbers from 1 up to the number of stones in it, and no two stones that touch, even at a corner, share a number. "
                    f"There are {NP} puzzles. Every puzzle has exactly one solution, and every one can be solved by logic alone, with no guessing.",
                    ParagraphStyle("in", parent=small, fontSize=10.5, leading=14))]
    recto("howto")
    S += [Kind(section="How to Play"), Spacer(1, 0.05 * inch)] + heading("Before You Begin", "How to Play")[:-1] + [Spacer(1, 2)]
    hb = ParagraphStyle("hb", parent=bullet, fontSize=10.2, leading=13.0, spaceAfter=2.0)
    S += [Paragraph("Each puzzle is a square of cobblestones. Thick outlines divide the stones into patches of two to five stones, and a few stones already have a number. Fill in every empty stone so that:",
                    ParagraphStyle("hb0", parent=body0, fontSize=10.6, leading=13.8)), Spacer(1, 2)]
    for t in ["<b>Each patch holds 1 up to its size.</b> A patch of two stones holds 1 and 2, a patch of three holds 1, 2 and 3, and so on up to five. No number repeats inside a patch.",
              "<b>Touching stones never share a number.</b> Stones that touch side by side, or only at a corner, must have different numbers.",
              "Stones in different patches may share a number, as long as they do not touch.",
              "These puzzles are also known as <b>Suguru</b>, <b>Tectonic</b> or <b>Number Blocks</b>."]:
        S.append(Paragraph(FL + t, hb))
    S += [Spacer(1, 3), RuleArt(), Spacer(1, 5),
          Paragraph("<b>Useful Tricks</b>", ParagraphStyle("x", parent=body0, alignment=TA_CENTER, textColor=DARK)), Spacer(1, 2)]
    for t in ["<b>Count the patch.</b> A patch with only one empty stone takes the number it is missing.",
              "<b>One choice left.</b> Cross off, in pencil, every number a stone cannot take because it is already in its patch or on a touching stone. If only one number is left, write it in.",
              "<b>Only one home.</b> If a number can go on only one stone of its patch, it goes there.",
              "<b>Two-stone patches</b> hold only 1 and 2, so they are often a good place to start.",
              "<b>Watch the corners.</b> A number rules out the same number on every stone that touches it, including the four stones that touch it only at a corner.",
              "<b>Follow the patch.</b> From Part Two on, it helps to ask where in a patch a number can still go, and to rule out a stone that would leave that number nowhere to go."]:
        S.append(Paragraph(FL + t, hb))
    S += [PageBreak(), Kind(section="How to Play"), Spacer(1, 0.0 * inch)] + heading("Let’s Lay the Stones", "A Worked Example")[:-1] + [Spacer(1, 2)]
    S.append(Example([{}, EX_STEP4, "sol"], 0.21 * inch, ["The puzzle", "After step 4", "Solved"]))
    S.append(Spacer(1, 8))
    S.append(Paragraph("This little 5×5 square is divided into six patches. Rows count from the top and columns from the left. Numbers you fill in are shown in gray.",
                       ParagraphStyle("exi", parent=body0, fontSize=10.3, leading=13.3, spaceAfter=3)))
    ex = ParagraphStyle("exs", parent=bullet, fontSize=9.4, leading=11.5, spaceAfter=1.2)
    for i, t in enumerate(EX_STEPS, 1):
        S.append(Paragraph(f"<font name='PlayfairSC-B' color='#2b2b2b'>{i}.</font>&nbsp;&nbsp;" + t, ex))
    S.append(Spacer(1, 1))
    S.append(Paragraph("Every stone has its number and the square is done. Solutions are at the back of the book.", ParagraphStyle("sm2", parent=small, fontSize=9.5)))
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
    S += [Kind("opener"), Kind(section="Solutions"), Spacer(1, 2.4 * inch)] + heading("The Pavers’ Notebook", "Solutions")
    S.append(Paragraph("Each solution shows the finished square. The numbers printed in the puzzle are in black, and the numbers you fill in are in gray.", small))
    for group, (cols, rows) in ((("Easy", "Medium"), (4, 4)), (("Hard", "Expert"), (3, 4))):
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
                        q = ps[j]; cell = min((bw - 12), (bh - 20)) / q["n"]
                        row.append(SolutionBlock(q, bw - 6, bh - 4, cell))
                    else: row.append("")
                grid.append(row)
            t = Table(grid, colWidths=[bw] * cols, rowHeights=[bh] * rows)
            t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "Crimson", 10), ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
                                   ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            S.append(t)
    recto("about")
    S += [Kind("nofolio"), Spacer(1, 0.05 * inch)] + heading("Thank You for Puzzling", "Cobblestones of Frostwood")
    S.append(Paragraph("If you enjoyed laying the cobblestones of Frostwood, a short review helps other puzzlers find the book. "
                       "Every one is read by the lamplight on the village lane, with a mug of cocoa and snow settling between the stones.",
                       ParagraphStyle("ty", parent=body0, alignment=TA_CENTER, fontSize=10.8, leading=14)))
    S += [Spacer(1, 0.12 * inch), Flake(), Spacer(1, 4),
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
                 ("The Scales of Frostwood", "120 balance scale puzzles for Kindle."),
                 ("Lantern Walks of Frostwood", "100 Masyu logic puzzles.")]:
        S += [Paragraph(f"<i>{t}</i> · <font size='8.5' color='#555555'>{d}</font>", ParagraphStyle("ab2", parent=body0, alignment=TA_CENTER, fontSize=10.5, leading=13.2))]
    S += [Spacer(1, 0.04 * inch), Art("thanks", TW, 0.8 * inch)]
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
    doc = Doc(out, pagesize=(W, H), initialFontName="Crimson", title=f"Cobblestones of Frostwood: {NP} Suguru Logic Puzzles", author="Blake La Pierre",
              subject="Suguru logic puzzle book", pageTemplates=[PageTemplate("normal", [fr], onPageEnd=page_end)])
    doc.pkind = {}; doc.marks = {}; doc.section = ""
    doc.build(S)
    return doc.marks, doc.page


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "../frostwood-20-cobblestones-of-frostwood-interior.pdf"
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
