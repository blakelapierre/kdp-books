"""Build the EPUB 3 for The Word Ladders of Frostwood (Kindle-ready, phone-friendly).
Run from src/: python3 epub_build.py
"""
from __future__ import annotations
import json, os, shutil, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
SLUG = "frostwood-21-the-word-ladders-of-frostwood"
OUT = ROOT / f"{SLUG}.epub"
BUILD = ROOT / "tmp" / "epub"
ILL = ROOT / "illustrations"
FONTS = ROOT / "fonts"
COVER = ROOT / f"{SLUG}-cover.jpg"

CSS = """
@namespace epub "http://www.idpf.org/2007/ops";
@font-face { font-family: "CrimsonText"; src: url("../fonts/CrimsonText-Regular.ttf"); font-weight: normal; font-style: normal; }
@font-face { font-family: "CrimsonText"; src: url("../fonts/CrimsonText-Italic.ttf"); font-weight: normal; font-style: italic; }
@font-face { font-family: "CrimsonText"; src: url("../fonts/CrimsonText-Bold.ttf"); font-weight: bold; font-style: normal; }
@font-face { font-family: "PlayfairSC"; src: url("../fonts/PlayfairDisplaySC-Regular.ttf"); font-weight: normal; font-style: normal; }
@font-face { font-family: "PlayfairSC"; src: url("../fonts/PlayfairDisplaySC-Bold.ttf"); font-weight: bold; font-style: normal; }
@font-face { font-family: "PlexCond"; src: url("../fonts/IBMPlexSansCondensed-Regular.ttf"); font-weight: normal; font-style: normal; }
@font-face { font-family: "PlexCond"; src: url("../fonts/IBMPlexSansCondensed-SemiBold.ttf"); font-weight: 600; font-style: normal; }
html, body { margin: 0; padding: 0; }
body { margin: 0 3%; font-family: "CrimsonText", "Georgia", serif; font-size: 1.05em; line-height: 1.45; color: #1a1a1a; }
h1, h2, h3 { font-family: "PlayfairSC", "Georgia", serif; font-weight: bold; text-align: center; color: #1f3a5f; }
h1 { font-size: 1.8em; margin: 1.2em 0 0.4em; }
h2 { font-size: 1.35em; margin: 1.4em 0 0.5em; }
h3 { font-size: 1.15em; margin: 1em 0 0.4em; }
p { margin: 0.6em 0; }
.center { text-align: center; }
.italic { font-style: italic; }
.small { font-size: 0.92em; color: #333; }
.kicker { font-family: "PlayfairSC", serif; font-size: 0.85em; letter-spacing: 0.06em; color: #1f3a5f; text-align: center; }
.gold { color: #8a6a20; }
.snow { font-family: "PlexCond", sans-serif; color: #1f3a5f; }
.puzzle { margin: 1.4em 0 1.6em; padding: 0.6em 0 0.8em; border-bottom: 1px solid #d0d7e0; }
.puzzle-head { font-family: "PlexCond", sans-serif; font-weight: 600; font-size: 0.95em; color: #1f3a5f; margin-bottom: 0.35em; }
.prompt { white-space: pre-wrap; }
.answer-link { font-family: "PlexCond", sans-serif; font-size: 0.9em; margin-top: 0.55em; }
.answer-link a { color: #1f3a5f; text-decoration: underline; }
.sol { margin: 0.9em 0; padding: 0.5em 0; border-bottom: 1px dotted #c5ced8; }
.sol-head { font-family: "PlexCond", sans-serif; font-weight: 600; color: #1f3a5f; }
.sol a { color: #1f3a5f; }
img.ill { max-width: 100%; height: auto; display: block; margin: 0.8em auto; }
img.vignette { max-width: 45%; height: auto; display: block; margin: 0.6em auto; }
img.frontis { max-width: 92%; height: auto; display: block; margin: 0.5em auto; }
.caption { text-align: center; font-style: italic; font-size: 0.9em; color: #444; margin-top: 0.3em; }
.toc a { color: #1f3a5f; text-decoration: none; }
.toc li { margin: 0.35em 0; }
hr.orn { border: none; border-top: 1px solid #ffd27a; width: 40%; margin: 1em auto; }
"""
CSS += """
.cast { font-style: italic; color: #333; margin: 0.2em 0 0.5em; }
.clues { margin: 0.5em 0 0.4em 0; padding: 0; list-style: none; }
.clues li { margin: 0.5em 0; }
.sn { font-family: "PlexCond", sans-serif; font-weight: 600; color: #1f3a5f; }
.steps { margin: 0.3em 0 0.4em 1.3em; padding: 0; }
.steps li { margin: 0.3em 0; font-size: 0.95em; }
.ask { font-family: "PlexCond", sans-serif; font-size: 0.95em; color: #1f3a5f; margin-top: 0.4em; }
.order { font-family: "PlexCond", sans-serif; font-weight: 600; color: #1f3a5f; margin: 0.3em 0; }
.check { font-size: 0.92em; color: #333; margin: 0.15em 0; }
.wordbank, .endpoints, .endpoints b { font-family: "PlexCond", sans-serif; }
.endpoints { font-size: 1.15em; margin: 0.65em 0; color: #1f3a5f; }
.endpoints .sn { font-size: 0.8em; }
.bankline { line-height: 1.8; }
.wordbank { font-size: 1.05em; letter-spacing: 0.02em; }
.word { white-space: nowrap; }
"""

