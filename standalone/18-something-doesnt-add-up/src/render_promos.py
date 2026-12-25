"""Renders 3 local 1080x1920 30fps h264+aac(44.1kHz) promo Shorts for Something Doesn't Add Up
using Kokoro TTS (KOKORO_DIR=/workspace/tts) and the book's rendered scenes + cover.
Outputs ONLY to /workspace/book-promos/:
  - /workspace/book-promos/promo-something-doesnt-add-up.mp4      (single book promo)
  - /workspace/book-promos/promo-something-doesnt-add-up-p1.mp4   (two-part puzzle Short Part 1)
  - /workspace/book-promos/promo-something-doesnt-add-up-p2.mp4   (two-part puzzle Short Part 2)
"""
import json, math, os, subprocess, sys
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

KDP = "/workspace/kdp-books"
BOOK = os.path.join(KDP, "standalone/18-something-doesnt-add-up")
ILL = os.path.join(BOOK, "illustrations")
WORK = os.path.join(BOOK, "tmp/promos")
OUT_DIR = "/workspace/book-promos"
os.makedirs(WORK, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

os.environ.setdefault("KOKORO_DIR", "/workspace/tts")
sys.path.insert(0, os.path.join(KDP, "standalone/03-tea-and-clues-at-tidewhistle-cove/audio/tools"))
import narrate
from kokoro_onnx import Kokoro

W, H, FPS = 1080, 1920, 30
BG = (31, 42, 60)       # Navy matching cover
CREAM = (248, 242, 228)
INK = (26, 31, 44)
RED = (188, 52, 46)
GOLD = (226, 188, 107)
GREEN = (56, 128, 82)
PAGE = (252, 248, 238)

G = "/usr/share/fonts/truetype/sand-box/google/"
FONTS = {
    "play": "Playfair Display SC/PlayfairDisplaySC-Bold.ttf",
    "crim": "Crimson Text/CrimsonText-SemiBold.ttf",
    "crimb": "Crimson Text/CrimsonText-Bold.ttf",
    "crimi": "Crimson Text/CrimsonText-Italic.ttf",
    "plex": "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf",
}
_fc = {}
def F(n, s):
    if (n, s) not in _fc:
        _fc[n, s] = ImageFont.truetype(G + FONTS[n], s)
    return _fc[n, s]

def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)

