"""Render 3 promo Shorts (1080x1920, 30fps, h264 + aac 44.1kHz, Kokoro TTS) to /workspace/book-promos/.

1. promo-juniper-lane.mp4          (book promo Short)
2. promo-juniper-lane-case-p1.mp4  (Case 1: The Unopened Apricot Tin — Part 1)
3. promo-juniper-lane-case-p2.mp4  (Case 1: The Unopened Apricot Tin — Part 2)
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

KDP = "/workspace/kdp-books"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT_DIR = "/workspace/book-promos"
WORK = os.path.join(ROOT, "tmp", "promos")
os.makedirs(WORK, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

G = "/usr/share/fonts/truetype/sand-box/google/"
FONTS = {
    "play": "Playfair Display SC/PlayfairDisplaySC-Bold.ttf",
    "crim": "Crimson Text/CrimsonText-SemiBold.ttf",
    "crimi": "Crimson Text/CrimsonText-Italic.ttf",
    "crimb": "Crimson Text/CrimsonText-Bold.ttf",
    "plex": "IBM Plex Sans Condensed/IBMPlexSansCondensed-SemiBold.ttf",
}
_fc = {}
def F(n, s):
    if (n, s) not in _fc:
        _fc[n, s] = ImageFont.truetype(G + FONTS[n], s)
    return _fc[n, s]

W, H, FPS = 1080, 1920, 30
BG = (36, 48, 56)       # Juniper Slate
BG2 = (28, 38, 46)
CREAM = (242, 234, 216)
PAGE = (252, 248, 238)
INK = (32, 36, 48)
GOLD = (232, 196, 116)
RED = (188, 56, 48)
GREEN = (56, 118, 76)
SOFT = (196, 186, 166)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def ctext(d, cx, y, t, f, fill):
    w = d.textlength(t, font=f)
    d.text((cx - w / 2, y), t, font=f, fill=fill)


def wrap(d, t, f, maxw):
    out, line = [], ""
    for w_ in t.split():
        tt = (line + " " + w_).strip()
        if d.textlength(tt, font=f) <= maxw:
            line = tt
        else:
            if line:
                out.append(line)
            line = w_
    if line:
        out.append(line)
    return out


def make_front_cover_png():
    """Crop the front cover from previews/cover-full-wrap.png cleanly."""
    im = Image.open(os.path.join(ROOT, "previews", "cover-full-wrap.png")).convert("RGB")
    w, h = im.size
    # Front cover is on the right half: x from (0.125+6+0.2432)/12.4932 to (12.4932-0.125)/12.4932
    x0 = int(w * (6.3682 / 12.4932))
    x1 = int(w * (12.3682 / 12.4932))
    y0 = int(h * (0.125 / 9.25))
    y1 = int(h * (9.125 / 9.25))
    front = im.crop((x0, y0, x1, y1))
    p = os.path.join(WORK, "front-cover.png")
    front.save(p)
    return front


def load_ink_card(filename, target_w):
    im = Image.open(os.path.join(ROOT, "illustrations", filename)).convert("RGB")
    ratio = target_w / im.width
    return im.resize((target_w, int(im.height * ratio)), Image.Resampling.LANCZOS)


SCRIPTS = {
    "promo-juniper-lane": {
        "kicker": "THE LITTLE MYSTERIES OF JUNIPER LANE",
        "segs": [
            {
                "say": "Thirty-six cozy mysteries. One quiet market town. Can you solve them before the kettle boils?",
                "mode": "hook_cover",
                "big": ["36 Cozy", "Mini-Mysteries"],
                "cap": "Can you solve them before the kettle boils?",
                "pad": 0.4,
            },
            {
                "say": "In The Little Mysteries of Juniper Lane, every case sits across two facing pages with a hand-drawn scene, the suspects, and room for your notes.",
                "mode": "art_card",
                "art": "cover-scene.png",
                "headline": "TWO-PAGE MYSTERY SPREADS",
                "bullets": [
                    "36 original mysteries across all 4 seasons",
                    "Hand-drawn B&W ink scene on every case",
                    "Built-in Detective's Notes on every spread",
                ],
                "cap": "Clues · suspects · notes",
                "pad": 0.35,
            },
            {
                "say": "Who took it? Who's fibbing? What's wrong with this story? Who knew the secret? No scary bits—just fair clues, kind neighbours, and full solutions at the back.",
                "mode": "hooks_list",
                "headline": "FIVE CLASSIC MYSTERY HOOKS",
                "bullets": [
                    "Who knew the secret?",
                    "What's wrong with this story?",
                    "Who took it?",
                    "Who's fibbing?",
                    "Who could reach it?",
                ],
                "cap": "100% cozy & non-violent",
                "pad": 0.35,
            },
            {
                "say": "The Little Mysteries of Juniper Lane, by Blake La Pierre, in paperback on Amazon. The link to buy is in the bio and the description.",
                "mode": "end",
                "end": ["Solve all 36 cases", "The Little Mysteries of Juniper Lane", "Paperback · on Amazon"],
                "pad": 1.6,
            },
        ],
    },
    "promo-juniper-lane-case-p1": {
        "kicker": "JUNIPER LANE · CASE 01 (PART 1)",
        "segs": [
            {
                "say": "Who knew what was inside the sealed tin? Listen closely and see if you can spot the culprit.",
                "mode": "art_card",
                "art": "case-01.png",
                "big": ["Who knew", "the secret?"],
                "headline": "THE UNOPENED APRICOT TIN",
                "bullets": ["Pause and solve · Answer in Part 2"],
                "cap": "Juniper Lane · Case 01",
                "pad": 0.35,
            },
            {
                "say": "Beatrice Moss brought her prize scones to the Spring Fair in a tall blue tin, tied shut with twine. She told nobody what flavour she had baked.",
                "mode": "art_card",
                "art": "case-01.png",
                "headline": "THE SEALED BLUE TIN",
                "bullets": [
                    "Tied shut with twine at nine o'clock",
                    "Beatrice told NOBODY what flavour she baked",
                    "At ten-thirty, the tin was completely empty!",
                ],
                "cap": "Not a single crumb left",
                "pad": 0.35,
            },
            {
                "say": "Only three helpers had been in the hall. Clara asked if anyone saw who opened the tin. Gideon said, Not me, I stayed by my rhubarb crates. Hattie said, I was up on the ladder pinning bunting.",
                "mode": "suspects",
                "headline": "THE THREE SUSPECTS",
                "suspects": [
                    ("Gideon Holt", "Stayed by his rhubarb crates"),
                    ("Hattie Pryce", "Up on the ladder pinning bunting"),
                    ("Toby Fenwick", "Wedging a wobbly trestle leg"),
                ],
                "active": [0, 1],
                "cap": "Two clean alibis…",
                "pad": 0.35,
            },
            {
                "say": "Then Toby Fenwick sighed and said, What a shame. Everyone was looking forward to her apricot and ginger scones.",
                "mode": "suspects",
                "headline": "WAIT A SECOND…",
                "suspects": [
                    ("Gideon Holt", "Stayed by his rhubarb crates"),
                    ("Hattie Pryce", "Up on the ladder pinning bunting"),
                    ("Toby Fenwick", "“Everyone wanted her apricot & ginger scones.”"),
                ],
                "active": [2],
                "cap": "Did you catch the slip?",
                "pad": 0.5,
            },
            {
                "say": "Who knew the secret? Pause the video and comment your guess. The answer is in Part Two!",
                "mode": "cta_p1",
                "ask": "WHO OPENED THE TIN?",
                "sub": "Pause & comment your guess!",
                "badge": "ANSWER IN PART 2",
                "pad": 1.5,
            },
        ],
    },
    "promo-juniper-lane-case-p2": {
        "kicker": "JUNIPER LANE · CASE 01 (PART 2)",
        "segs": [
            {
                "say": "Part Two: Who opened Beatrice's sealed biscuit tin? Here is the answer.",
                "mode": "art_card",
                "art": "case-01.png",
                "big": ["Part 2:", "The Answer"],
                "headline": "THE UNOPENED APRICOT TIN",
                "bullets": ["Did you spot the clue?"],
                "cap": "Let's check the suspects",
                "pad": 0.35,
            },
            {
                "say": "Beatrice had tied the blue tin shut and told nobody what flavour she had baked. Clara only called them prize scones.",
                "mode": "suspects",
                "headline": "THE DECISIVE CLUE",
                "suspects": [
                    ("Gideon Holt", "Mentioned nothing secret"),
                    ("Hattie Pryce", "Mentioned nothing secret"),
                    ("Toby Fenwick", "Named “apricot & ginger scones”"),
                ],
                "out": [0, 1],
                "culprit": 2,
                "cap": "Nobody told him the flavour!",
                "pad": 0.35,
            },
            {
                "say": "Yet Toby Fenwick knew they were apricot and ginger scones—something he could only know if he had opened the tin and tasted them! Toby is the culprit.",
                "mode": "suspects",
                "headline": "CULPRIT: TOBY FENWICK!",
                "suspects": [
                    ("Gideon Holt", "Cleared"),
                    ("Hattie Pryce", "Cleared"),
                    ("Toby Fenwick", "Knew the secret flavour!"),
                ],
                "out": [0, 1],
                "culprit": 2,
                "ask": "TOBY FENWICK!",
                "pad": 0.6,
            },
            {
                "say": "Thirty-six cozy mysteries like this one are waiting in The Little Mysteries of Juniper Lane, by Blake La Pierre. The link to buy is in the bio and the description.",
                "mode": "end",
                "end": ["36 cozy mini-mysteries", "The Little Mysteries of Juniper Lane", "Paperback · on Amazon"],
                "pad": 1.6,
            },
        ],
    },
}


def run_tts(name, kokoro, narrate):
    d = os.path.join(WORK, name)
    os.makedirs(d, exist_ok=True)
    durs = []
    for i, seg in enumerate(SCRIPTS[name]["segs"]):
        a, sr = kokoro.create(
            narrate.to_phonemes(seg["say"]),
            voice=narrate.VOICE,
            speed=narrate.SPEED,
            lang=narrate.LANG,
            is_phonemes=True,
        )
        nz = np.where(np.abs(a) > 0.003)[0]
        if len(nz):
            a = a[max(0, nz[0] - 200): nz[-1] + 1500]
        a = a / (np.sqrt(np.mean(a.astype(np.float64) ** 2)) + 1e-9) * 0.1
        a = np.clip(a, -0.95, 0.95)
        sf.write(os.path.join(d, f"{i:02d}.wav"), a, sr, subtype="PCM_16")
        durs.append(round(len(a) / sr + seg.get("pad", 0.3), 3))
    json.dump({"durations": durs}, open(os.path.join(d, "timing.json"), "w"))
    return durs


def draw_frame(kicker, seg, t, dur, total_u, cover_img, art_cache):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)

    # Subtle outer gold frame
    d.rounded_rectangle((36, 36, W - 36, H - 36), 28, outline=(72, 92, 106), width=4)

    # Top kicker pill
    d.rounded_rectangle((90, 86, W - 90, 156), 24, fill=BG2, outline=GOLD, width=3)
    ctext(d, W // 2, 104, kicker, F("plex", 32), GOLD)

    mode = seg["mode"]
    u = ease(t / min(0.55, dur))

    if mode == "hook_cover":
        # Big hook lines + gently zooming front cover
        y = 215
        for ln in seg["big"]:
            ctext(d, W // 2, y, ln, F("play", 90), CREAM)
            y += 108
        scale = 0.96 + 0.06 * ease(t / dur)
        cw = int(600 * scale)
        ch = int(cw * cover_img.height / cover_img.width)
        cov = cover_img.resize((cw, ch), Image.Resampling.LANCZOS)
        cx, cy = (W - cw) // 2, 470 + (900 - ch) // 2
        d.rounded_rectangle((cx + 14, cy + 16, cx + cw + 14, cy + ch + 16), 16, fill=(18, 24, 30))
        im.paste(cov, (cx, cy))
        d.rectangle((cx, cy, cx + cw, cy + ch), outline=GOLD, width=4)

    elif mode == "art_card":
        y = 200
        if seg.get("big"):
            for ln in seg["big"]:
                ctext(d, W // 2, y, ln, F("play", 86), CREAM)
                y += 98
            y += 16
        else:
            y = 240
        # Cream parchment card with ink art + headline + bullets
        card_top = y
        card_bot = 1520
        d.rounded_rectangle((70, card_top, W - 70, card_bot), 30, fill=PAGE, outline=GOLD, width=5)
        art = art_cache[seg["art"]]
        ax = (W - art.width) // 2
        ay = card_top + 42
        im.paste(art, (ax, ay))
        by = ay + art.height + 38
        ctext(d, W // 2, by, seg["headline"], F("play", 44), INK)
        by += 72
        d.line((150, by - 12, W - 150, by - 12), fill=GOLD, width=3)
        for bi, b in enumerate(seg.get("bullets", [])):
            if t >= bi * 0.45:
                lines = wrap(d, "•  " + b, F("crim", 40), W - 240)
                for ln in lines:
                    d.text((130, by), ln, font=F("crim", 40), fill=INK)
                    by += 52
                by += 14

    elif mode == "hooks_list":
        d.rounded_rectangle((70, 240, W - 70, 1520), 30, fill=PAGE, outline=GOLD, width=5)
        ctext(d, W // 2, 290, seg["headline"], F("play", 44), INK)
        d.line((150, 360, W - 150, 360), fill=GOLD, width=4)
        by = 420
        for bi, b in enumerate(seg["bullets"]):
            if t >= bi * 0.35:
                d.rounded_rectangle((120, by, W - 120, by + 130), 22, fill=(242, 234, 216), outline=BG, width=3)
                ctext(d, W // 2, by + 36, f"{bi + 1}.  {b}", F("crimb", 46), INK)
            by += 170

    elif mode == "suspects":
        d.rounded_rectangle((70, 220, W - 70, 1520), 30, fill=PAGE, outline=GOLD, width=5)
        ctext(d, W // 2, 265, seg["headline"], F("play", 46), INK)
        d.line((150, 336, W - 150, 336), fill=GOLD, width=4)
        by = 385
        out_set = set(seg.get("out", []))
        culprit = seg.get("culprit", -1)
        active = set(seg.get("active", []))
        for si, (sname, sdesc) in enumerate(seg["suspects"]):
            box_fill = (244, 238, 224)
            border = (140, 134, 120)
            bw = 3
            if si == culprit:
                box_fill = (224, 244, 228)
                border = GREEN
                bw = 6
            elif si in active:
                box_fill = (255, 245, 206)
                border = RED
                bw = 5
            elif si in out_set:
                box_fill = (232, 228, 220)
                border = (175, 170, 162)
            d.rounded_rectangle((115, by, W - 115, by + 235), 24, fill=box_fill, outline=border, width=bw)
            name_col = (130, 126, 120) if si in out_set else INK
            d.text((155, by + 30), sname, font=F("play", 42), fill=name_col)
            dy = by + 95
            for ln in wrap(d, sdesc, F("crim", 38), W - 310):
                d.text((155, dy), ln, font=F("crim", 38), fill=name_col)
                dy += 48
            if si in out_set:
                d.line((145, by + 56, W - 145, by + 56), fill=RED, width=5)
            by += 275
        if seg.get("ask"):
            d.rounded_rectangle((115, 1290, W - 115, 1440), 24, fill=GREEN)
            ctext(d, W // 2, 1326, seg["ask"], F("play", 58), CREAM)

    elif mode == "cta_p1":
        d.rounded_rectangle((70, 320, W - 70, 1420), 30, fill=PAGE, outline=GOLD, width=6)
        ctext(d, W // 2, 430, seg["ask"], F("play", 64), RED)
        d.line((180, 535, W - 180, 535), fill=GOLD, width=4)
        ctext(d, W // 2, 620, seg["sub"], F("crimb", 52), INK)
        # Pulsing badge
        pulse = int(6 * math.sin(t * 5.0))
        d.rounded_rectangle((150 - pulse, 830 - pulse, W - 150 + pulse, 1020 + pulse), 30, fill=RED)
        ctext(d, W // 2, 885, seg["badge"], F("play", 60), CREAM)
        ctext(d, W // 2, 1140, "The Little Mysteries of Juniper Lane", F("crimi", 40), INK)
        ctext(d, W // 2, 1205, "36 Cozy Mini-Mysteries · Blake La Pierre", F("plex", 32), (90, 96, 108))

    elif mode == "end":
        # Front cover + buy CTA
        cw = 520
        ch = int(cw * cover_img.height / cover_img.width)
        cov = cover_img.resize((cw, ch), Image.Resampling.LANCZOS)
        cx, cy = (W - cw) // 2, 220
        d.rounded_rectangle((cx + 12, cy + 14, cx + cw + 12, cy + ch + 14), 16, fill=(18, 24, 30))
        im.paste(cov, (cx, cy))
        d.rectangle((cx, cy, cx + cw, cy + ch), outline=GOLD, width=5)

        by = cy + ch + 58
        ctext(d, W // 2, by, seg["end"][0], F("play", 52), GOLD)
        by += 78
        for ln in wrap(d, seg["end"][1], F("play", 44), W - 140):
            ctext(d, W // 2, by, ln, F("play", 44), CREAM)
            by += 58
        by += 16
        ctext(d, W // 2, by, seg["end"][2], F("crimi", 42), SOFT)
        by += 86
        d.rounded_rectangle((130, by, W - 130, by + 115), 26, fill=GOLD)
        ctext(d, W // 2, by + 30, "LINK TO BUY IN BIO & DESCRIPTION", F("plex", 38), INK)

    # Bottom caption pill (if present)
    if seg.get("cap"):
        d.rounded_rectangle((110, 1580, W - 110, 1680), 26, fill=BG2, outline=GOLD, width=3)
        ctext(d, W // 2, 1605, seg["cap"], F("crimb", 42), CREAM)

    # Subtle bottom progress bar
    d.rounded_rectangle((90, H - 90, W - 90, H - 72), 9, fill=BG2)
    pw = max(18, int((W - 180) * total_u))
    d.rounded_rectangle((90, H - 90, 90 + pw, H - 72), 9, fill=GOLD)
    return im


def render_video(name, durs, cover_img, art_cache):
    d = os.path.join(WORK, name)
    segs = SCRIPTS[name]["segs"]
    kicker = SCRIPTS[name]["kicker"]

    # Stitch audio at 44100 Hz
    inputs, flt = [], []
    for i, dur in enumerate(durs):
        inputs += ["-i", os.path.join(d, f"{i:02d}.wav")]
        flt.append(f"[{i}:a]aresample=44100,apad,atrim=end={dur:.3f}[a{i}]")
    flt.append("".join(f"[a{i}]" for i in range(len(durs))) + f"concat=n={len(durs)}:v=0:a=1[aout]")
    wav = os.path.join(d, "full.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(flt), "-map", "[aout]", wav],
        check=True,
    )

    out_mp4 = os.path.join(OUT_DIR, f"{name}.mp4")
    total_dur = sum(durs)
    total_frames = int(round(total_dur * FPS))
    ff = subprocess.Popen(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-i", wav,
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart",
            out_mp4,
        ],
        stdin=subprocess.PIPE,
    )
    cum = []
    acc = 0.0
    for dur in durs:
        cum.append((acc, acc + dur))
        acc += dur

    for fi in range(total_frames):
        gt = fi / FPS
        si = len(segs) - 1
        for idx, (s0, s1) in enumerate(cum):
            if gt < s1:
                si = idx
                break
        lt = gt - cum[si][0]
        frame = draw_frame(kicker, segs[si], lt, durs[si], gt / total_dur, cover_img, art_cache)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    rc = ff.wait()
    assert rc == 0, f"ffmpeg failed with {rc}"
    print(f"Rendered {out_mp4} ({total_dur:.2f}s, {total_frames} frames)")
    return out_mp4, total_dur


def main():
    os.environ["KOKORO_DIR"] = os.environ.get("KOKORO_DIR", "/workspace/tts")
    sys.path.insert(0, os.path.join(KDP, "standalone/03-tea-and-clues-at-tidewhistle-cove/audio/tools"))
    import narrate
    from kokoro_onnx import Kokoro

    kokoro = Kokoro(
        os.path.join(narrate.KOKORO_DIR, "kokoro-v1.0.onnx"),
        os.path.join(narrate.KOKORO_DIR, "voices-v1.0.bin"),
    )
    cover_img = make_front_cover_png()
    art_cache = {
        "cover-scene.png": load_ink_card("cover-scene.png", 820),
        "case-01.png": load_ink_card("case-01.png", 820),
    }

    summary = {}
    for name in ["promo-juniper-lane", "promo-juniper-lane-case-p1", "promo-juniper-lane-case-p2"]:
        durs = run_tts(name, kokoro, narrate)
        mp4, tot = render_video(name, durs, cover_img, art_cache)
        summary[name] = {"file": mp4, "duration_s": round(tot, 2)}
    json.dump(summary, open(os.path.join(WORK, "summary.json"), "w"), indent=2)
    print("SUMMARY:", json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