BAND_FLAKES = {"Easy": 1, "Medium": 2, "Hard": 3, "Expert": 4}
BAND_FILE = {"Easy": "easy", "Medium": "medium", "Hard": "hard", "Expert": "expert"}

def flakes(n):
    return "\u2744" * n

def bank_html(p):
    return '<span class="wordbank" data-field="bank">' + " · ".join(
        '<span class="word">' + escape(w.upper()) + '</span>' for w in p["bank"]) + "</span>"

def endpoints(p):
    return (f'<p class="endpoints"><span class="sn">Start:</span> <b data-field="start">{p["start"].upper()}</b>'
            f' &#160; → &#160; <span class="sn">End:</span> <b data-field="end">{p["end"].upper()}</b></p>')

def chain(path):
    return " → ".join(w.upper() for w in path)

def xhtml(title, body):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">
<head>
<meta charset="UTF-8"/>
<title>{escape(title)}</title>
<link rel="stylesheet" type="text/css" href="../styles/stylesheet.css"/>
</head>
<body>
{body}
</body>
</html>
'''

def build():
    if BUILD.exists():
        shutil.rmtree(BUILD)
    oebps = BUILD / "OEBPS"
    for d in [BUILD / "META-INF", oebps / "text", oebps / "styles", oebps / "images", oebps / "fonts"]:
        d.mkdir(parents=True)
    (BUILD / "META-INF" / "container.xml").write_text('''<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
