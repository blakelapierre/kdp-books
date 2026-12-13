"""Render the retail/marketing sample narration (raw, unmastered) with Kokoro-82M (kokoro-onnx), fully local.

Book: The Backseat Detectives (standalone 10). Sample = short title/intro + all of Case One (story, "Can you solve it?", the Think-about-it pause, solution).
Usage: python narrate_sample.py  -> $AUDIO_WORK/sample_raw.wav (24 kHz float) + sample_segments.json
Needs: pip install kokoro-onnx soundfile ; kokoro-v1.0.onnx + voices-v1.0.bin in $KOKORO_DIR
Text comes straight from ../../src/book.py, so it always matches the ebook.
"""
import hashlib, json, os, re, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from book import sections, TITLE, BOOK_SUBTITLE, AUTHOR  # noqa: E402

KOKORO_DIR = os.environ.get("KOKORO_DIR", "/workspace/tts")
WORK = os.environ.get("AUDIO_WORK", "/tmp/tts10/work")
VOICE, LANG, SPEED = "af_heart", "en-us", 0.92
SR = 24000

# Pronunciation list (matches audio/README.md), hand-written IPA in the espeak en-us style Kokoro understands.
# Names espeak already says correctly (June, Theo, Gus, Pickles, Biscuit ...) are left to espeak.
NAMES = {
    "Pierre": "piˈɛɹ", "Rosie": "ɹˈoʊzi", "Okafor": "oʊkˈɑːfɔːɹ", "Abernathy": "ˈæbɚnˌæθi", "Quigley": "kwˈɪɡli",
}
NAME_RE = re.compile(r"\b(" + "|".join(sorted(NAMES, key=len, reverse=True)) + r")('s)?\b")
VOICELESS_END = tuple("ptkfθ")

_phon = None
def phonemize_plain(text):
    global _phon
    if _phon is None:
        import espeakng_loader
        from phonemizer.backend.espeak.wrapper import EspeakWrapper
        from phonemizer.backend import EspeakBackend
        EspeakWrapper.set_library(espeakng_loader.get_library_path())
        EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
        _phon = EspeakBackend(language=LANG, preserve_punctuation=True, with_stress=True)
    return _phon.phonemize([text])[0].strip() if text.strip() else ""

def to_phonemes(text):
    out, pos = [], 0
    for m in NAME_RE.finditer(text):
        out.append(phonemize_plain(text[pos:m.start()]))
        ipa = NAMES[m.group(1)]
        if m.group(2):
            ipa += "ɪz" if ipa.endswith(("s", "z")) else ("s" if ipa.endswith(VOICELESS_END) else "z")
        out.append(ipa)
        pos = m.end()
    out.append(phonemize_plain(text[pos:]))
    ph = " ".join(p for p in out if p)
    ph = re.sub(r"\s+([,.!?;:])", r"\1", ph)
    return " ".join(ph.split())

P_PARA, P_HEAD, P_THINK = 0.85, 1.4, 4.5

def script():
    items = [("say", f"{TITLE}.", 0.9),
             ("say", f"{BOOK_SUBTITLE}.", 0.9),
             ("say", f"Written by {AUTHOR}.", 0.8),
             ("say", "Narrated by a digital voice.", 1.4),
             ("say", "Every summer, June and Theo ride in the back of Biscuit, their grandparents' camper van, "
                     "with Grandpa Gus at the wheel, Grandma Rosie with the map, and Pickles the dog asleep on somebody's feet. "
                     "Listen carefully, because every clue you need is in the story.", 1.6)]
    sid, head, blocks = next(s for s in sections() if s[0] == "case01")
    num, title = head.split(": ", 1)
    items += [("say", f"{num}.", 0.6), ("say", f"{title}.", P_HEAD)]
    for kind, text in blocks:
        if kind == "ask" and text == "The solution.":
            items[-1] = items[-1][:2] + (P_THINK,)      # the thinking silence before the solution
            items.append(("say", text, 1.1))
        elif kind == "ask":
            items[-1] = items[-1][:2] + (1.1,)
            items.append(("say", text, 1.2))
        elif kind == "think":
            items.append(("say", "Think about it.", 0.9))
        else:
            items.append(("say", text, P_PARA))
    items[-1] = items[-1][:2] + (0.0,)
    return items

def main():
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(KOKORO_DIR, "voices-v1.0.bin"))
    os.makedirs(os.path.join(WORK, "cache"), exist_ok=True)
    parts, segs, t = [], [], 0.0
    for _, text, pause in script():
        ph = to_phonemes(text)
        key = hashlib.sha1(f"{VOICE}|{SPEED}|{ph}".encode()).hexdigest()[:16]
        cp = os.path.join(WORK, "cache", key + ".wav")
        if os.path.exists(cp):
            a, _ = sf.read(cp, dtype="float32")
        else:
            a, sr = k.create(ph, voice=VOICE, speed=SPEED, lang=LANG, is_phonemes=True)
            assert sr == SR
            sf.write(cp, a, SR, subtype="FLOAT")
        segs.append(dict(text=text, start=round(t, 3), end=round(t + len(a) / SR, 3), pause=pause))
        parts += [a, np.zeros(int(pause * SR), np.float32)]
        t += len(a) / SR + pause
    sf.write(os.path.join(WORK, "sample_raw.wav"), np.concatenate(parts), SR, subtype="FLOAT")
    json.dump(segs, open(os.path.join(WORK, "sample_segments.json"), "w"), indent=1)
    print(f"sample raw: {t:.1f} s ({t/60:.2f} min)")

if __name__ == "__main__":
    main()
