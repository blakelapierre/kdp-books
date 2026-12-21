"""Builds the 6x9 interior PDF for The Quiet Hour Acrostics (black ink, no bleed, mirrored margins, embedded fonts)
-> ../standalone-16-quiet-hour-acrostics-interior.pdf and ../build-info.json.  Run from src/: python3 build.py
Each puzzle is a two-page spread: clues on the left (even) page, the diagram on the right (odd) page."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.fonts import addMapping
from clues import CLUES

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [
    ("Crimson", "Crimson Text/CrimsonText-Regular.ttf"), ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
    ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"), ("Crimson-BI", "Crimson Text/CrimsonText-BoldItalic.ttf"),
    ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"), ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"),
    ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"), ("Plex-M", "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf"),
]:
    pdfmetrics.registerFont(TTFont(n, G + p))
addMapping("Crimson", 0, 0, "Crimson"); addMapping("Crimson", 0, 1, "Crimson-I")
addMapping("Crimson", 1, 0, "Crimson-B"); addMapping("Crimson", 1, 1, "Crimson-BI")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
ILL = os.path.join(ROOT, "illustrations")
D = json.load(open(os.path.join(ROOT, "data.json")))
PZ = D["puzzles"]; EX = D["example"]
assert len(PZ) == 50
TITLE = "The Quiet Hour Acrostics"
OUTNAME = "standalone-16-quiet-hour-acrostics-interior.pdf"
W, H = 6 * inch, 9 * inch
INNER, OUTER, TOP, BOT = 0.75 * inch, 0.55 * inch, 0.65 * inch, 0.70 * inch
TW = W - INNER - OUTER
TH = H - TOP - BOT
DARK = colors.Color(0.12, 0.12, 0.12)
MID = colors.Color(0.40, 0.40, 0.40)
LIGHT = colors.Color(0.62, 0.62, 0.62)
SHADE = colors.Color(0.15, 0.15, 0.15)
INK = colors.Color(0.05, 0.05, 0.05)
LET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LEVELS = [("Gentle", "gentle", "Shorter passages and friendly clues. A good place to learn the knack."),
          ("Steady", "steady", "A little longer, with a few more clues to untangle."),
          ("Deep", "deep", "The longest passages and the trickiest letter counts. Pour a second cup.")]
VIGS = ["v_cup", "v_book", "v_candle", "v_teapot", "v_cat", "v_pencil"]

body = ParagraphStyle("body", fontName="Crimson", fontSize=11, leading=14.3, textColor=INK, alignment=TA_JUSTIFY)
bodyl = ParagraphStyle("bodyl", parent=body, alignment=TA_LEFT)
cluest = ParagraphStyle("clue", fontName="Crimson", fontSize=10, leading=11.4, textColor=INK, alignment=TA_LEFT)
center = ParagraphStyle("c", parent=body, alignment=TA_CENTER)


def letters(s): return re.sub("[^A-Z]", "", s.upper())


def left_x(p): return INNER if p % 2 == 1 else OUTER


def draw_ill(c, name, x, y, w, h):
    path = os.path.join(ILL, name + ".png")
    iw, ih = ImageReader(path).getSize()
    sc = min(w / iw, h / ih)
    c.drawImage(path, x + (w - iw * sc) / 2, y + (h - ih * sc) / 2, iw * sc, ih * sc)


def para(c, text, style, x, ytop, width):
    p = Paragraph(text, style)
    _, h = p.wrap(width, 10000)
    p.drawOn(c, x, ytop - h)
    return ytop - h


def ornament(c, cx, y, w=1.1 * inch):
    c.setStrokeColor(MID); c.setLineWidth(0.6)
    c.line(cx - w / 2, y, cx - 6, y); c.line(cx + 6, y, cx + w / 2, y)
    c.setFillColor(MID); c.circle(cx, y, 1.8, stroke=0, fill=1)


def layout(P):
    """Diagram cells in reading order: ('L', number, clue letter, letter) or ('B',). Words wrap across rows like a classic acrostic."""
    owner = {}
    for ci, nums in enumerate(P["numbers"]):
        for n in nums: owner[n] = LET[ci]
    txt = letters(P["passage"])
    cells, n = [], 0
    for wi, wd in enumerate(re.findall("[A-Za-z']+", P["passage"])):
        wl = letters(wd)
        if wi: cells.append(("B",))
        for ch in wl:
            n += 1
            assert txt[n - 1] == ch
            cells.append(("L", n, owner[n], ch))
    return cells


def rows_of(cells, cols):
    rows, cur = [], []
    for cl in cells:
        if not cur and cl[0] == "B":
            continue
        cur.append(cl)
        if len(cur) == cols: rows.append(cur); cur = []
    if cur: rows.append(cur)
    return rows


class Book:
    def __init__(s, out, marks):
        s.c = canvas.Canvas(out, pagesize=(W, H), initialFontName="Crimson")
        s.c.setTitle("The Quiet Hour Acrostics: 50 Cozy Crostic Puzzles")
        s.c.setAuthor("Blake La Pierre")
        s.c.setSubject("Acrostic (crostic) puzzle book")
        s.p = 0; s.marks = {}; s.prev = marks

    def page(s, kind="normal", section=""):
        if s.p: s.c.showPage()
        s.p += 1
        c = s.c
        if kind in ("title", "nofolio"):
            return left_x(s.p)
        c.saveState()
        c.setFont("Crimson", 9); c.setFillColor(MID)
        c.drawCentredString(left_x(s.p) + TW / 2, 0.40 * inch, str(s.p))
        if kind != "opener":
            c.setFont("PlayfairSC", 7.5)
            if s.p % 2 == 0: c.drawString(OUTER, H - 0.40 * inch, TITLE)
            else: c.drawRightString(W - OUTER, H - 0.40 * inch, section)
        c.restoreState()
        return left_x(s.p)

    def ref(s, k): return s.prev.get(k, 0)

    # ------------------------------------------------------------------ puzzle parts
    def diagram(s, P, x, ytop, width, cols=13, solved=False):
        c = s.c
        cell = width / cols
        rows = rows_of(layout(P), cols)
        for r, row in enumerate(rows):
            for q, cl in enumerate(row):
                cx, cy = x + q * cell, ytop - (r + 1) * cell
                if cl[0] == "B":
                    c.setFillColor(SHADE); c.rect(cx, cy, cell, cell, stroke=0, fill=1)
                    continue
                _, n, L, ch = cl
                c.setStrokeColor(DARK); c.setLineWidth(0.6); c.setFillColor(colors.white)
                c.rect(cx, cy, cell, cell, stroke=1, fill=0)
                c.setFillColor(MID if not solved else LIGHT); c.setFont("Plex", cell * 0.24)
                c.drawString(cx + cell * 0.07, cy + cell * 0.72, str(n))
                c.drawRightString(cx + cell * 0.93, cy + cell * 0.72, L)
                if solved:
                    c.setFillColor(INK); c.setFont("Plex-M", cell * 0.5)
                    c.drawCentredString(cx + cell / 2, cy + cell * 0.14, ch)
        nr = len(rows)
        c.setStrokeColor(DARK); c.setLineWidth(1.1)
        c.rect(x, ytop - nr * cell, cols * cell, nr * cell, stroke=1, fill=0)
        return ytop - nr * cell

    def clue_rows(s, P, x, ytop, width, box):
        c = s.c
        lab = 0.24 * inch
        bw = box * 11
        cw = width - lab - bw - 0.08 * inch
        y = ytop
        for ci, (ans, nums) in enumerate(zip(P["answers"], P["numbers"])):
            cl = CLUES[ans]
            p = Paragraph(cl + f" <font color='#666666'>({len(ans)})</font>", cluest)
            _, ph = p.wrap(cw, 1000)
            rh = max(ph, box) + 0.085 * inch
            c.setFillColor(DARK); c.setFont("PlayfairSC-B", 11)
            c.drawString(x, y - 11, LET[ci])
            p.drawOn(c, x + lab, y - ph)
            bx = x + width - bw
            by = y - box - max(0, (ph - box) / 2) + 1
            for j, n in enumerate(nums):
                c.setStrokeColor(DARK); c.setLineWidth(0.55); c.setFillColor(colors.white)
                c.rect(bx + j * box, by, box, box, stroke=1, fill=0)
                c.setFillColor(MID); c.setFont("Plex", box * 0.3)
                c.drawString(bx + j * box + box * 0.07, by + box * 0.68, str(n))
            y -= rh
            if ci < len(P["answers"]) - 1:
                c.setStrokeColor(LIGHT); c.setLineWidth(0.3); c.setDash(1, 2)
                c.line(x, y + 0.04 * inch, x + width, y + 0.04 * inch); c.setDash()
        return y

    def puzzle(s, i, P):
        lvl = P["level"]
        x = s.page("normal", f"{lvl} · No. {P['number']}")
        assert s.p % 2 == 0
        s.marks[f"pz{i}"] = s.p
        c = s.c
        y = H - TOP
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 17)
        c.drawString(x, y - 15, f"Acrostic {P['number']}")
        c.setFont("Crimson-I", 10); c.setFillColor(MID)
        c.drawRightString(x + TW, y - 14, f"{lvl} · {len(P['answers'])} clues · {len(letters(P['passage']))} letters")
        c.setStrokeColor(MID); c.setLineWidth(0.5); c.line(x, y - 22, x + TW, y - 22)
        c.setFont("Crimson-I", 9.5); c.setFillColor(MID)
        c.drawString(x, y - 34, "Write each answer in its boxes, then copy every letter to the same number in the diagram.")
        box = 0.215 * inch
        yb = s.clue_rows(P, x, y - 46, TW, box)
        assert yb > BOT, ("clue page overflow", P["number"], yb)
        # diagram page
        x = s.page("normal", f"{lvl} · No. {P['number']}")
        y = H - TOP
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 17)
        c.drawString(x, y - 15, f"Acrostic {P['number']}")
        c.setFont("Crimson-I", 10); c.setFillColor(MID)
        c.drawRightString(x + TW, y - 14, "The diagram")
        c.setStrokeColor(MID); c.setLineWidth(0.5); c.line(x, y - 22, x + TW, y - 22)
        yd = s.diagram(P, x, y - 34, TW)
        c.setFont("Crimson-I", 9.5); c.setFillColor(MID)
        yt = yd - 18
        for t in ["The first letters of the answers, read from A down, spell the title of the passage.",
                  f"Title: " + "_ " * len(P["answers"])]:
            c.drawCentredString(x + TW / 2, yt, t); yt -= 14
        c.drawCentredString(x + TW / 2, yt - 4, f"Solution on page {s.ref('sol%d' % i)}.")
        draw_ill(c, VIGS[i % len(VIGS)], x + TW / 2 - 0.45 * inch, BOT + 0.05 * inch, 0.9 * inch, 0.7 * inch)
        assert yt - 10 > BOT + 0.8 * inch, ("diagram page overflow", P["number"])

    # ------------------------------------------------------------------ front matter
    def title_page(s):
        c = s.c; x = s.page("title")
        draw_ill(c, "title", x, H - 3.0 * inch, TW, 1.7 * inch)
        c.setFillColor(MID); c.setFont("PlayfairSC", 12)
        c.drawCentredString(x + TW / 2, H - 3.55 * inch, "The")
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 32)
        c.drawCentredString(x + TW / 2, H - 4.05 * inch, "Quiet Hour")
        c.setFont("PlayfairSC-B", 24)
        c.drawCentredString(x + TW / 2, H - 4.5 * inch, "Acrostics")
        ornament(c, x + TW / 2, H - 4.8 * inch)
        c.setFont("Crimson-I", 13); c.setFillColor(INK)
        c.drawCentredString(x + TW / 2, H - 5.15 * inch, "50 cozy crostic puzzles that reveal")
        c.drawCentredString(x + TW / 2, H - 5.37 * inch, "little stories of home")
        c.setFont("PlayfairSC", 13); c.setFillColor(DARK)
        c.drawCentredString(x + TW / 2, BOT + 0.6 * inch, "Blake La Pierre")

    def copyright_page(s):
        c = s.c; x = s.page("nofolio")
        lines = ["The Quiet Hour Acrostics", "Copyright © 2026 Blake La Pierre. All rights reserved.", "",
                 "No part of this book may be reproduced in any form without written permission",
                 "from the author, except for brief quotations in reviews.", "",
                 "Every passage in this book was written for it. None is a quotation.", "",
                 "Every puzzle was checked by computer: the answers use each letter of the",
                 "passage exactly once, every number appears exactly once, and the first",
                 "letters of the answers spell the title."]
        c.setFont("Crimson", 9.5); c.setFillColor(MID)
        y = BOT + 2.4 * inch
        for ln in lines:
            c.drawCentredString(x + TW / 2, y, ln); y -= 13

    def contents(s):
        c = s.c; x = s.page("nofolio")
        y = H - TOP - 0.3 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 22); c.drawCentredString(x + TW / 2, y, "Contents")
        ornament(c, x + TW / 2, y - 14)
        y -= 0.75 * inch
        rows = [("Welcome", "welcome"), ("How to Solve an Acrostic", "howto"), ("A Worked Example", "example"), None]
        for li, (nm, key, _) in enumerate(LEVELS):
            a = [p["number"] for p in PZ if p["level"] == nm]
            rows.append((f"{nm} Acrostics, Nos. {a[0]}–{a[-1]}", key))
        rows += [None, ("Solutions", "solutions"), ("Thank You", "thanks")]
        for r in rows:
            if r is None: y -= 0.14 * inch; continue
            t, k = r
            c.setFont("Crimson", 12); c.setFillColor(INK); c.drawString(x, y, t)
            tw = pdfmetrics.stringWidth(t, "Crimson", 12)
            num = str(s.ref(k)); nw = pdfmetrics.stringWidth(num, "Crimson", 12)
            c.setFillColor(LIGHT); dx = x + tw + 6
            while dx < x + TW - nw - 9: c.drawString(dx, y, "."); dx += 5
            c.setFillColor(INK); c.drawRightString(x + TW, y, num)
            y -= 0.3 * inch
        draw_ill(c, "solutions", x, BOT + 0.2 * inch, TW, 1.6 * inch)

    def welcome(s):
        c = s.c; x = s.page("normal", "Welcome"); s.marks["welcome"] = s.p
        y = H - TOP - 0.5 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 22); c.drawCentredString(x + TW / 2, y, "Welcome")
        ornament(c, x + TW / 2, y - 14); y -= 0.55 * inch
        for t in [
            "An acrostic is a crossword and a hidden message rolled into one. You answer a list of ordinary clues, copy the letters into a numbered diagram, and slowly a short passage appears, word by word, like a letter coming out of an envelope.",
            "Every passage in this book is a small, quiet scene from home: a kettle before breakfast, rain on the roof, a cat who has claimed the best chair, a jigsaw that never quite gets finished. None of them are famous quotations, so you can't look them up. You'll have to solve them.",
            "There is a second reward hidden in each puzzle. Read the first letter of every answer from top to bottom and you'll find the title of the passage.",
            "The puzzles come in three levels. <b>Gentle</b> acrostics have shorter passages. <b>Steady</b> ones are a little longer. <b>Deep</b> acrostics are the longest, with the most letters to place. Solutions are at the back of the book.",
            "Find a comfortable chair, sharpen a pencil, and enjoy your quiet hour."]:
            y = para(c, t, body, x, y, TW) - 9

    def howto(s):
        c = s.c; x = s.page("normal", "How to Solve"); s.marks["howto"] = s.p
        y = H - TOP - 0.3 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 19); c.drawCentredString(x + TW / 2, y, "How to Solve an Acrostic")
        ornament(c, x + TW / 2, y - 13); y -= 0.45 * inch
        steps = [
            "<b>1. Answer the clues you know.</b> Each clue has a letter (A, B, C ...), a number in brackets telling you how many letters the answer has, and a row of boxes. Write the answer in the boxes.",
            "<b>2. Copy the letters to the diagram.</b> Every box has a small number. Find the square with the same number on the diagram page and write the letter there. The small letter in the corner of each diagram square tells you which clue it came from.",
            "<b>3. Work backwards too.</b> Shaded squares are the spaces between words. When part of a word appears in the diagram, guess the rest, then copy those letters back to the clue boxes. That often cracks a clue you were stuck on.",
            "<b>4. Use the title.</b> The first letters of the answers, from A down, spell the title of the passage. Once you can see a word or two of the title, you know how the remaining answers begin.",
            "<b>5. Check as you go.</b> Every letter of the passage is used exactly once, so each number appears in exactly one box. Punctuation isn't shown in the diagram, and words may run on from the end of one row to the start of the next.",
        ]
        for t in steps:
            y = para(c, t, body, x, y, TW) - 7
        draw_ill(c, "howto", x, BOT + 0.05 * inch, TW, 1.1 * inch)

    def example(s):
        """A tiny worked example, partly filled in, with its full solution below."""
        c = s.c; x = s.page("normal", "A Worked Example"); s.marks["example"] = s.p
        y = H - TOP - 0.3 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 19); c.drawCentredString(x + TW / 2, y, "A Worked Example")
        ornament(c, x + TW / 2, y - 13); y -= 0.4 * inch
        y = para(c, "Here is a tiny acrostic with only %d clues, already solved. Follow one letter: the first letter of answer A goes into square %d, which is why that square's corner letter is A." % (len(EX["answers"]), EX["numbers"][0][0]), body, x, y, TW) - 8
        box = 0.215 * inch
        cc = s.c
        lab = 0.24 * inch; bw = box * 11; cw = TW - lab - bw - 0.08 * inch
        for ci, (ans, nums) in enumerate(zip(EX["answers"], EX["numbers"])):
            p = Paragraph(CLUES[ans] + f" <font color='#666666'>({len(ans)})</font>", cluest)
            _, ph = p.wrap(cw, 1000)
            cc.setFillColor(DARK); cc.setFont("PlayfairSC-B", 11); cc.drawString(x, y - 11, LET[ci])
            p.drawOn(cc, x + lab, y - ph)
            bx = x + TW - bw; by = y - box - max(0, (ph - box) / 2) + 1
            for j, (n, ch) in enumerate(zip(nums, ans)):
                cc.setStrokeColor(DARK); cc.setLineWidth(0.55); cc.rect(bx + j * box, by, box, box, stroke=1, fill=0)
                cc.setFillColor(MID); cc.setFont("Plex", box * 0.3); cc.drawString(bx + j * box + box * 0.07, by + box * 0.68, str(n))
                cc.setFillColor(INK); cc.setFont("Plex-M", box * 0.5); cc.drawCentredString(bx + j * box + box / 2, by + box * 0.12, ch)
            y -= max(ph, box) + 0.085 * inch
        y -= 0.1 * inch
        y = s.diagram(EX, x + 0.35 * inch, y, TW - 0.7 * inch, cols=11, solved=True) - 0.2 * inch
        t = "The passage: <i>%s</i> The first letters of the answers spell the title, <b>%s</b>." % (EX["passage"], EX["title"].upper())
        para(c, t, center, x, y, TW)

    def opener(s, li):
        nm, key, blurb = LEVELS[li]
        if s.p % 2 == 0: pass
        x = s.page("opener"); s.marks[key] = s.p
        assert s.p % 2 == 1
        c = s.c
        y = H - TOP - 1.3 * inch
        c.setFillColor(MID); c.setFont("PlayfairSC", 12); c.drawCentredString(x + TW / 2, y + 0.45 * inch, "Part %s" % ["One", "Two", "Three"][li])
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 30); c.drawCentredString(x + TW / 2, y - 0.1 * inch, nm)
        c.setFont("PlayfairSC", 14); c.drawCentredString(x + TW / 2, y - 0.45 * inch, "Acrostics")
        ornament(c, x + TW / 2, y - 0.7 * inch)
        draw_ill(c, key, x, y - 3.3 * inch, TW, 2.3 * inch)
        a = [p["number"] for p in PZ if p["level"] == nm]
        para(c, blurb + f" Puzzles {a[0]} to {a[-1]}.", ParagraphStyle("o", parent=center, fontName="Crimson-I", fontSize=12, leading=16), x + 0.3 * inch, y - 3.6 * inch, TW - 0.6 * inch)

    def notes(s, label):
        c = s.c; x = s.page("normal", "Notes")
        assert s.p % 2 == 0
        y = H - TOP - 0.3 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 18); c.drawCentredString(x + TW / 2, y, "Notes")
        ornament(c, x + TW / 2, y - 13)
        c.setStrokeColor(LIGHT); c.setLineWidth(0.4)
        yy = y - 0.55 * inch
        while yy > BOT + 0.1 * inch:
            c.line(x, yy, x + TW, yy); yy -= 0.32 * inch

    def solutions(s):
        c = s.c
        x = s.page("normal", "Solutions"); s.marks["solutions"] = s.p
        y = H - TOP - 1.0 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 28); c.drawCentredString(x + TW / 2, y, "Solutions")
        ornament(c, x + TW / 2, y - 18)
        draw_ill(c, "solutions", x, y - 2.6 * inch, TW, 2.0 * inch)
        para(c, "Each solution gives the title, the full passage and every answer. Try the diagram before you peek: a single word often unlocks the rest.",
             ParagraphStyle("o", parent=center, fontName="Crimson-I", fontSize=12, leading=16), x + 0.3 * inch, y - 3.0 * inch, TW - 0.6 * inch)
        per = 2
        for k in range(0, 50, per):
            x = s.page("normal", "Solutions")
            y = H - TOP
            for i in range(k, min(50, k + per)):
                P = PZ[i]; s.marks[f"sol{i}"] = s.p
                c.setFillColor(DARK); c.setFont("PlayfairSC-B", 13)
                c.drawString(x, y - 12, f"No. {P['number']}  ·  {P['title']}")
                c.setFont("Crimson-I", 9.5); c.setFillColor(MID)
                c.drawRightString(x + TW, y - 12, f"puzzle on page {s.ref('pz%d' % i)}")
                y -= 20
                y = para(c, P["passage"], ParagraphStyle("sp", parent=body, fontName="Crimson-I", fontSize=11, leading=14), x, y, TW) - 6
                ans = P["answers"]; cols = 3; nr = (len(ans) + cols - 1) // cols; cw = TW / cols
                for j, a in enumerate(ans):
                    col, row = divmod(j, nr)
                    c.setFont("PlayfairSC-B", 9.5); c.setFillColor(DARK)
                    c.drawString(x + col * cw, y - 10 - row * 12.5, LET[j])
                    c.setFont("Plex", 9.5); c.setFillColor(INK)
                    c.drawString(x + col * cw + 13, y - 10 - row * 12.5, a)
                y -= nr * 12.5 + 10
                if i == k:
                    ornament(c, x + TW / 2, y - 6, w=2 * inch); y -= 22
            assert y > BOT, ("solution overflow", k)

    def thanks(s):
        c = s.c; x = s.page("normal", "Thank You"); s.marks["thanks"] = s.p
        y = H - TOP - 0.8 * inch
        c.setFillColor(DARK); c.setFont("PlayfairSC-B", 20); c.drawCentredString(x + TW / 2, y, "Thank You")
        ornament(c, x + TW / 2, y - 15)
        draw_ill(c, "thanks", x, y - 0.4 * inch - 2.0 * inch, TW, 2.0 * inch)
        y -= 2.8 * inch
        for t in ["I hope these little scenes from home kept you good company, and that the tea stayed warm while you solved.",
                  "If you enjoyed this book, a short review on Amazon helps other puzzlers find it, and it means a great deal to a small, independent author.",
                  "<i>Blake La Pierre</i>"]:
            y = para(c, t, center, x + 0.2 * inch, y, TW - 0.4 * inch) - 8

    def build(s):
        s.title_page(); s.copyright_page(); s.contents(); s.welcome(); s.howto(); s.example()
        assert s.p == 6
        for li, (nm, _, _) in enumerate(LEVELS):
            s.opener(li)
            for i, P in enumerate(PZ):
                if P["level"] == nm: s.puzzle(i, P)
            s.notes(nm)
        s.solutions(); s.thanks()
        while s.p % 2:
            s.page("nofolio")
        s.c.showPage(); s.c.save()
        return s.p


if __name__ == "__main__":
    out = os.path.join(ROOT, OUTNAME)
    marks = {}
    for _ in range(3):
        b = Book(out, marks); pages = b.build()
        if b.marks == marks: break
        marks = b.marks
    paper = 2.30 if 24 <= pages <= 110 else round(1.00 + 0.012 * pages, 3)
    info = dict(pages=pages, puzzles=50, trim="6x9", printing_cost=paper,
                royalty_at_9_99=round(0.6 * 9.99 - paper, 3), marks=b.marks)
    json.dump(info, open(os.path.join(ROOT, "build-info.json"), "w"), indent=1)
    print(info["pages"], "pages; printing", paper, "royalty", info["royalty_at_9_99"])
