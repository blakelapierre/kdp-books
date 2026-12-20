"""Render the retail/marketing sample narration (raw, unmastered) with Kokoro-82M (kokoro-onnx), fully local.

Book: Three Clues by Candlelight (standalone 07).
Sample: short title/intro + Round One (The Kitchen Cupboard) opening + Riddles One through Four
(each with Clue One, Clue Two, Clue Three, the Think-about-it pause, the answer, and cozy fact).
Usage: python3 narrate_sample.py  -> $AUDIO_WORK/sample_raw.wav (24 kHz float) + sample_segments.json
Needs: kokoro-onnx, soundfile, phonemizer, espeakng-loader; kokoro-v1.0.onnx + voices-v1.0.bin in $KOKORO_DIR
Text comes straight from ../../src/book.py, so it always matches the ebook.
"""
import hashlib, json, os, re, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
from book import sections, TITLE, BOOK_SUBTITLE, AUTHOR  # noqa: E402

KOKORO_DIR = os.environ.get("KOKORO_DIR", "/workspace/tts")
WORK = os.environ.get("AUDIO_WORK", "/tmp/tts07/work")
VOICE, LANG, SPEED = "af_heart", "en-us", 0.92
SR = 24000

# Pronunciation overrides (matches audio/README.md), IPA in espeak en-us style for Kokoro.
NAMES = {
    "Pierre": "piˈɛɹ",
    "Candlewick": "kˈændəlwˌɪk",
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

P_PARA, P_HEAD, P_RIDDLE, P_THINK = 0.75, 1.3, 1.0, 4.0

def script():
    items = [
        ("say", f"{TITLE}.", 0.9),
        ("say", f"{BOOK_SUBTITLE}.", 0.9),
        ("say", f"Written by {AUTHOR}.", 0.8),
        ("say", "Narrated by a digital voice.", 1.4),
        ("say", "Welcome to Candlewick Hollow. Each riddle gives you three clues, from hardest to easiest, followed by a quiet pause to guess before the answer.", 1.5),
    ]
    sid, head, blocks = next(s for s in sections() if s[0] == "round01")
    rnum, rtitle = head.split(": ", 1)
    items += [("say", f"{rnum}.", 0.6), ("say", f"{rtitle}.", P_HEAD)]

    riddle_count = 0
    for kind, text in blocks:
        if kind == "h2":
            riddle_count += 1
            if riddle_count > 4:
                break
            items.append(("say", f"{text}.", P_RIDDLE))
        elif kind == "think":
            items.append(("say", "Think about it.", 0.8))
        elif text.startswith("Take a moment, or pause here"):
            items.append(("say", text, P_THINK))
        elif kind == "ask":
            items.append(("say", text, 1.0))
        else:
            items.append(("say", text, P_PARA))
    items[-1] = items[-1][:2] + (0.0,)
    return items

def main():
    from kokoro_onnx import Kokoro
    os.makedirs(WORK, exist_ok=True)
    cache = os.path.join(WORK, "cache")
    os.makedirs(cache, exist_ok=True)
    kokoro = Kokoro(os.path.join(KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(KOKORO_DIR, "voices-v1.0.bin"))

    chunks, meta = [], []
    t = 0.0
    for i, (_op, text, pause) in enumerate(script()):
        ph = to_phonemes(text)
        key = hashlib.sha256(f"{VOICE}|{SPEED}|{ph}".encode()).hexdigest()[:16]
        fp = os.path.join(cache, f"{key}.wav")
        if os.path.exists(fp):
            audio, sr = sf.read(fp, dtype="float32")
        else:
            audio, sr = kokoro.create(ph, voice=VOICE, speed=SPEED, is_phonemes=True)
            audio = np.asarray(audio, dtype=np.float32)
            sf.write(fp, audio, sr, subtype="FLOAT")
        assert sr == SR, f"Unexpected SR {sr}"
        dur = len(audio) / SR
        meta.append({"i": i, "start": round(t, 3), "dur": round(dur, 3), "pause": pause, "text": text})
        chunks.append(audio)
        t += dur
        if pause > 0:
            chunks.append(np.zeros(int(pause * SR), dtype=np.float32))
            t += pause

    raw = np.concatenate(chunks)
    out_wav = os.path.join(WORK, "sample_raw.wav")
    sf.write(out_wav, raw, SR, subtype="FLOAT")
    with open(os.path.join(WORK, "sample_segments.json"), "w") as f:
        json.dump(meta, f, indent=2)
    print(f"Wrote {out_wav}: {len(raw)/SR:.2f} s ({len(meta)} segments)")

if __name__ == "__main__":
    main()
