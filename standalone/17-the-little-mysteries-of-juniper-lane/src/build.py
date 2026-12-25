"""Build the 108-page 6x9 B&W KDP paperback interior for The Little Mysteries of Juniper Lane."""
import json
import os
import shutil
import sys

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cases import CASES, CAST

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

W, H = 6.0 * inch, 9.0 * inch
INNER = 0.75 * inch
OUTER = 0.58 * inch
TOP = 0.65 * inch
BOT = 0.60 * inch
TW = W - INNER - OUTER  # 4.67 in

INK = colors.black
DARK = colors.HexColor("#1c1c1c")
MID = colors.HexColor("#555555")
LIGHT = colors.HexColor("#aaaaaa")
FAINT = colors.HexColor("#e8e8e8")

TITLE = "THE LITTLE MYSTERIES OF JUNIPER LANE"
SUBTITLE = "36 Cozy Solve-It-Yourself Mini-Mysteries"
AUTHOR = "Blake La Pierre"

ST_BODY = ParagraphStyle(
    "body", fontName="Crimson", fontSize=10.6, leading=14.2,
    textColor=INK, alignment=TA_JUSTIFY, spaceAfter=5,
)
ST_BODY_L = ParagraphStyle(
    "bodyl", parent=ST_BODY, alignment=TA_LEFT,
)
ST_SMALL = ParagraphStyle(
    "small", fontName="Crimson", fontSize=9.4, leading=12.4,
    textColor=DARK, alignment=TA_LEFT,
)
ST_SUSPECT = ParagraphStyle(
    "suspect", fontName="Crimson", fontSize=9.8, leading=12.8,
    textColor=INK, alignment=TA_LEFT,
)
ST_HINT = ParagraphStyle(
    "hint", fontName="Crimson", fontSize=10.0, leading=13.4,
    textColor=INK, alignment=TA_LEFT,
)
ST_SOL = ParagraphStyle(
    "sol", fontName="Crimson", fontSize=10.2, leading=13.8,
    textColor=INK, alignment=TA_JUSTIFY,
)