<rootfiles>
<rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
</rootfiles>
</container>
''', encoding="utf-8")
    (oebps / "styles" / "stylesheet.css").write_text(CSS, encoding="utf-8")
    shutil.copy(COVER, oebps / "images" / "cover.jpg")
    names = ["frontispiece", "title", "opener-easy", "opener-medium", "opener-hard", "opener-expert", "thanks",
             "v_ladder", "v_tiles", "v_books", "v_cones", "v_lantern", "v_parcel"]
    img = {}
    for n in names:
        shutil.copy(ILL / f"{n}.png", oebps / "images" / f"{n}.png")
        img[n] = f"../images/{n}.png"
    for f in FONTS.glob("*.ttf"):
        shutil.copy(f, oebps / "fonts" / f.name)
    vignettes = names[7:]

    manifest = []
    def add_item(id_, href, media, props=None):
        p = f' properties="{props}"' if props else ""
        manifest.append(f'    <item id="{id_}" href="{href}" media-type="{media}"{p}/>')
    add_item("css", "styles/stylesheet.css", "text/css")
    add_item("cover-img", "images/cover.jpg", "image/jpeg", "cover-image")
    for n in names:
        add_item(f"img-{n}", f"images/{n}.png", "image/png")
    for f in sorted((oebps / "fonts").glob("*.ttf")):
        add_item(f"font-{f.stem}", f"fonts/{f.name}", "font/ttf")

    pages = []
    def page(pid, fname, title, body, label=None):
        (oebps / "text" / fname).write_text(xhtml(title, body), encoding="utf-8")
        pages.append((pid, f"text/{fname}", label or title))

    page("cover", "cover.xhtml", "Cover", '<div class="center"><img class="ill" src="../images/cover.jpg" alt="Cover of The Word Ladders of Frostwood"/></div>')
    page("frontispiece", "frontispiece.xhtml", "Frontispiece", f'''
<p class="kicker">A Frostwood Puzzle Book</p>
<hr class="orn"/>
<h1>The Word Ladders<br/>of Frostwood</h1>
<p class="center italic">Book 21</p>
<img class="frontis" src="{img['frontispiece']}" alt="Frostwood Lodge at night above the lodge library, with a wooden ladder holding rows of letter tiles"/>
<p class="caption">Outside, the snow keeps falling. Inside, one letter changes, and a new word appears.</p>
''')
    page("titlepage", "title.xhtml", "Title Page", f'''
<img class="ill" src="{img['title']}" alt="Frostwood Lodge at night with a wooden word ladder below"/>
<p class="kicker">A Frostwood Puzzle Book · No. 21</p>
<h1>The Word Ladders<br/>of Frostwood</h1>
<p class="center italic">{escape(DATA["subtitle"])}</p>
<p class="center" style="margin-top:1.5em">Blake La Pierre</p>
''')
    page("copyright", "copyright.xhtml", "Copyright", '''
<h2>Copyright</h2>
<p class="center">The Word Ladders of Frostwood</p>
<p class="center italic">A Frostwood Puzzle Book</p>
<p class="center" style="margin-top:1.2em">Copyright © 2026 Blake La Pierre. All rights reserved.</p>
<p class="center small">No part of this book may be reproduced without permission, except for brief quotations in reviews.</p>
<p class="center small" style="margin-top:1em">Kindle edition.</p>
''')
    toc = [("howto.xhtml", "How to Play"), ("easy.xhtml", "Easy: The Lodge"), ("medium.xhtml", "Medium: The Village"),
           ("hard.xhtml", "Hard: The Railway"), ("expert.xhtml", "Expert: The Mountain"), ("hints.xhtml", "Hints"),
           ("solutions.xhtml", "Solutions"), ("thanks.xhtml", "Thank You"), ("alsoby.xhtml", "Also by Blake La Pierre")]
    lis = "\n".join(f'<li><a href="{h}">{escape(l)}</a></li>' for h, l in toc)
    page("contents", "contents.xhtml", "Contents", f'<h2>Contents</h2><ol class="toc">{lis}</ol>')

    ex = DATA["example"]
    exsteps = "".join(f"<li>{escape(t)}</li>" for t in ex["steps"])
    page("howto", "howto.xhtml", "How to Play", f'''
