"""Phone-size preview screenshots of the built EPUB pages -> ../previews/ (needs google-chrome).
Run from src/ after master.py: python3 previews.py
"""
import os, subprocess, shutil
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TEXT = os.path.join(ROOT, "tmp", "epub", "OEBPS", "text")
SHOTS = os.path.join(ROOT, "tmp", "shots"); os.makedirs(SHOTS, exist_ok=True)
PREV = os.path.join(ROOT, "previews"); os.makedirs(PREV, exist_ok=True)
CHROME = shutil.which("google-chrome") or shutil.which("chromium")
import re
PAGES = [("howto", "howto.xhtml", None), ("easy", "easy.xhtml", "p1"), ("hard", "hard.xhtml", "p61"),
         ("expert", "expert.xhtml", "p91"), ("hint", "hints.xhtml", "h91"), ("sol", "solutions.xhtml", "s91")]

def snippet(page, anchor):
    """Write a one-block copy of an EPUB page (same stylesheet) so the screenshot starts at the block."""
    src = open(os.path.join(TEXT, page), encoding="utf-8").read()
    m = re.search(r'<div class="(?:puzzle|sol)" id="' + anchor + r'">.*?</div>', src, re.S)
    body = src[:src.index("<body>") + 6] + "\n" + m.group(0) + "\n</body>\n</html>\n"
    out = os.path.join(TEXT, f"_preview_{anchor}.xhtml")
    open(out, "w", encoding="utf-8").write(body)
    return out
W, H = 412, 860
ims = []
for name, page, anchor in PAGES:
    out = os.path.join(SHOTS, name + ".png")
    path = snippet(page, anchor) if anchor else os.path.join(TEXT, page)
    url = "file://" + os.path.abspath(path)
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--window-size={W},{H}", "--force-device-scale-factor=2", f"--screenshot={out}", url],
                   check=True, capture_output=True)
    ims.append(Image.open(out).convert("RGB"))
    if anchor: os.remove(path)
sheet = Image.new("RGB", (len(ims) * (W * 2 + 30) + 30, H * 2 + 60), (200, 205, 212))
for i, im in enumerate(ims):
    sheet.paste(im.resize((W * 2, H * 2)), (30 + i * (W * 2 + 30), 30))
sheet.thumbnail((3000, 3000)); sheet.save(os.path.join(PREV, "phone-pages.png"), optimize=True)
cov = Image.open(os.path.join(ROOT, "frostwood-21-the-word-ladders-of-frostwood-cover.jpg")); cov.thumbnail((400, 640))
cov.save(os.path.join(PREV, "cover-thumb.png"), optimize=True)
print("wrote previews")
