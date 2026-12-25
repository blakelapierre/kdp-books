"""Builds the 6x9 paperback interior of Tea and Clues at Tidewhistle Cove (black ink, no bleed, mirrored margins,
embedded fonts) -> ../tidewhistle-cove-paperback-interior.pdf and ../build-info.json.  Run from src/: python3 build.py

The case text comes unchanged from the Kindle ebook source (../../src/cases_*.py, ../../src/book.py).
Print layout: every case starts on a new page with a B&W scene illustration, the story, "Can you solve it?",
a pause and a notes area. All solutions are gathered in a separate section at the back."""
import json, os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "src")))   # ebook source text
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.fonts import addMapping
from book import (TITLE, SUBTITLE, AUTHOR, CASES, NUM_WORDS, WELCOME, PEOPLE_INTRO, THANKS, ABOUT, COPYRIGHT, paras, heading)

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [
    ("Crimson", "Crimson Text/CrimsonText-Regular.ttf"), ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
    ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"), ("Crimson-BI", "Crimson Text/CrimsonText-BoldItalic.ttf"),
    ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"), ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"),
    ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"),
]:
    pdfmetrics.registerFont(TTFont(n, G + p))
addMapping("Crimson", 0, 0, "Crimson"); addMapping("Crimson", 0, 1, "Crimson-I")
addMapping("Crimson", 1, 0, "Crimson-B"); addMapping("Crimson", 1, 1, "Crimson-BI")

ROOT = os.path.join(HERE, "..")
ILL = os.path.join(ROOT, "illustrations")
OUTNAME = "tidewhistle-cove-paperback-interior.pdf"
PHONE = "interior-tidewhistle-cove-paperback.pdf"
W, H = 6 * inch, 9 * inch
INNER, OUTER, TOP, BOT = 0.75 * inch, 0.55 * inch, 0.65 * inch, 0.70 * inch
TW = W - INNER - OUTER
DARK = colors.Color(0.12, 0.12, 0.12)
MID = colors.Color(0.40, 0.40, 0.40)
LIGHT = colors.Color(0.62, 0.62, 0.62)
RULE = colors.Color(0.70, 0.70, 0.70)
INK = colors.Color(0.05, 0.05, 0.05)

body = ParagraphStyle("body", fontName="Crimson", fontSize=11.5, leading=15.2, textColor=INK, alignment=TA_JUSTIFY, firstLineIndent=14)
body0 = ParagraphStyle("body0", parent=body, firstLineIndent=0)
front = ParagraphStyle("front", parent=body, fontSize=11.5, leading=15.4, firstLineIndent=0, spaceAfter=7)
ask = ParagraphStyle("ask", parent=body, fontName="Crimson-B", fontSize=12.5, leading=16, alignment=TA_CENTER, firstLineIndent=0)
pause = ParagraphStyle("pause", parent=body, fontName="Crimson-I", fontSize=11.5, leading=15, alignment=TA_CENTER, firstLineIndent=0, textColor=DARK)
sol = ParagraphStyle("sol", parent=body, fontSize=11, leading=14.4)
sol0 = ParagraphStyle("sol0", parent=sol, firstLineIndent=0)
small = ParagraphStyle("small", parent=body, fontSize=9.5, leading=12.2, alignment=TA_CENTER, textColor=MID, firstLineIndent=0)
tocst = ParagraphStyle("toc", parent=body, fontSize=11.5, leading=14, alignment=TA_LEFT, firstLineIndent=0)

ALSO_BY = ["The Advent Clock", "Porch Swing Crosswords", "The Stories We Keep", "Three Clues by Candlelight",
           "Window Seat Codewords", "The Backseat Detectives", "The Thimble Hill Word Search Mysteries",
           "Twenty-Five Christmases", "Overheard at Our House", "The Thief Stayed the Night", "Frostwood Express",
           "Bridges of Frostwood"]

# Print adaptations of the ebook's read-aloud front matter (the solutions now live at the back).
def welcome_print():
    out = []
    for t in paras(WELCOME):
        t = t.replace("a short story that you can read in a few minutes, or listen to in about five.",
                      "a short story that you can read in a few minutes.")
        t = t.replace("Then comes a pause, marked Think about it. If you are reading, look away from the page for a moment. "
                      "If you are listening, pause the recording.",
                      "Then comes a pause, marked Think about it, and a few lines for your notes and guesses.")
        t = t.replace("The solution follows straight after the pause, with Agnes's reasoning, step by step.",
                      "All the solutions are gathered together at the back of the book, with Agnes's reasoning, step by step, "
                      "so turn there only when you are ready.")
        t = t.replace("The cases work well read aloud, too.", "The cases are lovely read aloud, too.")
        out.append(t)
    return out

PAUSE_PRINT = "Take a moment to think it over. When you are ready, you will find the solution at the back of the book."