<h2>How to Play</h2>
<img class="ill" src="{img['opener-easy']}" alt="Frostwood Lodge with a wooden word ladder, books and a candle"/>
<p>In the library at Frostwood Lodge, a wooden ladder holds rows of carved letter tiles. On long winter evenings the guests change one tile at a time and see where the words take them. Soon the same game spreads through the village shops, along the Frostwood Express and up to the mountain huts.</p>
<h3>The rules</h3>
<p><span class="snow">\u2744</span> Turn the <b>start</b> word into the <b>end</b> word.</p>
<p><span class="snow">\u2744</span> Each step, replace <b>exactly one letter</b> with a different letter. Keep every other letter where it is. For example, COLD can become CORD.</p>
<p><span class="snow">\u2744</span> Every word between the start and the end must come from that puzzle’s <b>word list</b>. Other English words do not count here.</p>
<p><span class="snow">\u2744</span> You do not need to use every word in the list. Some words lead nowhere useful.</p>
<p><span class="snow">\u2744</span> Find the ladder with the <b>fewest changes</b>. Each puzzle tells you how many changes that is. Every puzzle has exactly one shortest ladder.</p>
<p>No writing in the book is needed: follow the letters in your head, or on scratch paper if you like. Tap <b>Need a hint?</b> for a first step, or <b>Show answer</b> for the ladder and a full walk-through. Tap <b>Back</b> to return to the puzzle.</p>
<h3>Two ways to think</h3>
<p><b>Look forward.</b> Find the words in the list that differ from the start by just one letter.</p>
<p><b>Look backward.</b> Find the words that differ from the end by just one letter, then try to meet in the middle. Sometimes a useful step changes a letter that seemed fine already, so try a detour if you get stuck.</p>
<h3>Difficulty</h3>
<p><span class="snow">{flakes(1)}</span> <b>Easy, the Lodge</b>: four-letter words, three changes and a list of five words.<br/>
<span class="snow">{flakes(2)}</span> <b>Medium, the Village</b>: four-letter words, four changes and a list of eight words.<br/>
<span class="snow">{flakes(3)}</span> <b>Hard, the Railway</b>: four-letter words, five changes and a list of eleven words.<br/>
<span class="snow">{flakes(4)}</span> <b>Expert, the Mountain</b>: five-letter words, five or six changes and a list of thirteen or fourteen words.</p>
<h3>Worked example</h3>
<div class="puzzle">
<p class="puzzle-head">Example · {flakes(1)}</p>
{endpoints(ex)}
<p class="bankline"><span class="sn">Word list:</span> {bank_html(ex)}</p>
<p class="ask">Find the shortest ladder: {ex["shortest"]} changes.</p>
</div>
<ol class="steps">{exsteps}</ol>
<p class="order">{chain(ex["path"])}</p>
<p>Each step changes one letter, and no other ladder makes the trip in as few changes.</p>
<p class="center italic" style="margin-top:1.2em">Pull your chair up to the fire. The first word ladder is waiting in the lodge library.</p>
''')

    puzzles = DATA["puzzles"]
    blurbs = {
        "Easy": ("The Lodge", "Short four-letter ladders from the wooden tiles in Frostwood Lodge. Three changes take you from start to end."),
        "Medium": ("The Village", "Down the hill, the village shops have put up their own letter tiles. Four changes with four-letter words."),
        "Hard": ("The Railway", "Passengers and station staff play word games along the Frostwood Express. Five changes and a longer word list."),
        "Expert": ("The Mountain", "Five-letter words in the huts high on the mountain. Five or six changes, with plenty of tempting side paths."),
    }
    for band in ["Easy", "Medium", "Hard", "Expert"]:
        place, blurb = blurbs[band]
        parts = [f"<h2>{band}: {place}</h2>", f'<p class="center snow">{flakes(BAND_FLAKES[band])}</p>',
                 f'<img class="ill" src="{img["opener-" + BAND_FILE[band]]}" alt="{place} scene"/>',
                 f'<p class="center italic">{escape(blurb)}</p>', '<hr class="orn"/>']
        bp = [p for p in puzzles if p["band"] == band]
        for i, p in enumerate(bp):
            if i > 0 and i % 6 == 0:
                vg = vignettes[(p["num"] // 6) % len(vignettes)]
                parts.append(f'<img class="vignette" src="{img[vg]}" alt=""/>')
            n = p["num"]
            setting = p["setting"]
            parts.append(f'''<div class="puzzle" id="p{n}">
