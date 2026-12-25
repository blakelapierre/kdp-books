"""Checks every interior page for ink outside the text area (running heads and page numbers excepted)
and for anything closer than 0.5in to the side trim or 0.3in to top/bottom. Adapted from Frostwood 20's check_margins.py."""
import subprocess, tempfile, glob, os, sys
from PIL import Image
PDF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tidewhistle-cove-paperback-interior.pdf")
DPI = 100
INNER, OUTER, TOP, BOT = 0.75, 0.55, 0.65, 0.70
d = tempfile.mkdtemp()
subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", PDF, os.path.join(d, "p")], check=True)
bad = []; near = []; notes = {}
files = sorted(glob.glob(os.path.join(d, "p-*.png")))
for f in files:
    n = int(f.rsplit("-", 1)[1].split(".")[0]); im = Image.open(f).convert("L"); w, h = im.size; px = im.load()
    left = (INNER if n % 2 else OUTER) * DPI; right = w - (OUTER if n % 2 else INNER) * DPI
    top = TOP * DPI; bot = h - BOT * DPI
    xs = []; ys = []
    for y in range(h):
        in_head = abs(y - 0.40 * DPI) < 0.14 * DPI; in_foot = abs(y - (h - 0.40 * DPI)) < 0.14 * DPI
        for x in range(w):
            if px[x, y] < 200:
                xs.append(x); ys.append(y)
                if x < 0.5 * DPI or x > w - 0.5 * DPI or y < 0.3 * DPI or y > h - 0.3 * DPI: near.append((n, x, y)); continue
                outside = x < left - 3 or x > right + 3 or y < top - 3 or y > bot + 3
                if outside and not (in_head or in_foot): bad.append((n, x, y))
    if xs:
        notes[n] = (round(min(xs) / DPI, 2), round((w - max(xs)) / DPI, 2), round(min(ys) / DPI, 2), round((h - max(ys)) / DPI, 2))
pages_bad = sorted({b[0] for b in bad}); pages_near = sorted({b[0] for b in near})
print(f"{len(files)} pages; ink outside text area on pages: {pages_bad or 'none'}; ink within 0.5in of side trim / 0.3in of top/bottom: {pages_near or 'none'}")
ml = min(v[0] for v in notes.values()); mr = min(v[1] for v in notes.values()); mt = min(v[2] for v in notes.values()); mb = min(v[3] for v in notes.values())
print(f"smallest margins (in): left {ml}, right {mr}, top {mt}, bottom {mb}")
sys.exit(1 if bad or near else 0)
