"""Builds the 110-page 6x9 interior PDF for Something Doesn't Add Up (B&W on white paper, no bleed, mirrored margins).
Writes:
  ../something-doesnt-add-up-interior.pdf
  ../interior-something-doesnt-add-up.pdf (phone copy, identical bytes)
  ../build-info.json
"""
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

from puzzles import EXAMPLE, SECTIONS, ALL_PUZZLES

G = "/usr/share/fonts/truetype/sand-box/google/"
for n, p in [
    ("Crimson", "Crimson Text/CrimsonText-Regular.ttf"),
    ("Crimson-I", "Crimson Text/CrimsonText-Italic.ttf"),
    ("Crimson-B", "Crimson Text/CrimsonText-Bold.ttf"),
    ("Crimson-BI", "Crimson Text/CrimsonText-BoldItalic.ttf"),
    ("PlayfairSC", "Playfair Display SC/PlayfairDisplaySC-Regular.ttf"),
    ("PlayfairSC-B", "Playfair Display SC/PlayfairDisplaySC-Bold.ttf"),
    ("Plex", "IBM Plex Sans Condensed/IBMPlexSansCondensed-Regular.ttf"),
    ("Plex-M", "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf"),
]:
    pdfmetrics.registerFont(TTFont(n, G + p))
addMapping("Crimson", 0, 0, "Crimson")
addMapping("Crimson", 0, 1, "Crimson-I")
addMapping("Crimson", 1, 0, "Crimson-B")
addMapping("Crimson", 1, 1, "Crimson-BI")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
ILL = os.path.join(ROOT, "illustrations")

W, H = 6.0 * inch, 9.0 * inch
M_IN = 0.65 * inch
M_OUT = 0.55 * inch
M_TOP = 0.55 * inch
M_BOT = 0.55 * inch

INK = colors.HexColor("#141414")
MID = colors.HexColor("#555555")
SOFT = colors.HexColor("#888888")
RULE = colors.HexColor("#bbbbbb")
PALE = colors.HexColor("#f2f2f2")

ST_BODY = ParagraphStyle("body", fontName="Crimson", fontSize=11, leading=15, textColor=INK, alignment=TA_LEFT)
ST_STORY = ParagraphStyle("story", fontName="Crimson", fontSize=11.2, leading=15.2, textColor=INK, alignment=TA_JUSTIFY)
ST_STMT = ParagraphStyle("stmt", fontName="Crimson", fontSize=10.5, leading=13.8, textColor=INK, alignment=TA_LEFT)
ST_SOL = ParagraphStyle("sol", fontName="Crimson", fontSize=9.6, leading=12.6, textColor=INK, alignment=TA_LEFT)
ST_SMALL = ParagraphStyle("small", fontName="Crimson", fontSize=9.5, leading=13, textColor=MID, alignment=TA_LEFT)

def margins(pno):
    # Odd = right-hand page (gutter on left); Even = left-hand page (gutter on right)
    if pno % 2 == 1:
        return M_IN, W - M_OUT
    return M_OUT, W - M_IN

def draw_header_footer(c, pno, running=None, show_num=True):
    x0, x1 = margins(pno)
    cx = (x0 + x1) / 2
    if running:
        c.setFont("Plex", 8)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 0.36 * inch, running.upper())
        c.setStrokeColor(RULE)
        c.setLineWidth(0.5)
        c.line(x0, H - 0.44 * inch, x1, H - 0.44 * inch)
    if show_num:
        c.setFont("Crimson", 9.5)
        c.setFillColor(MID)
        c.drawCentredString(cx, 0.32 * inch, str(pno))

def draw_para(c, html, style, x, y_top, width):
    p = Paragraph(html, style)
    w, h = p.wrap(width, 10 * inch)
    p.drawOn(c, x, y_top - h)
    return h