def left_x(p):
    return INNER if p % 2 == 1 else OUTER


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Book:
    def __init__(self, out_path):
        self.c = canvas.Canvas(out_path, pagesize=(W, H), initialFontName="Crimson")
        self.c.setTitle("The Little Mysteries of Juniper Lane")
        self.c.setAuthor(AUTHOR)
        self.p = 0

    def page(self, kind="normal", running=""):
        if self.p:
            self.c.showPage()
        self.p += 1
        c = self.c
        x = left_x(self.p)
        if kind in ("title", "copyright", "blank"):
            return x
        c.saveState()
        c.setFont("Crimson", 9)
        c.setFillColor(MID)
        c.drawCentredString(x + TW / 2, 0.38 * inch, str(self.p))
        if kind == "normal":
            c.setFont("PlayfairSC", 7.2)
            if self.p % 2 == 0:
                c.drawString(x, H - 0.42 * inch, TITLE)
            else:
                c.drawRightString(x + TW, H - 0.42 * inch, running)
        c.restoreState()
        return x

    def draw_img(self, name, x, y, w, h):
        path = os.path.join(ROOT, "illustrations", name)
        self.c.drawImage(path, x, y, width=w, height=h, preserveAspectRatio=True, mask="auto")

    def draw_para(self, html, style, x, ytop, width):
        p = Paragraph(html, style)
        _, ph = p.wrap(width, 1000)
        p.drawOn(self.c, x, ytop - ph)
        return ytop - ph

    def build_front_matter(self):
        c = self.c
        # p1: Title page (R)
        x = self.page("title")
        cx = x + TW / 2
        c.setFillColor(DARK)
        c.setFont("PlayfairSC", 11)
        c.drawCentredString(cx, H - 1.45 * inch, "THE LITTLE MYSTERIES OF")
        c.setFont("PlayfairSC-B", 25)
        c.drawCentredString(cx, H - 1.92 * inch, "JUNIPER LANE")
        c.setStrokeColor(MID)
        c.setLineWidth(0.7)
        c.line(cx - 1.3 * inch, H - 2.12 * inch, cx + 1.3 * inch, H - 2.12 * inch)
        c.setFont("Crimson-I", 12.5)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 2.42 * inch, SUBTITLE)
        self.draw_img("title-vignette.png", cx - 1.3 * inch, H - 4.45 * inch, 2.6 * inch, 1.35 * inch)
        c.setFont("Crimson-I", 10.5)
        c.setFillColor(MID)
        c.drawCentredString(cx, 1.75 * inch, "A Cozy Market-Town Puzzle Book")
        c.setFont("PlayfairSC-B", 13)
        c.setFillColor(DARK)
        c.drawCentredString(cx, 1.35 * inch, AUTHOR.upper())

        # p2: Copyright page (L)
        x = self.page("copyright")
        y = 3.1 * inch
        lines = [
            "<b>The Little Mysteries of Juniper Lane</b>",
            "<i>36 Cozy Solve-It-Yourself Mini-Mysteries</i>",
            "",
            "Copyright &copy; 2026 Blake La Pierre. All rights reserved.",
            "",
            "No part of this book may be reproduced or transmitted in any form without written permission from the author, except for brief quotations in reviews.",
            "",
            "Juniper Lane and its villagers are works of fiction. Every mystery in this book is cozy, non-violent, and fairly solvable from the clues on the page.",
            "",
            "First Paperback Edition &middot; 2026",
            "Printed on demand.",
        ]
        for ln in lines:
            if not ln:
                y -= 8
            else:
                y = self.draw_para(ln, ST_SMALL, x, y, TW) - 2

        # p3: Welcome & How to Solve (R)
        x = self.page("opener")
        y = H - TOP
        c.setFont("PlayfairSC-B", 16)
        c.setFillColor(DARK)
        c.drawString(x, y - 14, "Welcome to Juniper Lane")
        c.setStrokeColor(MID)
        c.setLineWidth(0.6)
        c.line(x, y - 22, x + TW, y - 22)
        y -= 38
        intro = [
            "Pour a cup of tea, find a pencil, and step onto the cobbles of Juniper Lane—a quiet inland market town where everyone knows their neighbours, the clocktower chimes the hour, and small everyday puzzles have a habit of popping up between the bakery and the bookshop.",
            "Every mystery in this book is <b>completely cozy and non-violent</b>: a vanished tin of scones, a borrowed ribbon, a swapped jar of jam, or a friendly surprise left on a doorstep. Most importantly, every single case has <b>one fair, logical answer</b> hidden right in the text.",
            "<b>The Five Kinds of Mysteries You Will Meet:</b>",
            "&bull; <b>Who knew the secret?</b> Someone lets slip a detail they could only know if they peeked or took it.",
            "&bull; <b>What's wrong with this story?</b> One neighbour's alibi clashes with a plain fact established in the scene.",
            "&bull; <b>Who took it?</b> Combine timing and physical traces—flour, moss, paint, or thread—to eliminate every suspect but one.",
            "&bull; <b>Who's fibbing?</b> Test each suspect against the statements to see which single answer makes the logic hold.",
            "&bull; <b>Who could reach it?</b> Match keys, ladders, skills, and schedules to find the only neighbour with both means and opportunity.",
            "<b>How to Play:</b> Read each two-page spread slowly. Use the <b>Detective's Notes</b> box on the right-hand page to cross off suspects or jot down clues. If you want a gentle nudge, turn to the <b>Hints</b> on page 81 before checking the <b>Full Solutions</b> on page 89.",
        ]
        for para in intro:
            y = self.draw_para(para, ST_BODY, x, y, TW) - 6
        assert y > BOT, f"Welcome page overflow: {y}"

        # p4: Cast of Juniper Lane (L)
        x = self.page("normal", "CAST OF JUNIPER LANE")
        y = H - TOP
        c.setFont("PlayfairSC-B", 15)
        c.setFillColor(DARK)
        c.drawString(x, y - 13, "Cast of Juniper Lane")
        c.setStrokeColor(MID)
        c.setLineWidth(0.6)
        c.line(x, y - 20, x + TW, y - 20)
        y -= 32
        for name, shop, desc in CAST:
            html = f"<b>{esc(name)}</b> &mdash; <i>{esc(shop)}</i>. {esc(desc)}"
            y = self.draw_para(html, ST_SMALL, x, y, TW) - 6.5
        assert y > BOT, f"Cast page overflow: {y}"

        # p5: Map of Juniper Lane (R)
        x = self.page("normal", "MAP OF JUNIPER LANE")
        y = H - TOP
        c.setFont("PlayfairSC-B", 15)
        c.setFillColor(DARK)
        c.drawString(x, y - 13, "Around Juniper Lane")
        c.setStrokeColor(MID)
        c.setLineWidth(0.6)
        c.line(x, y - 20, x + TW, y - 20)
        self.draw_img("lane-map.png", x + (TW - 4.4 * inch) / 2, H - TOP - 5.35 * inch, 4.4 * inch, 4.9 * inch)
        cap = (
            "<i>From Finch's Stationery &amp; Bookshop and the Market Square Clocktower down to Willow Green "
            "and Millbrook Footbridge, every shop and footpath in Juniper Lane lies within an easy five-minute stroll.</i>"
        )
        self.draw_para(cap, ST_SMALL, x, H - TOP - 5.55 * inch, TW)

        # p6: Table of Cases (L)
        x = self.page("normal", "CONTENTS")
        y = H - TOP
        c.setFont("PlayfairSC-B", 15)
        c.setFillColor(DARK)
        c.drawString(x, y - 13, "Table of Cases")
        c.setStrokeColor(MID)
        c.setLineWidth(0.6)
        c.line(x, y - 20, x + TW, y - 20)
        col_w = (TW - 0.22 * inch) / 2
        seasons_order = ["Spring", "Summer", "Autumn", "Winter"]
        col_x = [x, x + col_w + 0.22 * inch]
        for ci, pair in enumerate([(seasons_order[0], seasons_order[1]), (seasons_order[2], seasons_order[3])]):
            cy = y - 34
            for season in pair:
                c.setFont("PlayfairSC-B", 9.5)
                c.setFillColor(DARK)
                c.drawString(col_x[ci], cy, season.upper())
                cy -= 13
                for case in [k for k in CASES if k["season"] == season]:
                    pg = 8 + (case["number"] - 1) * 2
                    c.setFont("Plex-M", 7.8)
                    c.setFillColor(MID)
                    c.drawString(col_x[ci], cy, f"{case['number']:02d}.")
                    c.setFont("Crimson", 8.5)
                    c.setFillColor(INK)
                    c.drawString(col_x[ci] + 15, cy, case["title"])
                    c.setFont("Plex", 7.8)
                    c.setFillColor(MID)
                    c.drawRightString(col_x[ci] + col_w, cy, str(pg))
                    cy -= 12.2
                cy -= 8
        # Back-matter index strip
        iy = BOT + 0.48 * inch
        c.setStrokeColor(LIGHT)
        c.setLineWidth(0.5)
        c.line(x, iy + 18, x + TW, iy + 18)
        c.setFont("PlayfairSC", 8.5)
        c.setFillColor(DARK)
        c.drawString(x, iy + 4, "HINTS  ..................................  p. 81")
        c.drawRightString(x + TW, iy + 4, "FULL SOLUTIONS  .........................  p. 89")
        c.drawString(x, iy - 10, "ALSO BY BLAKE LA PIERRE  .............  p. 108")

        # p7: Section Opener — The Cases (R)
        x = self.page("opener")
        cx = x + TW / 2
        c.setFont("PlayfairSC", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 2.35 * inch, "PART ONE")
        c.setFont("PlayfairSC-B", 21)
        c.setFillColor(DARK)
        c.drawCentredString(cx, H - 2.80 * inch, "THE 36 CASES")
        c.setStrokeColor(MID)
        c.setLineWidth(0.7)
        c.line(cx - 1.1 * inch, H - 3.00 * inch, cx + 1.1 * inch, H - 3.00 * inch)
        self.draw_img("opener-cases.png", cx - 1.7 * inch, H - 5.25 * inch, 3.4 * inch, 1.85 * inch)
        c.setFont("Crimson-I", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 5.65 * inch, "Spring · Summer · Autumn · Winter")
        c.drawCentredString(cx, H - 5.90 * inch, "Every case sits across two facing pages.")

    def build_cases(self):
        c = self.c
        for case in CASES:
            n = case["number"]
            # LEFT PAGE (even)
            x = self.page("normal", f"CASE {n:02d} · {case['season'].upper()}")
            assert self.p % 2 == 0, f"Case {n} must start on even page, got {self.p}"
            y = H - TOP

            # Header
            c.setFont("Plex-M", 8.5)
            c.setFillColor(MID)
            c.drawString(x, y - 9, f"CASE {n:02d}  ·  {case['season'].upper()}  ·  {case['kind'].upper()}")
            c.setFont("PlayfairSC-B", 15.5)
            c.setFillColor(DARK)
            c.drawString(x, y - 28, case["title"])
            c.setStrokeColor(MID)
            c.setLineWidth(0.6)
            c.line(x, y - 35, x + TW, y - 35)

            # B&W Scene Illustration
            img_h = 1.45 * inch
            img_w = 4.50 * inch
            self.draw_img(f"case-{n:02d}.png", x + (TW - img_w) / 2, y - 42 - img_h, img_w, img_h)
            y = y - 42 - img_h - 14

            # Flow story paragraphs: fill left page cleanly, overflow remaining to right page
            paras = case["story"]
            left_done = 0
            for idx, para in enumerate(paras):
                p = Paragraph(esc(para), ST_BODY)
                _, ph = p.wrap(TW, 1000)
                if y - ph < BOT + 0.08 * inch:
                    break
                p.drawOn(c, x, y - ph)
                y -= ph + 5.5
                left_done = idx + 1

            # RIGHT PAGE (odd)
            x = self.page("normal", f"CASE {n:02d} · {case['title'].upper()}")
            assert self.p % 2 == 1
            y = H - TOP - 4

            for para in paras[left_done:]:
                y = self.draw_para(esc(para), ST_BODY, x, y, TW) - 5.5

            y -= 6
            # Suspects box
            c.setFont("PlayfairSC-B", 9.5)
            c.setFillColor(DARK)
            c.drawString(x, y - 9, "THE SUSPECTS")
            c.setStrokeColor(MID)
            c.setLineWidth(0.5)
            c.line(x, y - 13, x + TW, y - 13)
            y -= 20
            for sname, sdesc in case["suspects"]:
                # Checkbox + suspect name & role
                c.setStrokeColor(DARK)
                c.setLineWidth(0.6)
                c.rect(x + 2, y - 9, 8, 8, stroke=1, fill=0)
                html = f"<b>{esc(sname)}</b> &mdash; {esc(sdesc)}"
                y = self.draw_para(html, ST_SUSPECT, x + 15, y, TW - 15) - 3.5

            y -= 8
            # "Can You Solve It?" pause banner
            p_hook = Paragraph(f"<b>Can You Solve It?</b> &nbsp;<i>{esc(case['hook'])}</i>", ST_SUSPECT)
            _, hh = p_hook.wrap(TW - 18, 1000)
            box_h = hh + 14
            c.setFillColor(FAINT)
            c.setStrokeColor(DARK)
            c.setLineWidth(0.8)
            c.roundRect(x, y - box_h, TW, box_h, 4, stroke=1, fill=1)
            p_hook.drawOn(c, x + 9, y - box_h + 7)
            y -= box_h + 12

            # Detective's Notes box (fills remaining space down to BOT)
            min_notes_h = 1.05 * inch
            assert y - min_notes_h >= BOT, f"Case {n} ({case['title']}) right-page overflow: y={y:.1f}, BOT={BOT:.1f}"
            notes_h = min(3.45 * inch, y - BOT)
            c.setStrokeColor(MID)
            c.setLineWidth(0.6)
            c.rect(x, y - notes_h, TW, notes_h, stroke=1, fill=0)
            c.setFont("PlayfairSC", 8.0)
            c.setFillColor(MID)
            c.drawString(x + 8, y - 13, "DETECTIVE'S NOTES")
            c.setFont("Plex", 7.2)
            c.drawRightString(x + TW - 8, y - 13, f"Hint: p. {82 + (n - 1) // 6}  ·  Solution: p. {90 + (n - 1) // 2}")
            # Ruled lines inside notes box
            ly = y - 28
            c.setStrokeColor(LIGHT)
            c.setLineWidth(0.35)
            c.setDash(1, 2)
            while ly > y - notes_h + 28:
                c.line(x + 8, ly, x + TW - 8, ly)
                ly -= 18
            c.setDash()
            c.setFont("PlayfairSC-B", 8.5)
            c.setFillColor(DARK)
            c.drawString(x + 8, y - notes_h + 10, "MY GUESS:")
            c.setStrokeColor(MID)
            c.setLineWidth(0.5)
            c.line(x + 68, y - notes_h + 9, x + TW - 8, y - notes_h + 9)

    def build_back_matter(self):
        c = self.c
        # p80: Pause page (L)
        x = self.page("blank")
        cx = x + TW / 2
        c.setFont("Crimson-I", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H / 2 + 10, "Pause before turning the page—")
        c.drawCentredString(cx, H / 2 - 8, "the Hints section begins on the right.")

        # p81: Hints Opener (R)
        x = self.page("opener")
        assert self.p == 81
        cx = x + TW / 2
        c.setFont("PlayfairSC", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 2.35 * inch, "PART TWO")
        c.setFont("PlayfairSC-B", 21)
        c.setFillColor(DARK)
        c.drawCentredString(cx, H - 2.80 * inch, "HINTS")
        c.setStrokeColor(MID)
        c.setLineWidth(0.7)
        c.line(cx - 0.9 * inch, H - 3.00 * inch, cx + 0.9 * inch, H - 3.00 * inch)
        self.draw_img("opener-hints.png", cx - 1.4 * inch, H - 4.95 * inch, 2.8 * inch, 1.45 * inch)
        c.setFont("Crimson-I", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 5.35 * inch, "A gentle nudge for each case, without spoiling the culprit.")

        # pp 82-87: 6 hints per page = 6 pages
        for pi in range(6):
            chunk = CASES[pi * 6:(pi + 1) * 6]
            x = self.page("normal", "HINTS")
            y = H - TOP
            c.setFont("PlayfairSC-B", 13)
            c.setFillColor(DARK)
            c.drawString(x, y - 12, f"Hints: Cases {chunk[0]['number']}–{chunk[-1]['number']}")
            c.setStrokeColor(MID)
            c.setLineWidth(0.5)
            c.line(x, y - 19, x + TW, y - 19)
            y -= 34
            for case in chunk:
                html = f"<b>Case {case['number']:02d} &mdash; {esc(case['title'])}:</b> {esc(case['hint'])}"
                y = self.draw_para(html, ST_HINT, x, y, TW) - 16
                c.setStrokeColor(FAINT)
                c.setLineWidth(0.5)
                c.line(x, y + 8, x + TW, y + 8)
            assert y > BOT, f"Hints page {self.p} overflow"

        # p88: Pause page before Solutions (L)
        x = self.page("blank")
        assert self.p == 88
        cx = x + TW / 2
        c.setFont("Crimson-I", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H / 2 + 10, "Ready to check your deductions?")
        c.drawCentredString(cx, H / 2 - 8, "Full Solutions begin on the next page.")

        # p89: Solutions Opener (R)
        x = self.page("opener")
        assert self.p == 89
        cx = x + TW / 2
        c.setFont("PlayfairSC", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 2.35 * inch, "PART THREE")
        c.setFont("PlayfairSC-B", 21)
        c.setFillColor(DARK)
        c.drawCentredString(cx, H - 2.80 * inch, "FULL SOLUTIONS")
        c.setStrokeColor(MID)
        c.setLineWidth(0.7)
        c.line(cx - 1.1 * inch, H - 3.00 * inch, cx + 1.1 * inch, H - 3.00 * inch)
        self.draw_img("opener-solutions.png", cx - 1.4 * inch, H - 4.95 * inch, 2.8 * inch, 1.45 * inch)
        c.setFont("Crimson-I", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 5.35 * inch, "Every culprit revealed, with the full logical walkthrough.")

        # pp 90-107: 2 solutions per page = 18 pages
        for pi in range(18):
            pair = CASES[pi * 2:(pi + 1) * 2]
            x = self.page("normal", "FULL SOLUTIONS")
            y = H - TOP - 4
            for idx, case in enumerate(pair):
                c.setFont("Plex-M", 8.2)
                c.setFillColor(MID)
                c.drawString(x, y - 8, f"CASE {case['number']:02d}  ·  {case['season'].upper()}  ·  {case['kind'].upper()}")
                c.setFont("PlayfairSC-B", 13)
                c.setFillColor(DARK)
                c.drawString(x, y - 24, case["title"])
                c.setStrokeColor(MID)
                c.setLineWidth(0.5)
                c.line(x, y - 30, x + TW, y - 30)
                y -= 40
                ans_html = f"<b>Answer: {esc(case['answer'])}</b>"
                y = self.draw_para(ans_html, ST_SOL, x, y, TW) - 6
                y = self.draw_para(esc(case["solution"]), ST_SOL, x, y, TW) - 20
                if idx == 0:
                    c.setStrokeColor(LIGHT)
                    c.setLineWidth(0.5)
                    c.setDash(2, 2)
                    c.line(x, y + 6, x + TW, y + 6)
                    c.setDash()
                    y = min(y - 8, H / 2 - 4)
            assert y > BOT, f"Solutions page {self.p} overflow"

        # p108: Thank You & Also by Blake La Pierre (L)
        x = self.page("opener")
        assert self.p == 108, f"Expected 108 pages, got {self.p}"
        cx = x + TW / 2
        y = H - TOP - 10
        c.setFont("PlayfairSC-B", 16)
        c.setFillColor(DARK)
        c.drawCentredString(cx, y - 10, "Thank You for Visiting Juniper Lane")
        c.setStrokeColor(MID)
        c.setLineWidth(0.6)
        c.line(cx - 1.2 * inch, y - 20, cx + 1.2 * inch, y - 20)
        y -= 36
        ty = (
            "Thank you for spending a few quiet hours solving mysteries with Clara Finch and her neighbours. "
            "If you enjoyed this book, a brief review on Amazon helps other cozy-mystery readers find Juniper Lane."
        )
        y = self.draw_para(ty, ST_BODY, x, y, TW) - 18
        self.draw_img("endpiece.png", cx - 1.3 * inch, y - 1.35 * inch, 2.6 * inch, 1.35 * inch)
        y -= 1.65 * inch

        c.setFont("PlayfairSC-B", 12)
        c.setFillColor(DARK)
        c.drawCentredString(cx, y, "Also by Blake La Pierre")
        c.setStrokeColor(LIGHT)
        c.setLineWidth(0.5)
        c.line(cx - 1.0 * inch, y - 8, cx + 1.0 * inch, y - 8)
        y -= 24
        other_books = [
            "<b>Tea and Clues at Tidewhistle Cove</b> &mdash; 30 cozy seaside mini-mysteries",
            "<b>The Backseat Detectives</b> &mdash; Cozy family road-trip mysteries to solve aloud",
            "<b>Three Clues by Candlelight</b> &mdash; Short fireside logic mysteries",
            "<b>The Quiet Hour Acrostics</b> &mdash; 50 cozy crostic puzzles with little stories of home",
            "<b>Window Seat Codewords</b> &mdash; 100 relaxing codeword puzzles for adults",
            "<b>Thimble Hill Word Search Mysteries</b> &mdash; Cozy village word searches with hidden clues",
            "<b>The Frostwood Puzzle Series</b> &mdash; 20 winter logic-puzzle books set in snowed-in Frostwood",
        ]
        for b in other_books:
            y = self.draw_para("&bull; " + b, ST_SMALL, x + 0.1 * inch, y, TW - 0.2 * inch) - 5.5
        assert y > BOT, f"Thank-you page overflow: {y}"

    def save(self):
        self.c.showPage()
        self.c.save()
        return self.p


def main():
    out = os.path.join(ROOT, "the-little-mysteries-of-juniper-lane-interior.pdf")
    phone = os.path.join(ROOT, "interior-the-little-mysteries-of-juniper-lane.pdf")
    book = Book(out)
    book.build_front_matter()
    book.build_cases()
    book.build_back_matter()
    pages = book.save()
    shutil.copyfile(out, phone)
    info = {
        "title": "The Little Mysteries of Juniper Lane",
        "subtitle": SUBTITLE,
        "author": AUTHOR,
        "pages": pages,
        "trim_in": [6.0, 9.0],
        "bleed_in": 0.0,
        "paper": "white",
        "interior": "B&W",
        "cases": len(CASES),
    }
    json.dump(info, open(os.path.join(ROOT, "build-info.json"), "w"), indent=2)
    print(f"Built interior PDF: {pages} pages -> {out}")
    print(f"Phone copy -> {phone}")


if __name__ == "__main__":
    main()
