"""Build the 6x9 hardcover interior for Roots and Branches (B&W, white paper, no bleed, mirrored margins).
-> ../standalone-19-roots-and-branches-interior.pdf and ../build-info.json
Layout and helpers follow standalone/14-overheard-at-our-house/src/build.py."""
import json, os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from PIL import Image

TITLE = "Roots and Branches"
SUBTITLE = "A Family Tree Keepsake to Fill In Together"
TAGLINE = "A family keepsake journal"

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [("Crimson", "Crimson Text/CrimsonText-Regular.ttf"),
             ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
             ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"),
             ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"),
             ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"),
             ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"),
             ("Plex-M", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Medium.ttf")]:
    pdfmetrics.registerFont(TTFont(n, G + p))

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ILL = os.path.join(ROOT, "illustrations")
SLUG = "standalone-19-roots-and-branches"
OUT = os.path.join(ROOT, f"{SLUG}-interior.pdf")
W, H = 6 * inch, 9 * inch
MI, MO, MT, MB = 0.75 * inch, 0.60 * inch, 0.85 * inch, 0.95 * inch
HEADER_Y = H - 0.62 * inch
FOLIO_Y = 0.6 * inch
INK = colors.HexColor("#1a1a1a")
GREY = colors.HexColor("#6b6b6b")
RULE = colors.HexColor("#a8a8a8")
LIGHT = colors.HexColor("#d9d9d9")
VIGS = ["v-leaf", "v-maple", "v-acorn", "v-apple", "v-bird", "v-flowers", "v-sapling", "v-house", "v-heart", "v-teapot"]

INTRO = [
    "Every family is a tree. Some roots run deep and far away, some branches grew close together, and some "
    "were grafted on by friendship, marriage or simple kindness. This book is a place to write it all down.",
    "Start anywhere. Draw your family on the tree pages, then fill in the people pages one at a time: a parent "
    "or guardian, a grandparent, a great-grandparent, a child, a cousin, a friend who is family. Leave blank "
    "whatever does not fit your family, and use the notes pages for anyone the book did not expect.",
    "You do not need to know every date. A nickname, a favorite saying, the smell of a kitchen or the story "
    "everyone tells at dinner is worth as much as a birth year. Ask the older people in your family while you "
    "can, and write their answers in their own words.",
    "Fill it in alone or together around the table. Over the years it becomes a keepsake that the next "
    "branches of the family can open and add to.",
]

CHAPTERS = [
    (1, "The Family Tree", "Draw the branches, from roots to the newest leaves"),
    (2, "The Ones Who Raised Us", "Parents, guardians and the homes they made"),
    (3, "Grandparents and Elders", "The kitchens, stories and sayings of the generation before"),
    (4, "Earlier Branches", "Great-grandparents, family names and where we came from"),
    (5, "Children and Grandchildren", "The newest leaves on the tree"),
    (6, "The Wider Family", "Aunts, uncles, cousins, chosen family and pets"),
    (7, "Places", "The homes, towns and roads that shaped us"),
    (8, "Traditions", "Gatherings, celebrations, songs and the family table"),
    (9, "Stories We Tell", "The tales, treasures and traits that make us ours"),
    (10, "For the Next Generation", "A timeline, letters and wishes for those who come after"),
]


class Book:
    def __init__(s):
        s.c = canvas.Canvas(OUT, pagesize=(W, H), initialFontName="Crimson", initialFontSize=11)
        s.c.setTitle(f"{TITLE}: {SUBTITLE}")
        s.c.setAuthor("Blake La Pierre")
        s.c.setSubject("Family tree keepsake journal")
        s.page = 0
        s.marks = {}
        s.vig = 0
        s.st = {
            "body": ParagraphStyle("body", fontName="Crimson", fontSize=11.5, leading=16, alignment=TA_JUSTIFY, textColor=INK),
            "cit": ParagraphStyle("cit", fontName="Crimson-I", fontSize=12, leading=16.5, alignment=TA_CENTER, textColor=INK),
            "prompt": ParagraphStyle("prompt", fontName="Crimson-I", fontSize=11.5, leading=15, alignment=TA_LEFT, textColor=INK),
        }

    # ---------- basics ----------
    def new(s, mark=None):
        if s.page:
            s.c.showPage()
        s.page += 1
        if mark:
            s.marks[mark] = s.page
        return s.page

    def box(s):
        odd = s.page % 2 == 1
        return (MI if odd else MO), W - (MO if odd else MI)

    def folio(s):
        s.c.setFillColor(GREY); s.c.setFont("Plex", 8)
        s.c.drawCentredString(W / 2, FOLIO_Y, str(s.page))

    def header(s, text):
        s.c.setFillColor(GREY); s.c.setFont("PlayfairSC", 7.5)
        l, r = s.box()
        (s.c.drawRightString(r, HEADER_Y, text.upper()) if s.page % 2 == 1 else s.c.drawString(l, HEADER_Y, text.upper()))

    def running(s, right_text):
        s.header(TITLE if s.page % 2 == 0 else right_text)
        s.folio()

    def para(s, text, style, x, y, w):
        p = Paragraph(text, s.st[style] if isinstance(style, str) else style)
        _, fh = p.wrap(w, 1000)
        p.drawOn(s.c, x, y - fh)
        return y - fh

    def img(s, name, cx, top, max_w, max_h):
        path = os.path.join(ILL, f"{name}.png")
        iw, ih = Image.open(path).size
        dw = max_w; dh = dw * ih / iw
        if dh > max_h:
            dh = max_h; dw = dh * iw / ih
        s.c.drawImage(ImageReader(path), cx - dw / 2, top - dh, dw, dh, mask="auto")
        return dh

    def next_vig(s):
        v = VIGS[s.vig % len(VIGS)]; s.vig += 1
        return v

    def rules(s, x0, x1, y, n, gap=20):
        s.c.setStrokeColor(RULE); s.c.setLineWidth(0.6)
        for i in range(n):
            s.c.line(x0, y - i * gap, x1, y - i * gap)
        return y - (n - 1) * gap

    def star(s, cx, cy, r, fill=True):
        p = s.c.beginPath()
        for i in range(10):
            a = math.pi / 2 + math.pi / 5 * i; rr = r if i % 2 == 0 else r * 0.42
            pt = (cx + rr * math.cos(a), cy + rr * math.sin(a))
            p.moveTo(*pt) if i == 0 else p.lineTo(*pt)
        p.close()
        s.c.setFillColor(GREY if fill else colors.white); s.c.setStrokeColor(GREY); s.c.setLineWidth(0.5)
        s.c.drawPath(p, fill=1, stroke=1)

    def ornament(s, cx, y, w=60):
        s.c.setStrokeColor(GREY); s.c.setLineWidth(0.6)
        s.c.line(cx - w, y, cx - 10, y); s.c.line(cx + 10, y, cx + w, y)
        s.star(cx, y, 5.5)

    def label(s, x, y, text, size=8):
        s.c.setFillColor(GREY); s.c.setFont("PlayfairSC", size); s.c.drawString(x, y, text.upper())

    def section(s, x0, x1, top, title):
        s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", 11); s.c.drawString(x0, top - 11, title)
        tw = pdfmetrics.stringWidth(title, "PlayfairSC-B", 11)
        s.c.setStrokeColor(GREY); s.c.setLineWidth(0.5); s.c.line(x0 + tw + 8, top - 7, x1, top - 7)
        s.star(x1 - 3, top - 7, 3, fill=False)
        return top - 18

    def field(s, x0, x1, y, text, size=11):
        s.c.setFillColor(INK); s.c.setFont("Crimson-I", size); s.c.drawString(x0, y + 3, text)
        tw = pdfmetrics.stringWidth(text, "Crimson-I", size)
        s.c.setStrokeColor(RULE); s.c.setLineWidth(0.6); s.c.line(x0 + tw + 6, y, x1, y)

    def page_title(s, kicker, title, top=None):
        l, r = s.box(); cx = (l + r) / 2
        y = top or H - MT - 6
        if kicker:
            s.c.setFillColor(GREY); s.c.setFont("PlayfairSC", 9); s.c.drawCentredString(cx, y - 8, kicker.upper()); y -= 16
        sz = 20
        while pdfmetrics.stringWidth(title, "PlayfairSC-B", sz) > r - l: sz -= 0.5
        s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", sz); s.c.drawCentredString(cx, y - 20, title)
        s.ornament(cx, y - 34)
        return y - 46

    def leafbox(s, cx, cy, w, h, label_text=None, sub=None):
        """A rounded name box shaped like a leaf label."""
        c = s.c
        c.setStrokeColor(INK); c.setLineWidth(0.8); c.setFillColor(colors.white)
        c.roundRect(cx - w / 2, cy - h / 2, w, h, 6, stroke=1, fill=1)
        if label_text:
            c.setFillColor(GREY); c.setFont("PlayfairSC", 6.5)
            c.drawCentredString(cx, cy + h / 2 - 9, label_text.upper())
        if sub:
            c.setStrokeColor(LIGHT); c.setLineWidth(0.5)
            c.line(cx - w / 2 + 8, cy - h / 2 + 9, cx + w / 2 - 8, cy - h / 2 + 9)

    def connector(s, x0, y0, x1, y1):
        c = s.c; c.setStrokeColor(GREY); c.setLineWidth(0.7)
        my = (y0 + y1) / 2
        p = c.beginPath(); p.moveTo(x0, y0); p.curveTo(x0, my, x1, my, x1, y1)
        c.drawPath(p, stroke=1, fill=0)

    # ---------- front matter ----------
    def half_title(s):
        s.new("half-title")
        s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", 22)
        s.c.drawCentredString(W / 2 + 0.07 * inch, H * 0.62, TITLE.upper())
        s.img("half-title", W / 2 + 0.07 * inch, H * 0.58, 1.8 * inch, 1.5 * inch)

    def frontis(s):
        s.new("frontispiece")
        cx = W / 2 - 0.07 * inch
        s.img("frontispiece", cx, H - 1.6 * inch, 4.5 * inch, 4.4 * inch)
        s.c.setFont("Crimson-I", 11.5); s.c.setFillColor(GREY)
        s.c.drawCentredString(cx, 1.9 * inch, "Deep roots, wide branches,")
        s.c.drawCentredString(cx, 1.9 * inch - 16, "and a story on every one")

    def title_page(s):
        s.new("title")
        cx = W / 2 + 0.07 * inch
        s.c.setFillColor(GREY); s.c.setFont("PlayfairSC", 9.5)
        s.c.drawCentredString(cx, H - 1.3 * inch, TAGLINE.upper())
        s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", 36)
        s.c.drawCentredString(cx, H - 2.1 * inch, "ROOTS AND")
        s.c.drawCentredString(cx, H - 2.65 * inch, "BRANCHES")
        s.ornament(cx, H - 2.95 * inch, 80)
        s.c.setFont("Crimson-I", 13.5)
        s.c.drawCentredString(cx, H - 3.3 * inch, "A Family Tree Keepsake")
        s.c.drawCentredString(cx, H - 3.3 * inch - 17, "to Fill In Together")
        s.img("title", cx, H - 4.0 * inch, 4.2 * inch, 1.3 * inch)
        s.c.setFont("PlayfairSC", 13); s.c.setFillColor(INK)
        s.c.drawCentredString(cx, 1.35 * inch, "BLAKE LA PIERRE")

    def copyright(s):
        s.new("copyright")
        l, r = s.box()
        y = 3.6 * inch
        s.c.setFont("Crimson-B", 11); s.c.setFillColor(INK); s.c.drawString(l, y, TITLE); y -= 14
        s.c.setFont("Crimson-I", 10); s.c.drawString(l, y, SUBTITLE); y -= 18
        s.c.setFont("Crimson", 10)
        for line in ["Copyright \u00a9 2026 Blake La Pierre", "All rights reserved.", "",
                     "No part of this book may be reproduced without permission,",
                     "except for brief quotations in reviews. The pages of this book",
                     "may be filled in and photocopied for personal family use.", "",
                     "The prompts and illustrations are original to this edition.",
                     "", "First edition, 2026."]:
            s.c.drawString(l, y, line); y -= 14

    def belongs(s):
        s.new("belongs")
        l, r = s.box(); cx = (l + r) / 2
        y = s.page_title("", "This Book Belongs To", H - 1.2 * inch)
        y -= 6
        s.img("belongs", cx, y, 2.2 * inch, 2.2 * inch)
        y -= 2.2 * inch + 30
        s.c.setStrokeColor(RULE); s.c.setLineWidth(0.6)
        s.c.line(cx - 1.7 * inch, y, cx + 1.7 * inch, y)
        y -= 14; s.c.setFont("PlayfairSC", 9); s.c.setFillColor(GREY); s.c.drawCentredString(cx, y, "OUR FAMILY NAME")
        y -= 44
        s.c.setFont("Crimson-I", 12); s.c.setFillColor(INK); s.c.drawCentredString(cx, y, "Kept by")
        y -= 30; s.c.line(cx - 1.7 * inch, y, cx + 1.7 * inch, y)
        y -= 44
        s.c.drawCentredString(cx, y, "We started writing on")
        y -= 30; s.c.line(cx - 1.7 * inch, y, cx + 1.7 * inch, y)
        s.star(cx, y - 36, 8)

    def how_to(s):
        s.new("how-to")
        l, r = s.box()
        y = s.page_title("", "How to Use This Book")
        y -= 8
        for t in INTRO:
            y = s.para(t, "body", l, y, r - l) - 10
        s.img("v-sapling", (l + r) / 2, y - 4, 1.2 * inch, 1.0 * inch)
        s.folio()

    def contents(s):
        s.new("contents")
        l, r = s.box()
        s.contents_y = s.page_title("", "Contents") - 10
        s.folio()

    def welcome(s):
        s.new("welcome")
        l, r = s.box(); cx = (l + r) / 2
        y = s.page_title("", "Before You Begin")
        y -= 6
        tips = [
            ("Ask and listen", "Sit down with a parent, grandparent or elder and let them talk. Write down the little details: names of pets, songs on the radio, the road they walked to school."),
            ("Use pencil first", "Names and dates are easier to fix in pencil. Go over them in ink when you are sure."),
            ("Every family is different", "Some trees have two parents, some have one, some have step-parents, adoptive parents or guardians. Write the family you have."),
            ("Photos and keepsakes", "Tape or tuck photos into the photo frames, or write where the photo is kept."),
            ("Come back later", "Leave room. Families grow, and new leaves can be added on the notes pages."),
        ]
        for t, d in tips:
            y = s.section(l, r, y, t) - 4
            y = s.para(d, "body", l, y, r - l) - 14
        s.img("v-leaf", cx, y - 2, 1.0 * inch, 0.8 * inch)
        s.running("Before You Begin")

    # ---------- chapter opener ----------
    def opener(s, n):
        _, name, sub = CHAPTERS[n - 1]
        if s.page % 2 == 1:  # keep every opener on a right-hand (odd) page
            s.new()
        s.new(f"opener-{n}")
        l, r = s.box(); cx = (l + r) / 2
        s.c.setFillColor(GREY); s.c.setFont("PlayfairSC", 10)
        s.c.drawCentredString(cx, H - 1.25 * inch, f"PART {['ONE','TWO','THREE','FOUR','FIVE','SIX','SEVEN','EIGHT','NINE','TEN'][n-1]}")
        sz = 24
        while pdfmetrics.stringWidth(name, "PlayfairSC-B", sz) > r - l: sz -= 0.5
        s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", sz)
        s.c.drawCentredString(cx, H - 1.75 * inch, name)
        s.ornament(cx, H - 2.0 * inch, 80)
        s.c.setFillColor(GREY); s.c.setFont("Crimson-I", 12.5)
        s.c.drawCentredString(cx, H - 2.35 * inch, sub)
        s.img(f"opener-{n}", cx, H - 2.7 * inch, 4.3 * inch, 4.1 * inch)

    # ---------- page kinds ----------
    def start(s, mark, kicker, title, run):
        s.new(mark)
        y = s.page_title(kicker, title)
        s.running(run)
        return y

    def fields_page(s, mark, kicker, title, run, fields, prompt=None, lines_after=0, vig=True, cols=1):
        """Labelled write-in lines, optionally a prompt and ruled lines."""
        y = s.start(mark, kicker, title, run)
        l, r = s.box()
        y -= 6
        if prompt:
            y = s.para(prompt, "prompt", l, y, r - l) - 16
        gap = 30
        if cols == 1:
            for f in fields:
                s.field(l, r, y, f); y -= gap
        else:
            mid = (l + r) / 2
            for i in range(0, len(fields), 2):
                s.field(l, mid - 10, y, fields[i])
                if i + 1 < len(fields):
                    s.field(mid + 10, r, y, fields[i + 1])
                y -= gap
        if lines_after:
            y -= 4
            s.rules(l, r, y, lines_after, gap=21)
            y -= (lines_after - 1) * 21
        if vig and y > 1.9 * inch:
            s.img(s.next_vig(), (l + r) / 2, min(y - 26, 2.0 * inch), 1.1 * inch, 0.9 * inch)
        return y

    def prompt_lines(s, mark, kicker, title, run, blocks, vig=True):
        """blocks: list of (prompt, n_lines)."""
        y = s.start(mark, kicker, title, run)
        l, r = s.box()
        y -= 4
        for prompt, n in blocks:
            y = s.para(prompt, "prompt", l, y, r - l) - 20
            s.rules(l, r, y, n, gap=21)
            y -= (n - 1) * 21 + 30
        if vig and y > 1.8 * inch:
            s.img(s.next_vig(), (l + r) / 2, min(y + 4, 1.95 * inch), 1.0 * inch, 0.85 * inch)

    def cards_page(s, mark, kicker, title, run, cards, fields, prompt=None):
        """Several small person cards stacked on one page."""
        y = s.start(mark, kicker, title, run)
        l, r = s.box()
        y -= 4
        if prompt:
            y = s.para(prompt, "prompt", l, y, r - l) - 12
        bottom = 0.95 * inch
        n = len(cards)
        ch = (y - bottom) / n - 12
        for name in cards:
            top = y
            s.c.setStrokeColor(INK); s.c.setLineWidth(0.8)
            s.c.roundRect(l, top - ch, r - l, ch, 8, stroke=1, fill=0)
            s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", 10)
            s.c.drawString(l + 12, top - 17, name.upper())
            yy = top - 38
            mid = (l + r) / 2
            step = (ch - 40) / max(1, math.ceil(len(fields) / 2))
            for i in range(0, len(fields), 2):
                s.field(l + 12, mid - 8, yy, fields[i], size=10.5)
                if i + 1 < len(fields):
                    s.field(mid + 8, r - 12, yy, fields[i + 1], size=10.5)
                yy -= step
            y = top - ch - 12

    def photo_frame(s, x0, y0, x1, y1, caption="Photo"):
        c = s.c
        c.setStrokeColor(GREY); c.setLineWidth(0.8); c.setDash(3, 3)
        c.roundRect(x0, y0, x1 - x0, y1 - y0, 6, stroke=1, fill=0)
        c.setDash()
        c.setFillColor(GREY); c.setFont("PlayfairSC", 8)
        c.drawCentredString((x0 + x1) / 2, (y0 + y1) / 2 - 3, caption.upper())
        # corner ticks
        c.setStrokeColor(INK); c.setLineWidth(0.8)
        t = 10
        for (x, y, dx, dy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
            c.line(x, y, x + dx * t, y); c.line(x, y, x, y + dy * t)

    # ---------- charts ----------
    def chart_today(s):
        y = s.start("tree-today", "Part One", "Our Family Today", "The Family Tree")
        l, r = s.box(); cx = (l + r) / 2
        y -= 4
        y = s.para("Write the names of the people who live in your home, or who feel like home.", "prompt", l, y, r - l) - 18
        s.leafbox(cx, y - 26, 3.2 * inch, 52, "Our home")
        y -= 52 + 22
        for f in ["Family name(s)", "Where we live", "Who lives here", "Our pets"]:
            s.field(l, r, y, f); y -= 30
        y -= 6
        y = s.section(l, r, y, "Words that describe our family") - 22
        s.rules(l, r, y, 3, gap=21); y -= 2 * 21
        y -= 30
        y = s.section(l, r, y, "Our family motto or favorite saying") - 22
        s.rules(l, r, y, 2, gap=21)

    def chart_parents(s):
        y = s.start("tree-parents", "Part One", "Parents and Grandparents", "The Family Tree")
        l, r = s.box(); cx = (l + r) / 2
        y -= 2
        y = s.para("Fill in each leaf. Add names on the lines under each box if you need more room.", "prompt", l, y, r - l) - 10
        top = y
        bw, bh = 1.55 * inch, 62
        # row of 4 grandparents at top
        xs4 = [l + (r - l) * (i + 0.5) / 4 for i in range(4)]
        gy = top - bh / 2
        labs = ["Grandparent", "Grandparent", "Grandparent", "Grandparent"]
        for x, lb in zip(xs4, labs):
            s.leafbox(x, gy, (r - l) / 4 - 8, bh, lb)
        # parents row
        py = gy - bh / 2 - 70 - bh / 2
        xs2 = [l + (r - l) * 0.25, l + (r - l) * 0.75]
        for x in xs2:
            s.leafbox(x, py, 2.0 * inch, bh, "Parent or guardian")
        for i, x in enumerate(xs4):
            s.connector(x, gy - bh / 2, xs2[0 if i < 2 else 1], py + bh / 2)
        # me row
        my = py - bh / 2 - 70 - bh / 2
        s.leafbox(cx - 1.15 * inch, my, 1.9 * inch, bh, "Me")
        s.leafbox(cx + 1.15 * inch, my, 1.9 * inch, bh, "Partner (if any)")
        for x in xs2:
            s.connector(x, py - bh / 2, cx - 1.15 * inch, my + bh / 2)
        # children
        cy = my - bh / 2 - 60 - 50 / 2 + 22
        xs3 = [l + (r - l) * (i + 0.5) / 3 for i in range(3)]
        for x in xs3:
            s.leafbox(x, cy, (r - l) / 3 - 10, 50, "Child")
            s.connector(cx - 1.15 * inch, my - bh / 2, x, cy + 25)
        s.c.setFillColor(GREY); s.c.setFont("Crimson-I", 10)
        s.c.drawCentredString(cx, cy - 25 - 12, "More children, grandchildren and branches can go on the next pages.")

    def chart_elders(s):
        y = s.start("tree-elders", "Part One", "Great-Grandparents", "The Family Tree")
        l, r = s.box(); cx = (l + r) / 2
        y -= 2
        y = s.para("Eight great-grandparents, two above each grandparent. Write what you know, even if it is only a first name.", "prompt", l, y, r - l) - 12
        bw = (r - l) / 4 - 8; bh = 58
        xs4 = [l + (r - l) * (i + 0.5) / 4 for i in range(4)]
        yy = y - bh / 2
        for row in range(2):
            for x in xs4:
                s.leafbox(x, yy, bw, bh, "Great-grandparent")
            yy -= bh + 16
        yy += 16
        # grandparents row
        gy = yy - 50 - bh / 2
        for x in xs4:
            s.leafbox(x, gy, bw, bh, "Grandparent")
        for i, x in enumerate(xs4):
            s.connector(x, yy, x, gy + bh / 2)
        y2 = gy - bh / 2 - 34
        y2 = s.section(l, r, y2, "Family names carried down") - 22
        s.rules(l, r, y2, 3, gap=21)

    def chart_branches(s):
        y = s.start("tree-branches", "Part One", "More Branches", "The Family Tree")
        l, r = s.box(); cx = (l + r) / 2
        y -= 2
        y = s.para("Draw your own tree here, any shape you like. Include step-family, adoptive family, chosen family and anyone else who belongs.", "prompt", l, y, r - l) - 10
        s.c.setStrokeColor(LIGHT); s.c.setLineWidth(0.6); s.c.setDash(2, 3)
        s.c.roundRect(l, 1.0 * inch, r - l, y - 1.0 * inch, 10, stroke=1, fill=0)
        s.c.setDash()
        # faint trunk and roots as a starting point
        s.c.setStrokeColor(colors.HexColor("#c4c4c4")); s.c.setLineWidth(1.0)
        bx = cx; by = 1.5 * inch
        s.c.line(bx - 6, by, bx - 3, by + 60); s.c.line(bx + 6, by, bx + 3, by + 60)
        for dx in (-40, -20, 15, 38):
            s.c.line(bx, by, bx + dx, by - 22)

    def names_page(s):
        s.fields_page("names", "Part One", "Names and Nicknames", "The Family Tree",
                      ["Our family name", "What it means (if known)", "Where it comes from", "Other family names"],
                      prompt="Every name has a story: who you were named after, a nickname that stuck, a name that changed along the way.",
                      lines_after=0)
        l, r = s.box()
        # fields_page drew 4 fields starting at page_title bottom - 6, 30 pt apart
        y = H - 257.76 - 14 - 26
        y = s.section(l, r, y, "Nicknames and who gave them") - 8
        s.c.setFillColor(GREY); s.c.setFont("PlayfairSC", 8)
        midx = l + (r - l) * 0.36; m2 = l + (r - l) * 0.66
        s.c.drawString(l, y - 10, "NAME"); s.c.drawString(midx, y - 10, "NICKNAME"); s.c.drawString(m2, y - 10, "WHO GAVE IT")
        y -= 32
        for i in range(7):
            s.c.setStrokeColor(RULE); s.c.setLineWidth(0.6)
            s.c.line(l, y, r, y); y -= 24
        s.img("v-leaf", (l + r) / 2, y - 6, 0.9 * inch, 0.75 * inch)

    # ---------- profiles ----------
    def profile_a(s, mark, kicker, who, run):
        y = s.start(mark, kicker, who, run)
        l, r = s.box()
        y -= 4
        fw = 1.7 * inch
        s.photo_frame(r - fw, y - 2.0 * inch, r, y, "Photo")
        yy = y - 14
        for f in ["Full name", "Nickname", "Born", "Birthplace"]:
            s.field(l, r - fw - 14, yy, f); yy -= 32
        y = y - 2.0 * inch - 26
        for f in ["Grew up in", "Parents", "Brothers and sisters", "School days", "First job", "Later work"]:
            s.field(l, r, y, f); y -= 30
        y -= 4
        y = s.section(l, r, y, "What they were like") - 22
        s.rules(l, r, y, 4, gap=21)

    def profile_b(s, mark, kicker, who, run):
        s.prompt_lines(mark, kicker, who, run, [
            ("Favorite things: food, music, places, pastimes", 3),
            ("A story they loved to tell", 4),
            ("Something they taught me, or that I learned from them", 3),
            ("What I want to remember most", 3),
        ], vig=False)

    def build(s):
        s.half_title(); s.frontis(); s.title_page(); s.copyright(); s.belongs(); s.how_to(); s.contents(); s.welcome()

        # Part 1
        s.opener(1)
        s.chart_today(); s.chart_parents(); s.chart_elders(); s.chart_branches(); s.names_page()

        # Part 2 parents
        s.opener(2)
        s.profile_a("p1a", "Part Two", "Parent or Guardian", "The Ones Who Raised Us")
        s.profile_b("p1b", "Part Two", "Parent or Guardian", "The Ones Who Raised Us")
        s.profile_a("p2a", "Part Two", "Parent or Guardian", "The Ones Who Raised Us")
        s.profile_b("p2b", "Part Two", "Parent or Guardian", "The Ones Who Raised Us")
        s.prompt_lines("met", "Part Two", "How They Met", "The Ones Who Raised Us", [
            ("Where and when they met", 3),
            ("The story as they tell it", 5),
            ("Who introduced them, and what happened next", 4),
        ])
        s.fields_page("wedding", "Part Two", "The Day They Became a Family", "The Ones Who Raised Us",
                      ["Date", "Place", "Who was there", "What they wore", "The food", "The music", "A funny moment"],
                      prompt="A wedding, a promise, an adoption day or any day a family began.", lines_after=3)
        s.prompt_lines("home", "Part Two", "The Home They Made", "The Ones Who Raised Us", [
            ("The house or apartment, and what it was like inside", 4),
            ("Everyday routines: mornings, meals, bedtime", 4),
            ("The rules, and the ones that were happily broken", 3),
        ])
        s.prompt_lines("lessons", "Part Two", "Lessons They Passed On", "The Ones Who Raised Us", [
            ("Advice I still hear in their voice", 3),
            ("Something they did that I do now", 3),
            ("What I hope to pass on", 3),
        ])

        # Part 3 grandparents
        s.opener(3)
        for i in range(1, 5):
            s.profile_a(f"g{i}a", "Part Three", f"Grandparent or Elder {['One','Two','Three','Four'][i-1]}", "Grandparents and Elders")
            s.profile_b(f"g{i}b", "Part Three", f"Grandparent or Elder {['One','Two','Three','Four'][i-1]}", "Grandparents and Elders")
        s.prompt_lines("gp-home", "Part Three", "Their Kitchens and Homes", "Grandparents and Elders", [
            ("What their home looked like, and what it smelled like", 4),
            ("What they cooked best", 3),
            ("Where everyone sat", 3),
        ])
        s.prompt_lines("gp-stories", "Part Three", "Stories They Tell", "Grandparents and Elders", [
            ("A story from when they were young", 5),
            ("A saying they use all the time", 2),
            ("The best advice they ever gave", 3),
        ])

        # Part 4 earlier branches
        s.opener(4)
        s.cards_page("gg1", "Part Four", "Great-Grandparents", "Earlier Branches",
                     ["Great-grandparent", "Great-grandparent", "Great-grandparent", "Great-grandparent"],
                     ["Name", "Born", "Birthplace", "Work", "Married", "Remembered for"],
                     prompt="One side of the family.")
        s.cards_page("gg2", "Part Four", "Great-Grandparents", "Earlier Branches",
                     ["Great-grandparent", "Great-grandparent", "Great-grandparent", "Great-grandparent"],
                     ["Name", "Born", "Birthplace", "Work", "Married", "Remembered for"],
                     prompt="The other side of the family.")
        s.prompt_lines("came", "Part Four", "Where the Family Came From", "Earlier Branches", [
            ("Towns, regions or countries our family came from", 3),
            ("Why and when they moved", 4),
            ("Traditions, foods or words that came with them", 4),
        ])
        s.fields_page("journeys", "Part Four", "Journeys and New Homes", "Earlier Branches",
                      ["Who traveled", "From", "To", "Year", "How they traveled", "What they brought"],
                      lines_after=5)
        s.cards_page("work", "Part Four", "Work Through the Generations", "Earlier Branches",
                     ["Generation", "Generation", "Generation", "Generation"],
                     ["Who", "Work", "Where", "Years"],
                     prompt="Farms, shops, trades, kitchens, offices: the work that kept each generation going.")
        s.prompt_lines("namemean", "Part Four", "Family Names and Meanings", "Earlier Branches", [
            ("Surnames in our family and where they come from", 3),
            ("First names that repeat through the generations", 3),
            ("Names we have chosen for the next generation", 3),
        ])

        # Part 5 children
        s.opener(5)
        for i in range(1, 5):
            who = f"Child or Grandchild {['One','Two','Three','Four'][i-1]}"
            y = s.start(f"c{i}a", "Part Five", who, "Children and Grandchildren")
            l, r = s.box()
            y -= 4
            fw = 1.7 * inch
            s.photo_frame(r - fw, y - 2.0 * inch, r, y, "Photo")
            yy = y - 14
            for f in ["Name", "Born", "Birthplace", "Named after"]:
                s.field(l, r - fw - 14, yy, f); yy -= 32
            y = y - 2.0 * inch - 26
            for f in ["First word", "First steps", "Favorite toy", "Favorite book", "Best friend"]:
                s.field(l, r, y, f); y -= 30
            y -= 4
            y = s.section(l, r, y, "What makes them who they are") - 22
            s.rules(l, r, y, 4, gap=21)
            s.prompt_lines(f"c{i}b", "Part Five", who, "Children and Grandchildren", [
                ("Funny things they say and do", 3),
                ("What they dream of being", 2),
                ("A day with them I will never forget", 4),
                ("My wish for them", 2),
            ], vig=False)
        s.prompt_lines("youngest", "Part Five", "The Youngest Branches", "Children and Grandchildren", [
            ("New babies and new little ones", 4),
            ("What the children have taught the grown-ups", 4),
            ("Hopes for the youngest in our family", 3),
        ])

        # Part 6 wider family
        s.opener(6)
        s.cards_page("aunts", "Part Six", "Aunts and Uncles", "The Wider Family",
                     ["Aunt or uncle", "Aunt or uncle", "Aunt or uncle", "Aunt or uncle"],
                     ["Name", "Sibling of", "Lives in", "Remembered for"],
                     prompt="The brothers and sisters of our parents, and anyone who fills that role.")
        s.cards_page("cousins", "Part Six", "Cousins", "The Wider Family",
                     ["Cousins", "Cousins", "Cousins", "Cousins"],
                     ["Names", "Child of", "Lives in", "Favorite memory"],
                     prompt="One card per family of cousins.")
        s.prompt_lines("chosen", "Part Six", "Chosen Family", "The Wider Family", [
            ("Friends who became family, and how", 4),
            ("Neighbors, godparents and honorary grandparents", 4),
            ("What they mean to us", 3),
        ])
        s.cards_page("pets", "Part Six", "Family Pets", "The Wider Family",
                     ["Pet", "Pet", "Pet", "Pet"],
                     ["Name", "Kind", "Belonged to", "Best trick or habit"],
                     prompt="The animals who were part of the family.")

        # Part 7 places
        s.opener(7)
        s.cards_page("lived", "Part Seven", "Places We Have Lived", "Places",
                     ["Home", "Home", "Home", "Home"],
                     ["Address or town", "Years", "Who lived there", "Best memory"],
                     prompt="Every home leaves a mark.")
        s.prompt_lines("hometown", "Part Seven", "Hometowns", "Places", [
            ("The towns our family calls home", 3),
            ("The streets, shops and landmarks we remember", 4),
            ("What it was like to grow up there", 4),
        ])
        s.prompt_lines("return", "Part Seven", "Places We Return To", "Places", [
            ("The places our family goes back to, year after year", 4),
            ("Family vacations and road trips", 4),
            ("A place we would love to visit together", 2),
        ])
        y = s.start("map", "Part Seven", "A Map of Our Family", "Places")
        l, r = s.box()
        y -= 2
        y = s.para("Sketch a map: mark the towns, homes and places that matter to your family, and draw the roads between them.", "prompt", l, y, r - l) - 10
        s.c.setStrokeColor(LIGHT); s.c.setLineWidth(0.6); s.c.setDash(2, 3)
        s.c.roundRect(l, 1.0 * inch, r - l, y - 1.0 * inch, 10, stroke=1, fill=0)
        s.c.setDash()
        s.prompt_lines("porches", "Part Seven", "Kitchens, Porches and Gardens", "Places", [
            ("The kitchen where everyone gathered", 4),
            ("The porch, yard or garden", 4),
            ("A view we will always remember", 3),
        ])

        # Part 8 traditions
        s.opener(8)
        s.prompt_lines("gather", "Part Eight", "Family Gatherings", "Traditions", [
            ("When and where the family gathers", 3),
            ("Who always comes, and who always brings what", 4),
            ("The moment everyone looks forward to", 3),
        ])
        s.fields_page("celebrate", "Part Eight", "Celebrations Through the Year", "Traditions",
                      ["Spring", "Summer", "Autumn", "Winter", "Birthdays", "Other special days"],
                      prompt="How our family marks each season and celebration.", lines_after=4)
        s.prompt_lines("table", "Part Eight", "The Family Table", "Traditions", [
            ("Dishes that always appear on our table", 4),
            ("Who cooks them, and who taught them", 3),
            ("A recipe in our family's own words", 5),
        ])
        s.prompt_lines("sayings", "Part Eight", "Sayings and Songs", "Traditions", [
            ("Sayings our family repeats", 4),
            ("Songs we sing together", 3),
            ("Family jokes that never get old", 3),
        ])
        s.prompt_lines("games", "Part Eight", "Games and Pastimes", "Traditions", [
            ("Games we play together", 3),
            ("Hobbies passed down", 3),
            ("Sunday afternoons and rainy days", 3),
        ])
        s.prompt_lines("kindness", "Part Eight", "Small Kindnesses", "Traditions", [
            ("Ways our family looks after one another", 4),
            ("Traditions of helping neighbors and friends", 3),
            ("A kindness someone showed that we still remember", 3),
        ])

        # Part 9 stories
        s.opener(9)
        s.prompt_lines("story1", "Part Nine", "A Story Everyone Knows", "Stories We Tell", [
            ("The story, as it is usually told", 12),
        ])
        s.prompt_lines("story1b", "Part Nine", "A Story Everyone Knows", "Stories We Tell", [
            ("How the story continues", 6),
            ("Who tells it best, and how it changes each time", 3),
        ])
        s.prompt_lines("story2", "Part Nine", "Another Family Story", "Stories We Tell", [
            ("The story", 12),
        ])
        s.prompt_lines("story2b", "Part Nine", "Another Family Story", "Stories We Tell", [
            ("How the story continues", 6),
            ("Why this story matters to us", 3),
        ])
        s.cards_page("heirloom", "Part Nine", "Heirlooms and Treasures", "Stories We Tell",
                     ["Treasure", "Treasure", "Treasure", "Treasure"],
                     ["What it is", "Belonged to", "Kept by", "Its story"],
                     prompt="Objects that carry a family story: a quilt, a watch, a recipe box, a photograph.")
        y = s.start("photos", "Part Nine", "Photographs and Keepsakes", "Stories We Tell")
        l, r = s.box()
        y -= 4
        fw = (r - l - 16) / 2; fh = 2.3 * inch
        for row in range(2):
            for col in range(2):
                x0 = l + col * (fw + 16)
                top = y - row * (fh + 50)
                s.photo_frame(x0, top - fh, x0 + fw, top, "Photo")
                s.field(x0, x0 + fw, top - fh - 22, "Who, where, when", size=10)
        s.prompt_lines("traits", "Part Nine", "Family Traits", "Stories We Tell", [
            ("Looks that run in the family: eyes, smiles, hair", 3),
            ("Talents and habits passed down", 3),
            ("Who I take after, and how", 3),
        ])
        s.prompt_lines("ours", "Part Nine", "What Makes Our Family Ours", "Stories We Tell", [
            ("If our family were a tree, what kind would it be?", 2),
            ("What we are proud of", 4),
            ("What we would want others to know about us", 4),
        ])

        # Part 10 next generation
        s.opener(10)
        y = s.start("timeline", "Part Ten", "A Family Timeline", "For the Next Generation")
        l, r = s.box(); cx = (l + r) / 2
        y -= 4
        y = s.para("Write the year on the left and what happened on the right: births, moves, weddings, first days and big moments.", "prompt", l, y, r - l) - 16
        bottom = 1.0 * inch
        n = 12
        step = (y - bottom) / n
        lx = l + 0.9 * inch
        s.c.setStrokeColor(GREY); s.c.setLineWidth(0.8)
        s.c.line(lx, y + 6, lx, bottom)
        for i in range(n):
            yy = y - i * step - step / 2
            s.c.setFillColor(colors.white); s.c.setStrokeColor(INK); s.c.setLineWidth(0.7)
            s.c.circle(lx, yy, 4, stroke=1, fill=1)
            s.c.setStrokeColor(RULE); s.c.setLineWidth(0.6)
            s.c.line(l, yy - 4, lx - 12, yy - 4)
            s.c.line(lx + 12, yy - 4, r, yy - 4)
        for k in (1, 2):
            s.new(f"letter{k}")
            l, r = s.box()
            y = s.page_title("Part Ten", "A Letter to Those Who Come After" if k == 1 else "A Letter, Continued")
            s.running("For the Next Generation")
            y -= 6
            if k == 1:
                s.field(l, r, y, "Dear"); y -= 30
            n = int((y - 1.3 * inch) / 22) + 1
            s.rules(l, r, y, n, gap=22)
            if k == 2:
                s.field(r - 2.4 * inch, r, 0.98 * inch, "With love")
        s.prompt_lines("wishes", "Part Ten", "Wishes for the Next Generation", "For the Next Generation", [
            ("What I hope they will always know", 3),
            ("What I hope they will keep doing", 3),
            ("What I hope they will discover", 3),
        ])
        y = s.start("young", "Part Ten", "For the Youngest", "For the Next Generation")
        l, r = s.box()
        y -= 2
        y = s.para("A page for little ones to draw their family tree, their house or everyone they love.", "prompt", l, y, r - l) - 10
        s.c.setStrokeColor(GREY); s.c.setLineWidth(0.8)
        s.c.roundRect(l, 1.0 * inch, r - l, y - 1.0 * inch, 10, stroke=1, fill=0)

        # notes
        for k in range(1, 7):
            s.new("notes" if k == 1 else None)
            l, r = s.box()
            y = s.page_title("", "Notes" if k == 1 else "Notes")
            s.running("Notes")
            n = int((y - 1.0 * inch) / 22) + 1
            s.rules(l, r, y - 6, n, gap=22)

        s.thanks()
        s.new("end")  # final blank verso so the book ends on an even page
        s.c.showPage(); s.c.save()
        return s.page, s.marks

    def thanks(s):
        s.new("thanks")
        l, r = s.box(); cx = (l + r) / 2
        s.img("thanks", cx, H - 1.6 * inch, 3.2 * inch, 1.8 * inch)
        y = H - 3.8 * inch
        s.c.setFillColor(INK); s.c.setFont("PlayfairSC-B", 20); s.c.drawCentredString(cx, y, "Thank You")
        s.ornament(cx, y - 14)
        s.para("Thank you for filling these pages with your family's names, stories and traditions. "
               "We hope this tree keeps growing as it is passed from one branch of the family to the next.", "cit", l + 0.2 * inch, y - 32, r - l - 0.4 * inch)
        s.para("If you enjoyed it, a short review on Amazon helps other families find it, "
               "and it means a great deal to a small, independent author.", "cit", l + 0.2 * inch, y - 120, r - l - 0.4 * inch)
        s.c.setFont("PlayfairSC", 11); s.c.setFillColor(INK); s.c.drawCentredString(cx, y - 210, "BLAKE LA PIERRE")


CONTENTS = [
    ("How to Use This Book", "how-to"), ("Before You Begin", "welcome"),
    ("Part One \u00b7 The Family Tree", "opener-1"),
    ("Part Two \u00b7 The Ones Who Raised Us", "opener-2"),
    ("Part Three \u00b7 Grandparents and Elders", "opener-3"),
    ("Part Four \u00b7 Earlier Branches", "opener-4"),
    ("Part Five \u00b7 Children and Grandchildren", "opener-5"),
    ("Part Six \u00b7 The Wider Family", "opener-6"),
    ("Part Seven \u00b7 Places", "opener-7"),
    ("Part Eight \u00b7 Traditions", "opener-8"),
    ("Part Nine \u00b7 Stories We Tell", "opener-9"),
    ("Part Ten \u00b7 For the Next Generation", "opener-10"),
    ("Notes", "notes"), ("Thank You", "thanks"),
]

if __name__ == "__main__":
    b = Book(); pages, marks = b.build()
    orig = Book.contents
    def contents2(s):
        orig(s)
        l, r = s.box(); y = s.contents_y
        for name, key in CONTENTS:
            pg = marks.get(key, "")
            f, sz = "Crimson", 12.5
            s.c.setFont(f, sz); s.c.setFillColor(INK)
            s.c.drawString(l, y, name); s.c.drawRightString(r, y, str(pg))
            tw = pdfmetrics.stringWidth(name, f, sz)
            s.c.setStrokeColor(RULE); s.c.setDash(1, 3); s.c.line(l + tw + 6, y + 2, r - 20, y + 2); s.c.setDash()
            y -= 27
        s.img("v-acorn", (l + r) / 2, y - 4, 1.0 * inch, 0.85 * inch)
    Book.contents = contents2
    b = Book(); pages2, marks2 = b.build()
    assert pages == pages2 and marks == marks2
    json.dump({"pages": pages2, "marks": marks2, "trim": "6x9", "bleed": False, "ink": "black", "paper": "white"},
              open(os.path.join(ROOT, "build-info.json"), "w"), indent=1)
    print("pages", pages2)
    print(json.dumps(marks2))