<p class="puzzle-head">Puzzle No. {n} · {flakes(BAND_FLAKES[band])}</p>
<p class="cast">A new set of letter tiles at {escape(setting)}.</p>
{endpoints(p)}
<p class="bankline"><span class="sn">Word list:</span> {bank_html(p)}</p>
<p class="ask">Change one letter at a time. Find the shortest ladder: {p["shortest"]} changes.</p>
<p class="answer-link"><a href="hints.xhtml#h{n}">Need a hint?</a> · <a href="solutions.xhtml#s{n}">Show answer ❄</a></p>
</div>''')
        page(BAND_FILE[band], f"{BAND_FILE[band]}.xhtml", f"{band}: {place}", "\n".join(parts))

    parts = ["<h2>Hints</h2>", '<p class="center italic">A first step for each puzzle. Tap “Back” to return.</p>', '<hr class="orn"/>']
    for p in puzzles:
        n = p["num"]
        parts.append(f'<div class="sol" id="h{n}"><p class="sol-head">Puzzle No. {n}</p><p>{escape(p["hint"])}</p>'
                     f'<p class="small"><a href="{BAND_FILE[p["band"]]}.xhtml#p{n}">← Back to the puzzle</a> · <a href="solutions.xhtml#s{n}">Show answer</a></p></div>')
    page("hints", "hints.xhtml", "Hints", "\n".join(parts))

    parts = ["<h2>Solutions</h2>", '<p class="center italic">The only shortest ladder and a step-by-step walk-through for each puzzle. Tap “Back” to return.</p>', '<hr class="orn"/>']
    for p in puzzles:
        n = p["num"]
        spare = [w.upper() for w in p["bank"] if w not in p["path"]]
        parts.append(f'<div class="sol" id="s{n}"><p class="sol-head">Puzzle No. {n} · {p["band"]}</p>'
                     f'<p class="order" data-field="answer">{chain(p["path"])}</p><ol class="steps">{"".join(f"<li>{escape(t)}</li>" for t in p["steps"])}</ol>'
                     f'<p class="check">✓ {p["shortest"]} changes, exactly one letter each time. Only one shortest ladder uses this list.</p>'
                     f'<p class="check">Unused words: {escape(", ".join(spare))}.</p>'
                     f'<p class="small"><a href="{BAND_FILE[p["band"]]}.xhtml#p{n}">← Back to the puzzle</a></p></div>')
    page("solutions", "solutions.xhtml", "Solutions", "\n".join(parts))

    page("thanks", "thanks.xhtml", "Thank You", f'''
<h2>Thank You</h2>
<img class="ill" src="{img['thanks']}" alt="Frostwood Lodge at night"/>
<p class="center">Thank you for climbing the word ladders of Frostwood.</p>
<p class="center italic">If you enjoyed this book, a short review on Amazon helps other puzzle lovers find the lodge.</p>
<p class="center" style="margin-top:1.2em">Blake La Pierre</p>
''')
    page("alsoby", "alsoby.xhtml", "Also by Blake La Pierre", '''