def ctext(d, cx, y, t, f, fill, stroke=0, sf_col=None):
    w = d.textlength(t, font=f)
    d.text((cx - w / 2, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf_col)

def wrap(d, t, f, maxw):
    out, line = [], ""
    for w in t.split():
        cand = (line + " " + w).strip()
        if d.textlength(cand, font=f) <= maxw:
            line = cand
        else:
            if line:
                out.append(line)
            line = w
    if line:
        out.append(line)
    return out

def tint_scene(path, size):
    im = Image.open(path).convert("L").resize(size, Image.Resampling.LANCZOS)
    r = im.point(lambda v: int(24 + (250 - 24) * v / 255))
    g = im.point(lambda v: int(28 + (244 - 28) * v / 255))
    b = im.point(lambda v: int(40 + (232 - 40) * v / 255))
    return Image.merge("RGB", (r, g, b))

def front_cover_crop():
    cov = Image.open(os.path.join(BOOK, "previews/cover-full-wrap.png")).convert("RGB")
    cw, ch = cov.size
    # Front cover is right ~48% of full wrap
    x0 = int(cw * 0.515)
    y0 = int(ch * 0.015)
    x1 = int(cw * 0.988)
    y1 = int(ch * 0.985)
    return cov.crop((x0, y0, x1, y1))

SCENE1 = tint_scene(os.path.join(ILL, "scene-p01.png"), (880, 1100))
SCENE2 = tint_scene(os.path.join(ILL, "scene-p02.png"), (880, 1100))
COVER_FRONT = front_cover_crop()
META = json.load(open(os.path.join(ILL, "scene-meta.json")))

def draw_scene_card(im, d, scene_im, y_top, circle_key=None, circle_prog=0.0):
    sw, sh = scene_im.size
    x0 = (W - sw) // 2
    d.rounded_rectangle((x0 - 10, y_top - 10, x0 + sw + 10, y_top + sh + 10), 22, fill=GOLD)
    im.paste(scene_im, (x0, y_top))
    if circle_key and circle_prog > 0:
        bx0, by0, bx1, by1 = META[circle_key]["clue_bbox"]
        sx, sy = sw / 1200.0, sh / 1500.0
        cx0, cy0, cx1, cy1 = x0 + bx0 * sx - 12, y_top + by0 * sy - 12, x0 + bx1 * sx + 12, y_top + by1 * sy + 12
        u = ease(circle_prog)
        end_deg = -90 + int(360 * u)
        d.arc((cx0, cy0, cx1, cy1), -90, end_deg, fill=RED, width=16)

def draw_timer(d, left, total, cx, cy, R=78):
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(235, 226, 208))
    d.pieslice((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * max(0, left) / total, fill=RED if left < 2.2 else GREEN)
    d.ellipse((cx - R + 18, cy - R + 18, cx + R - 18, cy + R - 18), fill=PAGE)
    ctext(d, cx, cy - 48, str(math.ceil(left)) if left > 0 else "0", F("play", 74), INK)

def draw_card(d, bx, title, lines, accent=GOLD, title_col=RED):
    d.rounded_rectangle(bx, 26, fill=PAGE, outline=accent, width=6)
    cx = (bx[0] + bx[2]) // 2
    y = bx[1] + 24
    if title:
        ctext(d, cx, y, title, F("play", 44), title_col)
        y += 66
    for ln in lines:
        for wln in wrap(d, ln, F("crimb", 44), bx[2] - bx[0] - 72):
            ctext(d, cx, y, wln, F("crimb", 44), INK)
            y += 54
        y += 10

def draw_end_panel(im, d, headline, sublines):
    cov = COVER_FRONT.resize((540, 810), Image.Resampling.LANCZOS)
    cx0 = (W - 540) // 2
    cy0 = 260
    d.rounded_rectangle((cx0 - 12, cy0 - 12, cx0 + 552, cy0 + 822), 20, fill=GOLD)
    im.paste(cov, (cx0, cy0))
    ctext(d, W // 2, 1130, headline, F("play", 60), GOLD)
    for i, ln in enumerate(sublines):
        ctext(d, W // 2, 1230 + i * 74, ln, F("crimb", 52), CREAM)
    d.rounded_rectangle((130, 1520, W - 130, 1650), 28, fill=RED)
    ctext(d, W // 2, 1550, "LINK TO BUY IN BIO & DESCRIPTION", F("plex", 46), CREAM)

# ------------------------------------------------------------------ Scripts
PROMOS = {
    "something-doesnt-add-up": {
        "scene": SCENE1,
        "clue_key": "p01",
        "segs": [
            {"say": "What's wrong with his story? Pause and look closely.", "mode": "hook", "big": ["What's wrong", "with his story?"], "sub": "Pause and look.", "pad": 0.5},
            {"say": "Someone brushed blue paint on the bakery fence. Three neighbors were in the square.", "mode": "scene_card", "card_title": "THE UNFINISHED MURAL", "lines": ["Fresh blue paint on the bakery fence.", "One of three neighbors is fibbing."], "pad": 0.4},
            {"say": "Beatrice says her bakery sign is flipped to Open. Sam says the pavement is dry. And Arthur swears he painted past six o'clock until sunset.", "mode": "suspects", "suspects": [
                ("Beatrice", "My bakery sign is flipped to Open."),
                ("Sam", "The pavement is completely dry."),
                ("Arthur", "I painted until sunset, past 6:00!"),
            ], "pad": 0.5},
            {"say": "One tiny detail in the picture catches the fibber. You have five seconds.", "mode": "timer", "timer": 5.0, "pad": 0.3},
            {"say": "Look at the village clock tower! It reads two fifteen, not six o'clock. Arthur is fibbing!", "mode": "reveal", "culprit": "ARTHUR IS FIBBING!", "explain": "He claimed past 6:00, but the clock tower reads 2:15.", "pad": 0.8},
            {"say": "Forty cozy spot-the-clue picture mysteries are waiting in Something Doesn't Add Up, in paperback on Amazon. Link in bio and description.", "mode": "end", "headline": "SOMETHING DOESN'T ADD UP", "sublines": ["40 Cozy Picture Mysteries", "Full Illustrated Solutions", "Paperback · Blake La Pierre"], "pad": 1.2},
        ],
    },
    "something-doesnt-add-up-p1": {
        "scene": SCENE2,
        "clue_key": "p02",
        "segs": [
            {"say": "What's wrong with his story? Pause and look closely.", "mode": "hook", "big": ["What's wrong", "with his story?"], "sub": "Pause and look.", "pad": 0.5},
            {"say": "Mrs. Finch found muddy scuffs across her hallway rug. Three visitors stopped by her front porch.", "mode": "scene_card", "card_title": "THE MUDDY HALLWAY RUG", "lines": ["Fresh scuffs crossed the front rug.", "Study the porch picture carefully."], "pad": 0.4},
            {"say": "Clara says she left a letter and flipped the mailbox flag up. Evelyn says her folded umbrella stayed dry by the door.", "mode": "suspects", "suspects": [
                ("Clara", "I flipped the mailbox flag up."),
                ("Evelyn", "My umbrella is folded and dry."),
            ], "pad": 0.4},
            {"say": "And Dennis says he hurried inside because it rained all morning and the walkway is soaked with puddles.", "mode": "suspects", "suspects": [
                ("Clara", "I flipped the mailbox flag up."),
                ("Evelyn", "My umbrella is folded and dry."),
                ("Dennis", "It rained all morning — puddles everywhere!"),
            ], "pad": 0.5},
            {"say": "Who is fibbing? Pause the video and comment your guess. The answer is in Part Two, and in Something Doesn't Add Up.", "mode": "ask", "ask": "WHO IS FIBBING?", "sub": "Comment your guess · Answer in Part 2", "pad": 1.5},
        ],
    },
    "something-doesnt-add-up-p2": {
        "scene": SCENE2,
        "clue_key": "p02",
        "segs": [
            {"say": "Who was fibbing about the muddy rug? Let's check the picture.", "mode": "hook", "big": ["Who was fibbing?", "Part 2: Answer"], "sub": "Let's check every clue.", "pad": 0.4},
            {"say": "First, Clara said she flipped the mailbox flag up. Look on the left — the flag is up. Clara checks out.", "mode": "check", "card_title": "CLARA CHECKS OUT", "lines": ["Mailbox flag is up on the left."], "pad": 0.4},
            {"say": "Next, Evelyn said her folded umbrella stayed dry. On the right, there's not a drop of water. Evelyn checks out too.", "mode": "check", "card_title": "EVELYN CHECKS OUT", "lines": ["Folded umbrella on the right is dry."], "pad": 0.4},
            {"say": "That leaves Dennis! He blamed morning rain and puddles, but the sky is bright sunny and the porch steps are bone dry!", "mode": "reveal", "culprit": "DENNIS IS FIBBING!", "explain": "He blamed rain & puddles, but the sky is sunny and steps are dry.", "pad": 0.9},
            {"say": "Forty cozy picture mysteries await in Something Doesn't Add Up, in paperback on Amazon. Link to buy is in the bio and description.", "mode": "end", "headline": "SOMETHING DOESN'T ADD UP", "sublines": ["40 Cozy Picture Mysteries", "Full Illustrated Solutions", "Paperback · Blake La Pierre"], "pad": 1.2},
        ],
    },
}

def render_frame(P, seg, t):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # Top title banner
    ctext(d, W // 2, 44, "SOMETHING DOESN'T ADD UP", F("play", 52), GOLD)
    mode = seg["mode"]
    scene_im = P["scene"]

    if mode == "hook":
        draw_scene_card(im, d, scene_im, 145)
        u = ease(t / 0.35)
        for i, ln in enumerate(seg["big"]):
            sz = int(96 * (0.85 + 0.15 * u))
            ctext(d, W // 2, 1315 + i * 116, ln, F("play", sz), GOLD if i else CREAM, stroke=6, sf_col=INK)
        ctext(d, W // 2, 1585, seg["sub"], F("crimi", 56), CREAM)
    elif mode == "scene_card" or mode == "check":
        draw_scene_card(im, d, scene_im, 145)
        draw_card(d, (70, 1300, W - 70, 1690), seg["card_title"], seg["lines"], accent=GREEN if mode == "check" else GOLD, title_col=GREEN if mode == "check" else RED)
    elif mode == "suspects":
        # Compact scene on top, suspect statements below
        sm = scene_im.resize((680, 850), Image.Resampling.LANCZOS)
        draw_scene_card(im, d, sm, 130)
        bx = (55, 1020, W - 55, 1740)
        d.rounded_rectangle(bx, 26, fill=PAGE, outline=GOLD, width=6)
        ctext(d, W // 2, bx[1] + 20, "WHAT THEY SAY", F("play", 42), RED)
        y = bx[1] + 90
        for name, stmt in seg["suspects"]:
            d.rounded_rectangle((bx[0] + 28, y, bx[2] - 28, y + 178), 16, fill=(244, 238, 224), outline=(190, 178, 156), width=3)
            d.text((bx[0] + 50, y + 14), name.upper(), font=F("play", 34), fill=INK)
            wlines = wrap(d, f"“{stmt}”", F("crimb", 40), bx[2] - bx[0] - 104)
            for li, wl in enumerate(wlines[:2]):
                d.text((bx[0] + 50, y + 62 + li * 48), wl, font=F("crimb", 40), fill=INK)
            y += 196
    elif mode == "timer":
        draw_scene_card(im, d, scene_im, 145)
        left = max(0.0, seg["timer"] - t)
        draw_timer(d, left, seg["timer"], W // 2, 1430, R=92)
        ctext(d, W // 2, 1565, "Spot what doesn't add up!", F("crimb", 52), GOLD)
    elif mode == "ask":
        draw_scene_card(im, d, scene_im, 145)
        d.rounded_rectangle((90, 1320, W - 90, 1465), 26, fill=RED)
        ctext(d, W // 2, 1352, seg["ask"], F("play", 66), CREAM)
        ctext(d, W // 2, 1515, seg["sub"], F("crimb", 48), GOLD)
    elif mode == "reveal":
        draw_scene_card(im, d, scene_im, 145, circle_key=P["clue_key"], circle_prog=t / 0.55)
        draw_card(d, (65, 1300, W - 65, 1690), seg["culprit"], [seg["explain"]], accent=RED, title_col=RED)
    elif mode == "end":
        draw_end_panel(im, d, seg["headline"], seg["sublines"])

    return im

def main():
    kokoro = Kokoro(os.path.join(narrate.KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(narrate.KOKORO_DIR, "voices-v1.0.bin"))
    for name, P in PROMOS.items():
        seg_dir = os.path.join(WORK, name)
        os.makedirs(seg_dir, exist_ok=True)
        segs = []
        for i, s in enumerate(P["segs"]):
            a, sr = kokoro.create(narrate.to_phonemes(s["say"]), voice=narrate.VOICE, speed=narrate.SPEED, lang=narrate.LANG, is_phonemes=True)
            nz = np.where(np.abs(a) > 0.003)[0]
            a = a[max(0, nz[0] - 200): nz[-1] + 1500]
            a = a / (np.sqrt(np.mean(a.astype(np.float64) ** 2)) + 1e-9) * 0.1
            a = np.clip(a, -0.95, 0.95)
            sf.write(os.path.join(seg_dir, f"{i:02d}.wav"), a, sr, subtype="PCM_16")
            ds = round(len(a) / sr, 3)
            s_copy = dict(s)
            s_copy["dur_say"] = ds
            s_copy["dur"] = max(ds + s.get("pad", 0.45), s.get("timer", 0) + 0.3)
            segs.append(s_copy)

        starts = [0.0]
        for s in segs:
            starts.append(starts[-1] + s["dur"])
        total = starts[-1]

        # Build concatenated 44.1kHz wav
        inputs, flt = [], []
        for i, s in enumerate(segs):
            inputs += ["-i", os.path.join(seg_dir, f"{i:02d}.wav")]
            flt.append(f"[{i}:a]aresample=44100,apad,atrim=end={s['dur']:.3f}[a{i}]")
        flt.append("".join(f"[a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=0:a=1[aout]")
        wav_out = os.path.join(WORK, f"{name}.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(flt), "-map", "[aout]", wav_out], check=True)

        # Save one preview keyframe (reveal or suspects) for visual check
        mid_seg = next((s for s in segs if s["mode"] in ("reveal", "suspects")), segs[0])
        render_frame(P, mid_seg, 1.0).save(os.path.join(WORK, f"check-{name}.png"))

        # Encode MP4
        mp4_out = os.path.join(OUT_DIR, f"promo-{name}.mp4")
        ff = subprocess.Popen([
            "ffmpeg", "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-i", wav_out,
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-threads", "2", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "44100", "-b:a", "160k",
            "-shortest", "-movflags", "+faststart", mp4_out
        ], stdin=subprocess.PIPE)

        def at(T):
            for i in range(len(segs)):
                if T < starts[i + 1] or i == len(segs) - 1:
                    return i, T - starts[i]
            return len(segs) - 1, 0.0

        n_frames = int(total * FPS)
        for fi in range(n_frames):
            T = fi / FPS
            si, lt = at(T)
            ff.stdin.write(render_frame(P, segs[si], lt).tobytes())
        ff.stdin.close()
        ret = ff.wait()
        assert ret == 0, f"ffmpeg failed for {name}: {ret}"
        print(f"RENDERED: {mp4_out} ({total:.2f}s, {n_frames} frames)")

if __name__ == "__main__":
    main()