def build():
    out_main = os.path.join(ROOT, "something-doesnt-add-up-interior.pdf")
    out_phone = os.path.join(ROOT, "interior-something-doesnt-add-up.pdf")
    c = canvas.Canvas(out_main, pagesize=(W, H))
    c.setTitle("Something Doesn't Add Up: 40 Cozy Spot-the-Clue Picture Mysteries")
    c.setAuthor("Blake La Pierre")

    pno = 0
    def next_page():
        nonlocal pno
        if pno > 0:
            c.showPage()
        pno += 1
        return pno, margins(pno)

    # ---------------- Page 1 (R): Title Page
    p, (x0, x1) = next_page()
    cx = (x0 + x1) / 2
    c.setStrokeColor(INK)
    c.setLineWidth(1.2)
    c.rect(x0 + 6, M_BOT + 6, (x1 - x0) - 12, H - M_TOP - M_BOT - 12)
    c.setLineWidth(0.5)
    c.rect(x0 + 11, M_BOT + 11, (x1 - x0) - 22, H - M_TOP - M_BOT - 22)

    c.setFont("PlayfairSC-B", 24)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 1.85 * inch, "Something Doesn't")
    c.drawCentredString(cx, H - 2.30 * inch, "Add Up")

    c.setLineWidth(0.8)
    c.line(cx - 1.1 * inch, H - 2.55 * inch, cx + 1.1 * inch, H - 2.55 * inch)

    c.setFont("Crimson-I", 13)
    c.setFillColor(MID)
    c.drawCentredString(cx, H - 2.88 * inch, "40 Cozy Spot-the-Clue Picture Mysteries")

    c.drawImage(os.path.join(ILL, "vig-title.png"), cx - 1.45 * inch, H - 5.55 * inch, 2.9 * inch, 2.18 * inch, preserveAspectRatio=True)

    c.setFont("Crimson", 11)
    c.setFillColor(MID)
    c.drawCentredString(cx, 1.95 * inch, "Look closely. One tiny detail gives the fibber away.")

    c.setFont("PlayfairSC", 14)
    c.setFillColor(INK)
    c.drawCentredString(cx, 1.25 * inch, "Blake La Pierre")

    # ---------------- Page 2 (L): Copyright
    p, (x0, x1) = next_page()
    y = 2.6 * inch
    lines = [
        "<b>Something Doesn't Add Up: 40 Cozy Spot-the-Clue Picture Mysteries</b>",
        "Copyright © 2026 Blake La Pierre. All rights reserved.",
        "No part of this book may be reproduced in any form without written permission from the author, except for brief quotations in reviews.",
        "This is a work of cozy puzzle fiction. All characters, shops, and small-town mishaps are entirely imaginary.",
        "Every mystery in this book has been verified to contain exactly one contradicting visual detail and one fair solution.",
        "First Paperback Edition · Printed on white paper · 6 × 9 in",
    ]
    for ln in lines:
        h = draw_para(c, ln, ST_SMALL, x0, y, x1 - x0)
        y -= h + 8

    # ---------------- Page 3 (R): Welcome & Table of Contents
    p, (x0, x1) = next_page()
    cx = (x0 + x1) / 2
    draw_header_footer(c, p, show_num=True)
    c.setFont("PlayfairSC-B", 18)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 1.15 * inch, "Welcome, Detective")
    y = H - 1.55 * inch
    y -= draw_para(c, (
        "Every mystery in this book begins with a small, cozy puzzle — a missing slice of cherry pie, "
        "a forgotten garden gate, a switched umbrella, or a midnight snack gone astray. Nobody is harmed, "
        "and nobody gets away with a tall tale for long."
    ), ST_BODY, x0, y, x1 - x0) + 10
    y -= draw_para(c, (
        "Read the short story and the suspects' statements on the left page, then study the illustration on "
        "the right page. <b>Exactly one suspect is fibbing</b>, and one unmistakable detail in the picture "
        "proves it."
    ), ST_BODY, x0, y, x1 - x0) + 24

    c.setFont("PlayfairSC-B", 13)
    c.drawString(x0, y, "Contents")
    y -= 8
    c.setStrokeColor(INK)
    c.setLineWidth(0.7)
    c.line(x0, y, x1, y)
    y -= 18

    toc = [
        ("How to Play & Detective Tips", "4"),
        ("Worked Example: The Missing Blueberry Scone", "5"),
        ("Detective's Case Log", "6"),
        ("Section I · Morning Errands (Gentle · Mysteries 1–10)", "7"),
        ("Section II · Around the Neighborhood (Steady · Mysteries 11–20)", "29"),
        ("Section III · Afternoon Gatherings (Tricky · Mysteries 21–30)", "51"),
        ("Section IV · Quiet Evenings (Sharp-Eyed · Mysteries 31–40)", "73"),
        ("Solutions (with Circled Clues)", "95"),
    ]
    for label, pg in toc:
        c.setFont("Crimson", 11)
        c.setFillColor(INK)
        c.drawString(x0, y, label)
        c.setFont("Crimson-B", 11)
        c.drawRightString(x1, y, pg)
        c.setStrokeColor(RULE)
        c.setLineWidth(0.3)
        c.line(x0, y - 4, x1, y - 4)
        y -= 24

    # ---------------- Page 4 (L): How to Play
    p, (x0, x1) = next_page()
    cx = (x0 + x1) / 2
    draw_header_footer(c, p, "How to Play")
    c.setFont("PlayfairSC-B", 17)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 1.1 * inch, "How to Solve Each Mystery")
    y = H - 1.55 * inch
    steps = [
        ("1. Read the scene.", "Each left-hand page introduces a small cozy mishap and three to five neighbors who were nearby."),
        ("2. Check every statement against the picture.", "Every honest suspect mentions something you can actually confirm in the drawing on the right-hand page."),
        ("3. Spot what doesn't add up.", "One suspect makes a claim that directly contradicts what is drawn — a clock showing the wrong hour, dry pavement after claimed rain, an unstamped letter, or a flat tire."),
        ("4. Circle the clue and name the fibber.", "Use a pencil right on the illustration to circle the giveaway detail, then write the culprit's name in the box at the bottom of the left page."),
        ("5. Check the Solutions at the back.", "Starting on page 95, every mystery has a smaller copy of its scene with the giveaway detail circled and a one-line explanation."),
    ]
    for head, body in steps:
        h = draw_para(c, f"<b>{head}</b> {body}", ST_BODY, x0, y, x1 - x0)
        y -= h + 12

    y -= 10
    c.setFillColor(PALE)
    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.roundRect(x0, y - 1.55 * inch, x1 - x0, 1.55 * inch, 6, fill=1, stroke=1)
    ty = y - 14
    c.setFont("PlayfairSC-B", 11)
    c.setFillColor(INK)
    c.drawString(x0 + 12, ty, "Sharp-Eyed Detective Tips")
    ty -= 16
    tips = [
        "• Check clocks, calendars, thermometers, and shop signs first — numbers never lie.",
        "• Look out the window or at the sky: weather and time of day catch many fibbers.",
        "• Notice small states: steam vs. cold, open vs. closed, dry vs. puddled, intact vs. cracked.",
        "• In Sections III and IV, four suspects may all be right — verify each one to isolate the fib!",
    ]
    for tip in tips:
        h = draw_para(c, tip, ST_SMALL, x0 + 12, ty, (x1 - x0) - 24)
        ty -= h + 4

    # ---------------- Page 5 (R): Worked Example
    p, (x0, x1) = next_page()
    cx = (x0 + x1) / 2
    draw_header_footer(c, p, "Worked Example")
    c.setFont("PlayfairSC-B", 15)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 0.92 * inch, "Worked Example: " + EXAMPLE["title"])
    y = H - 1.15 * inch
    y -= draw_para(c, EXAMPLE["story"], ST_STMT, x0, y, x1 - x0) + 8
    # Mini circled scene on right, statements on left
    img_w = 2.05 * inch
    img_h = 2.56 * inch
    c.drawImage(os.path.join(ILL, "sol-example.png"), x1 - img_w, y - img_h, img_w, img_h)
    sy = y
    left_w = (x1 - x0) - img_w - 12
    for s in EXAMPLE["suspects"]:
        h = draw_para(c, f"<b>{s['name']}</b> ({s['role']}): “{s['statement']}”", ST_SOL, x0, sy, left_w)
        sy -= h + 8
    y = min(y - img_h, sy) - 16
    c.setFillColor(PALE)
    c.setStrokeColor(INK)
    c.setLineWidth(0.8)
    c.roundRect(x0, y - 1.15 * inch, x1 - x0, 1.15 * inch, 6, fill=1, stroke=1)
    by = y - 14
    c.setFont("PlayfairSC-B", 11)
    c.setFillColor(INK)
    c.drawString(x0 + 12, by, f"Solution: {EXAMPLE['culprit']}")
    by -= 16
    draw_para(c, EXAMPLE["explanation"] + " Uncle Harold's clock (9:10) and steaming teapot check out, and Nora's sunny sky checks out — leaving Cousin Toby as the only fibber.", ST_SOL, x0 + 12, by, (x1 - x0) - 24)

    # ---------------- Page 6 (L): Detective's Case Log (1-40 checklist)
    p, (x0, x1) = next_page()
    cx = (x0 + x1) / 2
    draw_header_footer(c, p, "Detective's Case Log")
    c.setFont("PlayfairSC-B", 16)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 1.0 * inch, "Detective's Case Log")
    c.setFont("Crimson-I", 10)
    c.setFillColor(MID)
    c.drawCentredString(cx, H - 1.24 * inch, "Check off each mystery as you catch the fibber.")
    col_w = (x1 - x0 - 16) / 2
    for i, pz in enumerate(ALL_PUZZLES):
        col = 0 if i < 20 else 1
        row = i % 20
        rx = x0 + col * (col_w + 16)
        ry = H - 1.62 * inch - row * 0.33 * inch
        c.setStrokeColor(INK)
        c.setLineWidth(0.7)
        c.rect(rx, ry - 2, 9, 9)
        c.setFont("Plex-M", 8.5)
        c.setFillColor(INK)
        c.drawString(rx + 14, ry, f"{pz['id']:02d}.")
        c.setFont("Crimson", 9.0)
        title_short = pz["title"] if len(pz["title"]) <= 27 else pz["title"][:25] + "…"
        c.drawString(rx + 30, ry, title_short)

    # ---------------- Sections I - IV (pp. 7..94)
    for sec in SECTIONS:
        # Section Opener (always odd / right-hand page!)
        p, (x0, x1) = next_page()
        assert p % 2 == 1, f"Section {sec['num']} opener landed on even page {p}"
        cx = (x0 + x1) / 2
        c.setStrokeColor(INK)
        c.setLineWidth(0.8)
        c.line(cx - 1.2 * inch, H - 1.75 * inch, cx + 1.2 * inch, H - 1.75 * inch)
        c.setFont("Plex-M", 11)
        c.setFillColor(MID)
        c.drawCentredString(cx, H - 2.05 * inch, f"SECTION {sec['roman']}  ·  {sec['level'].upper()}")
        c.setFont("PlayfairSC-B", 22)
        c.setFillColor(INK)
        c.drawCentredString(cx, H - 2.55 * inch, sec["title"])
        c.setFont("Crimson-I", 11.5)
        c.setFillColor(MID)
        ids = [pz["id"] for pz in sec["puzzles"]]
        c.drawCentredString(cx, H - 2.90 * inch, f"Mysteries {ids[0]} – {ids[-1]}")

        c.drawImage(os.path.join(ILL, f"vig-sec{sec['num']}.png"), cx - 1.5 * inch, H - 5.65 * inch, 3.0 * inch, 2.25 * inch, preserveAspectRatio=True)

        draw_para(c, f"<i>{sec['desc']}</i>", ParagraphStyle("sc", parent=ST_BODY, alignment=TA_CENTER, textColor=MID), x0 + 0.3 * inch, H - 6.0 * inch, (x1 - x0) - 0.6 * inch)
        draw_header_footer(c, p, show_num=True)

        # 10 Mysteries, each a facing 2-page spread (L = text, R = scene!)
        for pz in sec["puzzles"]:
            # Left page (even): Story + Suspects + Answer box
            p, (x0, x1) = next_page()
            assert p % 2 == 0, f"Mystery {pz['id']} text landed on odd page {p}"
            draw_header_footer(c, p, f"Section {sec['roman']} · {sec['title']}")
            cx = (x0 + x1) / 2
            c.setFont("Plex-M", 9.5)
            c.setFillColor(MID)
            c.drawString(x0, H - 0.85 * inch, f"MYSTERY {pz['id']:02d}  ·  {sec['level'].upper()}")
            c.setFont("PlayfairSC-B", 16)
            c.setFillColor(INK)
            c.drawString(x0, H - 1.15 * inch, pz["title"])
            c.setStrokeColor(INK)
            c.setLineWidth(0.7)
            c.line(x0, H - 1.26 * inch, x1, H - 1.26 * inch)

            y = H - 1.44 * inch
            y -= draw_para(c, pz["story"], ST_STORY, x0, y, x1 - x0) + 14

            c.setFont("Plex-M", 9.5)
            c.setFillColor(MID)
            c.drawString(x0, y, "WHAT EVERYONE SAYS")
            y -= 10
            c.setStrokeColor(RULE)
            c.setLineWidth(0.5)
            c.line(x0, y, x1, y)
            y -= 12

            for idx_s, s in enumerate(pz["suspects"]):
                # Subtle checkbox beside each suspect
                c.setStrokeColor(INK)
                c.setLineWidth(0.7)
                c.rect(x0, y - 10, 9, 9)
                h = draw_para(c, f"<b>{s['name']}</b> <i>({s['role']})</i>: “{s['statement']}”", ST_STMT, x0 + 16, y, (x1 - x0) - 16)
                y -= h + 9

            # Detective Answer Box at bottom of left page
            box_h = 1.22 * inch
            box_y = M_BOT + 0.16 * inch
            c.setFillColor(PALE)
            c.setStrokeColor(INK)
            c.setLineWidth(0.8)
            c.roundRect(x0, box_y, x1 - x0, box_h, 6, fill=1, stroke=1)
            c.setFont("PlayfairSC-B", 10)
            c.setFillColor(INK)
            c.drawString(x0 + 12, box_y + box_h - 18, "Your Deduction")
            c.setFont("Crimson", 10)
            c.drawString(x0 + 12, box_y + box_h - 40, "Who is fibbing?")
            c.setStrokeColor(MID)
            c.setLineWidth(0.6)
            c.line(x0 + 108, box_y + box_h - 42, x1 - 12, box_y + box_h - 42)
            c.drawString(x0 + 12, box_y + box_h - 64, "What doesn't add up?")
            c.line(x0 + 138, box_y + box_h - 66, x1 - 12, box_y + box_h - 66)
            c.line(x0 + 12, box_y + 14, x1 - 12, box_y + 14)

            # Right page (odd): Full-page crisp scene illustration!
            p, (x0, x1) = next_page()
            assert p % 2 == 1, f"Mystery {pz['id']} scene landed on even page {p}"
            draw_header_footer(c, p, f"Mystery {pz['id']:02d} · {pz['title']}")
            avail_w = x1 - x0
            avail_h = H - M_TOP - M_BOT - 0.55 * inch
            # Scene is 4:5 aspect ratio (1200x1500)
            img_w = min(avail_w, avail_h * 0.8)
            img_h = img_w / 0.8
            ix = x0 + (avail_w - img_w) / 2
            iy = M_BOT + 0.35 * inch + (avail_h - img_h) / 2
            c.drawImage(os.path.join(ILL, f"scene-p{pz['id']:02d}.png"), ix, iy, img_w, img_h)
            c.setFont("Crimson-I", 9.5)
            c.setFillColor(MID)
            c.drawCentredString((x0 + x1) / 2, M_BOT + 0.08 * inch, "Circle the detail that contradicts one suspect's story.")

        # Section Field Notes (even / left page) so next section opener lands on odd / right page!
        p, (x0, x1) = next_page()
        assert p % 2 == 0
        draw_header_footer(c, p, f"Section {sec['roman']} Notes")
        c.setFont("PlayfairSC-B", 15)
        c.setFillColor(INK)
        c.drawCentredString((x0 + x1) / 2, H - 1.05 * inch, f"Section {sec['roman']} Field Notes")
        c.setFont("Crimson-I", 10)
        c.setFillColor(MID)
        c.drawCentredString((x0 + x1) / 2, H - 1.28 * inch, "Jot down your favorite clues, guesses, or score for this section.")
        c.setStrokeColor(RULE)
        c.setLineWidth(0.6)
        for ly in range(int(M_BOT + 0.4 * inch), int(H - 1.6 * inch), 24):
            c.line(x0, ly, x1, ly)

    # ---------------- Page 95 (R): Solutions Opener
    p, (x0, x1) = next_page()
    assert p == 95, f"Expected Solutions opener on page 95, got {p}"
    cx = (x0 + x1) / 2
    c.setFont("Plex-M", 11)
    c.setFillColor(MID)
    c.drawCentredString(cx, H - 2.1 * inch, "CASE FILES CLOSED")
    c.setFont("PlayfairSC-B", 24)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 2.6 * inch, "Solutions")
    c.setFont("Crimson-I", 11.5)
    c.setFillColor(MID)
    c.drawCentredString(cx, H - 2.98 * inch, "Every contradicting detail circled and explained")
    c.drawImage(os.path.join(ILL, "vig-solutions.png"), cx - 1.45 * inch, H - 5.65 * inch, 2.9 * inch, 2.18 * inch, preserveAspectRatio=True)
    draw_header_footer(c, p, show_num=True)

    # ---------------- Pages 96..109 (14 pages): Solutions 1..40 (3 per page on 13 pages = 39; #40 on p. 109)
    for idx in range(0, len(ALL_PUZZLES), 3):
        batch = ALL_PUZZLES[idx:idx + 3]
        p, (x0, x1) = next_page()
        draw_header_footer(c, p, "Solutions")
        slot_h = (H - M_TOP - M_BOT - 0.35 * inch) / 3.0
        for bi, pz in enumerate(batch):
            y_top = H - M_TOP - 0.15 * inch - bi * slot_h
            # Horizontal divider
            if bi > 0:
                c.setStrokeColor(RULE)
                c.setLineWidth(0.5)
                c.line(x0, y_top + 6, x1, y_top + 6)
            thumb_h = slot_h - 18
            thumb_w = thumb_h * 0.8
            c.drawImage(os.path.join(ILL, f"sol-p{pz['id']:02d}.png"), x0, y_top - thumb_h - 4, thumb_w, thumb_h)
            tx = x0 + thumb_w + 14
            tw = (x1 - x0) - thumb_w - 14
            c.setFont("Plex-M", 9)
            c.setFillColor(MID)
            c.drawString(tx, y_top - 16, f"MYSTERY {pz['id']:02d}")
            c.setFont("PlayfairSC-B", 11.5)
            c.setFillColor(INK)
            c.drawString(tx, y_top - 32, pz["title"])
            ty = y_top - 48
            ty -= draw_para(c, f"<b>Fibber:</b> {pz['culprit']}", ST_SOL, tx, ty, tw) + 6
            draw_para(c, pz["explanation"], ST_SOL, tx, ty, tw)

        if idx + 3 >= len(ALL_PUZZLES):
            # Bottom of page 109: Case Closed summary box
            cx = (x0 + x1) / 2
            c.setStrokeColor(INK)
            c.setLineWidth(0.8)
            c.roundRect(x0 + 0.3 * inch, M_BOT + 0.6 * inch, (x1 - x0) - 0.6 * inch, 2.0 * inch, 8)
            c.setFont("PlayfairSC-B", 15)
            c.setFillColor(INK)
            c.drawCentredString(cx, M_BOT + 2.15 * inch, "All 40 Cases Closed!")
            c.setFont("Crimson", 11)
            c.setFillColor(MID)
            c.drawCentredString(cx, M_BOT + 1.75 * inch, "Your Final Score:  _______ / 40")
            c.setFont("Crimson-I", 10)
            c.drawCentredString(cx, M_BOT + 1.30 * inch, "36–40: Master Village Detective  ·  26–35: Sharp-Eyed Sleuth")
            c.drawCentredString(cx, M_BOT + 1.05 * inch, "16–25: Keen Observer  ·  1–15: Cozy Apprentice")

    # ---------------- Page 110 (L): Thank You & More Cozy Books
    p, (x0, x1) = next_page()
    assert p == 110, f"Expected 110 total pages, got {p}"
    cx = (x0 + x1) / 2
    draw_header_footer(c, p, show_num=True)
    c.setFont("PlayfairSC-B", 18)
    c.setFillColor(INK)
    c.drawCentredString(cx, H - 1.35 * inch, "Thank You for Playing")
    c.drawImage(os.path.join(ILL, "vig-thanks.png"), cx - 1.2 * inch, H - 3.6 * inch, 2.4 * inch, 1.8 * inch, preserveAspectRatio=True)
    y = H - 3.95 * inch
    y -= draw_para(c, (
        "Thank you for spending a quiet hour spotting clues in <i>Something Doesn't Add Up</i>. "
        "If you enjoyed these cozy picture mysteries, a short, honest review on Amazon helps other "
        "puzzle lovers discover the book."
    ), ParagraphStyle("tc", parent=ST_BODY, alignment=TA_CENTER), x0 + 0.25 * inch, y, (x1 - x0) - 0.5 * inch) + 22

    c.setFont("PlayfairSC-B", 12)
    c.setFillColor(INK)
    c.drawCentredString(cx, y, "More Cozy Puzzle Books by Blake La Pierre")
    y -= 20
    more = [
        "• The Frostwood Puzzle Series (Logic, Bridges, Star Battle, Tents, Slitherlink & more)",
        "• Tea and Clues at Tidewhistle Cove — Cozy Mini-Mysteries",
        "• The Quiet Hour Acrostics — 50 Cozy Crostic Puzzles",
        "• Window Seat Codewords & Thimble Hill Word Search Mysteries",
    ]
    for m in more:
        h = draw_para(c, m, ST_SMALL, x0 + 0.3 * inch, y, (x1 - x0) - 0.6 * inch)
        y -= h + 6

    c.save()
    shutil.copyfile(out_main, out_phone)
    spine = round(p * 0.002252, 4)
    printing = 2.30 if p <= 110 else round(1.00 + p * 0.012, 2)
    royalty = round(0.60 * 9.99 - printing, 2)
    info = {
        "title": "Something Doesn't Add Up",
        "subtitle": "40 Cozy Spot-the-Clue Picture Mysteries",
        "author": "Blake La Pierre",
        "pages": p,
        "trim": "6 x 9 in",
        "paper": "white",
        "bleed": False,
        "spine_in": spine,
        "cover_w_in": round(0.125 + 6.0 + spine + 6.0 + 0.125, 4),
        "cover_h_in": 9.25,
        "price_usd": 9.99,
        "printing_usd": printing,
        "royalty_usd": royalty,
    }
    with open(os.path.join(ROOT, "build-info.json"), "w") as f:
        json.dump(info, f, indent=2)
    print("BUILT INTERIOR:", out_main, f"({p} pages, spine {spine} in, print ${printing}, royalty ${royalty})")

if __name__ == "__main__":
    build()