<h2>Also by Blake La Pierre</h2>
<p class="kicker">A Frostwood Puzzle Book</p>
<ol>
<li><i>The Thief Stayed the Night</i>: elimination mystery cases</li>
<li><i>Frostwood Express</i>: Train Tracks logic puzzles</li>
<li><i>Stars over Frostwood</i>: Star Battle logic puzzles</li>
<li><i>Tents in Frostwood</i>: Tents and Trees logic puzzles</li>
<li><i>Riddles by the Frostwood Fire</i>: riddles and text logic for Kindle</li>
<li><i>The Frostwood Sketchbook</i>: nonogram picture puzzles</li>
<li><i>Bridges of Frostwood</i>: Hashi bridges logic puzzles</li>
<li><i>Fences of Frostwood</i>: Slitherlink logic puzzles</li>
<li><i>The Lockboxes of Frostwood</i>: crack-the-code logic puzzles for Kindle</li>
<li><i>Snow Paths of Frostwood</i>: Nurikabe logic puzzles</li>
<li><i>Chimneys of Frostwood</i>: Skyscrapers logic puzzles</li>
<li value="13"><i>The Fibbers of Frostwood</i>: truth-teller and fibber logic puzzles for Kindle</li>
<li><i>The Icicles of Frostwood</i>: Futoshiki logic puzzles</li>
<li><i>Side by Side in Frostwood</i>: line-up logic puzzles for Kindle</li>
<li><i>The Quilts of Frostwood</i>: Shikaku logic puzzles</li>
<li><i>Frosted Windows of Frostwood</i>: Hitori logic puzzles</li>
<li><i>The Scales of Frostwood</i>: balance scale logic puzzles for Kindle</li>
<li><i>Lantern Walks of Frostwood</i>: Masyu loop logic puzzles</li>
<li><i>Cobblestones of Frostwood</i>: Suguru logic puzzles</li>
</ol>
<p class="center italic" style="margin-top:1.5em">More winters at the lodge are on the way.</p>
''')

    nav_lis = "\n".join(f'      <li><a href="{fn.split("/")[1]}">{escape(lab)}</a></li>' for (pid, fn, lab) in pages if pid != "cover")
    (oebps / "text" / "nav.xhtml").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">
<head><meta charset="UTF-8"/><title>Navigation</title>
<link rel="stylesheet" type="text/css" href="../styles/stylesheet.css"/>
</head>
<body>
<nav epub:type="toc" id="toc">
<h1>Table of Contents</h1>
<ol>
{nav_lis}
</ol>
</nav>
<nav epub:type="landmarks" id="landmarks" hidden="hidden">
<ol>
<li><a epub:type="cover" href="cover.xhtml">Cover</a></li>
<li><a epub:type="toc" href="contents.xhtml">Table of Contents</a></li>
<li><a epub:type="bodymatter" href="howto.xhtml">Start of Content</a></li>
</ol>
</nav>
</body>
</html>
''', encoding="utf-8")
    add_item("nav", "text/nav.xhtml", "application/xhtml+xml", "nav")
    for pid, href, _ in pages:
        add_item(pid, href, "application/xhtml+xml")
    man = "\n".join(manifest)
    sp = "\n".join(f'    <itemref idref="{p[0]}"/>' for p in pages)
    opf = f'''<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="uid">blake-lapierre-{SLUG}</dc:identifier>
    <dc:title>The Word Ladders of Frostwood</dc:title>
    <dc:creator>Blake La Pierre</dc:creator>
    <dc:language>en</dc:language>
    <dc:publisher>Blake La Pierre</dc:publisher>
    <dc:rights>Copyright © 2026 Blake La Pierre</dc:rights>
    <dc:description>{escape(DATA["subtitle"])}. Book 21 of A Frostwood Puzzle Book.</dc:description>
    <dc:subject>Puzzles</dc:subject>
    <dc:subject>Word puzzles</dc:subject>
    <dc:subject>Brain teasers</dc:subject>
    <meta property="dcterms:modified">2026-12-31T17:00:00Z</meta>
    <meta name="cover" content="cover-img"/>
  </metadata>
  <manifest>
{man}
  </manifest>
  <spine>
{sp}
  </spine>
</package>
'''
    (oebps / "content.opf").write_text(opf, encoding="utf-8")
    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for path in sorted(BUILD.rglob("*")):
            if path.is_file():
                arc = str(path.relative_to(BUILD)).replace(os.sep, "/")
                zi = zipfile.ZipInfo(arc, date_time=(2026, 12, 31, 0, 0, 0))
                zi.external_attr = 0o644 << 16
                z.writestr(zi, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    build()