HOWTO = [
    "Each of the thirty cases is a short mystery. Read the story slowly, and notice what people say, what they notice and what they could not possibly know.",
    "At the end of the story you will find the question: <b>Can you solve it?</b> Under it there is a pause, and a few lines where you can jot down your suspects, your clues and your guess.",
    "Every clue you need is in the story, told fairly, and every case has one clear answer. Some cases turn on a single thing that somebody says or notices. Others are little logic puzzles, where you weigh up who is telling the truth, who sat where, or who could have walked where in time. Those cases repeat the key facts just before the question.",
    "<b>No peeking!</b> The solutions are not printed after each case. They are all together in <i>The Solutions</i> at the back of the book, in the same order as the cases. Try to solve each case before you turn there.",
    "The cases are lovely read aloud, too. Try one at the breakfast table, on a car journey or at bedtime, and see who solves it first.",
]


def left_x(p):
    return INNER if p % 2 == 1 else OUTER


class Book:
    def __init__(s, out, marks):
        s.c = canvas.Canvas(out, pagesize=(W, H), initialFontName="Crimson")
        s.c.setTitle(f"{TITLE}: {SUBTITLE}")
        s.c.setAuthor(AUTHOR)
        s.c.setSubject("30 cozy mini-mysteries to solve, paperback edition")
        s.p = 0; s.marks = {}; s.prev = marks; s.x = INNER; s.y = H - TOP; s.section = ""

    # ------------------------------------------------------------- pages
    def page(s, kind="normal", section=None):
        if s.p: s.c.showPage()
        s.p += 1
        if section is not None: s.section = section
        c = s.c
        s.x = left_x(s.p); s.y = H - TOP
        if kind in ("title", "nofolio", "blank"):
            return
        c.saveState()
        c.setFont("Crimson", 9); c.setFillColor(MID)
        c.drawCentredString(s.x + TW / 2, 0.40 * inch, str(s.p))
        if kind != "opener":
            c.setFont("PlayfairSC", 7.5)
            if s.p % 2 == 0: c.drawString(OUTER, H - 0.40 * inch, TITLE)
            else: c.drawRightString(W - OUTER, H - 0.40 * inch, s.section)
        c.restoreState()

    def mark(s, key): s.marks[key] = s.p
    def ref(s, k): return s.prev.get(k, 0)

    def recto(s, kind="opener", section=None):
        """Start a new page on a right-hand (odd) page, adding a blank verso if needed."""
        if s.p % 2 == 1:
            s.page("blank")
        s.page(kind, section)

    # ------------------------------------------------------------- helpers
    def para(s, text, style, x=None, width=None, gap=0):
        x = s.x if x is None else x; width = TW if width is None else width
        p = Paragraph(text, style)
        _, h = p.wrap(width, 10000)
        p.drawOn(s.c, x, s.y - h)
        s.y -= h + gap
        return h

    def height(s, text, style, width=None):
        p = Paragraph(text, style); _, h = p.wrap(TW if width is None else width, 10000); return h

    def art(s, name, hgt, width=None):
        path = os.path.join(ILL, name + ".png")
        iw, ih = ImageReader(path).getSize()
        width = TW if width is None else width
        sc = min(width / iw, hgt / ih)
        dw, dh = iw * sc, ih * sc
        s.c.drawImage(path, s.x + (TW - dw) / 2, s.y - dh, dw, dh, mask="auto")
        s.y -= dh

    def ornament(s, cx, y, w=1.1 * inch):
        c = s.c
        c.setStrokeColor(MID); c.setLineWidth(0.6)
        c.line(cx - w / 2, y, cx - 6, y); c.line(cx + 6, y, cx + w / 2, y)
        c.setFillColor(MID); c.circle(cx, y, 1.8, stroke=0, fill=1)

    def center(s, text, font, size, color=INK, gap=0):
        while pdfmetrics.stringWidth(text, font, size) > TW and size > 8: size -= 0.5
        s.c.setFont(font, size); s.c.setFillColor(color)
        s.c.drawCentredString(s.x + TW / 2, s.y - size, text)
        s.y -= size + gap

    def flow(s, texts, style, section, first_indent_after_break=False):
        """Draw paragraphs, continuing on new pages as needed."""
        for t in texts:
            h = s.height(t, style)
            if s.y - h < BOT:
                s.page("normal", section)
            s.para(t, style, gap=style.spaceAfter)

    # ------------------------------------------------------------- front matter
    def title_page(s):
        s.page("title")
        s.y = H - 1.25 * inch
        s.center("Tea and Clues", "PlayfairSC-B", 34, INK, gap=8)
        s.center("at", "Crimson-I", 20, DARK, gap=8)
        s.center("Tidewhistle Cove", "PlayfairSC-B", 34, INK, gap=16)
        s.ornament(s.x + TW / 2, s.y - 4); s.y -= 22
        sub = ParagraphStyle("tsub", parent=small, fontSize=11.5, leading=15, textColor=DARK)
        s.para(SUBTITLE, sub, gap=10)
        s.y -= 0.25 * inch
        s.art("title", 2.3 * inch)
        s.y = 1.35 * inch
        s.center(AUTHOR, "PlayfairSC", 16, INK)

    def copyright_page(s):
        s.page("nofolio")
        s.y = 3.6 * inch
        lines = list(COPYRIGHT)
        lines[4] = "Paperback edition, 2026. The Kindle edition was first published in 2026."
        lines.insert(5, "Interior illustrations drawn for this edition.")
        st = ParagraphStyle("cp", parent=small, fontSize=9.5, leading=12.5)
        for i, t in enumerate(lines):
            s.para(f"<b>{t}</b>" if i == 0 else t, st, gap=6)

    def contents(s):
        s.page("opener")
        s.mark("contents")
        s.y = H - 1.0 * inch
        s.center("Contents", "PlayfairSC-B", 22, INK, gap=10)
        s.ornament(s.x + TW / 2, s.y - 2); s.y -= 22
        rows = [("Welcome to Tidewhistle Cove", "welcome"), ("How to Solve the Cases", "howto"), ("The People of Tidewhistle Cove", "people")]
        rows += [(heading(i, c), f"case{i+1:02d}") for i, c in enumerate(CASES)]
        rows += [("The Solutions", "solutions"), ("A Last Cup of Tea", "thanks"), ("About the Author", "about")]
        lead = 13.9
        for label, key in rows:
            bold = key in ("solutions",)
            s.c.setFont("Crimson-B" if bold else "Crimson", 11.5); s.c.setFillColor(INK)
            indent = 0 if key in ("welcome", "howto", "people", "solutions", "thanks", "about") else 12
            s.c.drawString(s.x + indent, s.y - 11, label)
            pg = str(s.ref(key)) if s.ref(key) else ""
            s.c.drawRightString(s.x + TW, s.y - 11, pg)
            lw = pdfmetrics.stringWidth(label, "Crimson-B" if bold else "Crimson", 11.5)
            pw = pdfmetrics.stringWidth(pg, "Crimson", 11.5)
            s.c.setStrokeColor(RULE); s.c.setLineWidth(0.4); s.c.setDash(1, 2.2)
            s.c.line(s.x + indent + lw + 5, s.y - 10, s.x + TW - pw - 5, s.y - 10); s.c.setDash()
            s.y -= lead

    def text_section(s, key, title, texts, art=None, art_h=1.9 * inch):
        s.recto("opener", title)
        s.mark(key)
        s.y = H - 1.4 * inch
        s.center(title, "PlayfairSC-B", 21, INK, gap=10)
        s.ornament(s.x + TW / 2, s.y - 2); s.y -= 26
        if art:
            s.art(art, art_h); s.y -= 18
        s.flow(texts, front, title)

    # ------------------------------------------------------------- cases
    def case(s, i, c):
        sec = heading(i, c)
        s.page("normal", sec)
        s.mark(f"case{i+1:02d}")
        s.y = H - 0.95 * inch
        s.center(f"Case {NUM_WORDS[i]}", "PlayfairSC", 11, MID, gap=7)
        tstyle = ParagraphStyle("ct", parent=small, fontName="PlayfairSC-B", fontSize=20, leading=24, textColor=INK)
        size = 20
        while pdfmetrics.stringWidth(c["title"], "PlayfairSC-B", size) > TW and size > 13: size -= 0.5
        tstyle.fontSize = size; tstyle.leading = size * 1.2
        s.para(c["title"], tstyle, gap=6)
        s.ornament(s.x + TW / 2, s.y - 3); s.y -= 14
        s.art(f"case-{i+1:02d}", 2.35 * inch); s.y -= 14
        story = paras(c["story"])
        for j, t in enumerate(story):
            st = body0 if j == 0 else body
            h = s.height(t, st)
            if s.y - h < BOT:
                s.page("normal", sec)
            s.para(t, st, gap=2)
        # question + pause: keep together
        q = "Can you solve it? " + c["question"]
        need = 16 + s.height(q, ask) + 8 + s.height("Think about it...", pause) + 3 + s.height(PAUSE_PRINT, pause)
        if s.y - need < BOT + 0.9 * inch:   # leave room for at least a few note lines, else move the question on
            s.page("normal", sec)
        s.y -= 12
        s.ornament(s.x + TW / 2, s.y, 0.9 * inch); s.y -= 12
        s.para(q, ask, gap=8)
        s.para("Think about it...", pause, gap=3)
        s.para(PAUSE_PRINT, pause, gap=0)
        # notes area fills the rest of the page
        s.y -= 20
        c_ = s.c
        c_.setFont("PlayfairSC", 10); c_.setFillColor(MID)
        c_.drawString(s.x, s.y - 10, "My notes")
        c_.setFont("Crimson-I", 9.5)
        c_.drawRightString(s.x + TW, s.y - 10, "Suspects · clues · my guess")
        s.y -= 22
        c_.setStrokeColor(RULE); c_.setLineWidth(0.5)
        while s.y - 22 >= BOT:
            s.y -= 22
            c_.line(s.x, s.y, s.x + TW, s.y)

    # ------------------------------------------------------------- solutions
    def solutions(s):
        s.recto("opener", "The Solutions")
        s.mark("solutions")
        s.y = H - 2.2 * inch
        s.center("The Solutions", "PlayfairSC-B", 26, INK, gap=10)
        s.ornament(s.x + TW / 2, s.y - 2); s.y -= 22
        s.para("Agnes explains every case, step by step.", small, gap=18)
        s.art("opener-solutions", 1.6 * inch)
        for i, c in enumerate(CASES):
            head = heading(i, c)
            hs = ParagraphStyle("sh", parent=body, fontName="PlayfairSC-B", fontSize=13, leading=16, alignment=TA_LEFT, firstLineIndent=0)
            ps = paras(c["solution"])
            block = 26 + s.height(head, hs) + 6 + s.height(ps[0], sol0)
            if i == 0 or s.y - block < BOT:
                s.page("normal", "The Solutions")
                if i == 0: s.y = H - 0.95 * inch
            else:
                s.y -= 12
                s.ornament(s.x + TW / 2, s.y, 0.8 * inch); s.y -= 14
            s.mark(f"sol{i+1:02d}")
            s.para(head, hs, gap=6)
            for j, t in enumerate(ps):
                st = sol0 if j == 0 else sol
                h = s.height(t, st)
                if s.y - h < BOT:
                    s.page("normal", "The Solutions")
                s.para(t, st, gap=2)

    def thanks(s):
        s.recto("nofolio", "A Last Cup of Tea")
        s.mark("thanks")
        s.y = H - 1.4 * inch
        s.center("A Last Cup of Tea", "PlayfairSC-B", 21, INK, gap=10)
        s.ornament(s.x + TW / 2, s.y - 2); s.y -= 24
        ts = [t.replace("other readers and listeners find the book", "other readers find the book") for t in paras(THANKS)]
        cst = ParagraphStyle("th", parent=front, alignment=TA_CENTER)
        for t in ts: s.para(t, cst, gap=8)
        s.y -= 6
        s.art("thanks", 1.25 * inch)
        s.y -= 22
        s.center("Also by Blake La Pierre", "PlayfairSC", 12, DARK, gap=12)
        ab = ParagraphStyle("ab", parent=small, fontSize=10.5, leading=14.5, textColor=DARK)
        for k in range(0, len(ALSO_BY), 3):
            s.para(" · ".join(f"<i>{t}</i>" for t in ALSO_BY[k:k + 3]), ab, gap=1)

    def about(s):
        s.page("nofolio")
        s.mark("about")
        s.y = H - 2.6 * inch
        s.center("About the Author", "PlayfairSC-B", 21, INK, gap=10)
        s.ornament(s.x + TW / 2, s.y - 2); s.y -= 26
        cst = ParagraphStyle("ab2", parent=front, alignment=TA_CENTER)
        for t in paras(ABOUT): s.para(t, cst, gap=8)

    def build(s):
        s.title_page()
        s.copyright_page()
        s.contents()
        s.text_section("welcome", "Welcome to Tidewhistle Cove", welcome_print(), art="frontispiece", art_h=2.6 * inch)
        s.text_section("howto", "How to Solve the Cases", HOWTO)
        s.text_section("people", "The People of Tidewhistle Cove", paras(PEOPLE_INTRO))
        for i, c in enumerate(CASES):
            s.case(i, c)
        s.solutions()
        s.thanks()
        s.about()
        if s.p % 2 == 1:
            s.page("blank")
        s.c.showPage()
        s.c.save()
        return s.marks, s.p


def main():
    out = os.path.join(ROOT, OUTNAME)
    marks = {}
    for it in range(6):
        b = Book(out, marks)
        new, pages = b.build()
        if new == marks: break
        marks = new
    shutil.copyfile(out, os.path.join(ROOT, PHONE))
    info = dict(pages=pages, marks=marks, trim="6x9", interior="black and white, white paper", cases=len(CASES))
    json.dump(info, open(os.path.join(ROOT, "build-info.json"), "w"), indent=1)
    print("pages", pages)
    print(json.dumps(marks))

if __name__ == "__main__":
    main()
