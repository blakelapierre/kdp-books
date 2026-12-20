"""Master the raw sample -> ../standalone-07-three-clues-by-candlelight-audio-sample.mp3 and print measured levels.

Chain: high-pass 80 Hz -> resample 44.1 kHz (soxr) -> gain to -20.0 dBFS RMS -> limiter (peaks < -3 dBFS)
-> 0.75 s room tone at the start, 2.5 s at the end, faint -72 dBFS room-tone bed -> MP3 192 kbps CBR, 44.1 kHz, mono.
Usage: python3 master_sample.py   (after narrate_sample.py; same $AUDIO_WORK)
"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))
WORK = os.environ.get("AUDIO_WORK", "/tmp/tts07/work")
COVER = os.path.join(OUT, "..", "standalone-07-three-clues-by-candlelight-cover.jpg")
SAMPLE = os.path.join(OUT, "standalone-07-three-clues-by-candlelight-audio-sample.mp3")
SR, TARGET_RMS, HEAD, TAIL = 44100, -20.0, 0.75, 2.5
TAGS = dict(
    artist="Blake La Pierre",
    album_artist="Blake La Pierre",
    album="Three Clues by Candlelight",
    genre="Audiobook",
    date="2026",
    copyright="© 2026 Blake La Pierre",
    comment="Narrated by a digital voice (Kokoro-82M, af_heart, Apache-2.0)",
)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])
    return r

def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-12)

def ffilter(src, dst, af):
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af", af, "-c:a", "pcm_f32le", dst])

def room_tone(n, rng):
    w = rng.standard_normal(n + 64).astype(np.float32)
    w = np.convolve(w, np.ones(8) / 8, mode="same")[:n]
    return w * (10 ** (-72 / 20) / (np.sqrt(np.mean(w ** 2)) + 1e-12))

def master(raw, dst_wav):
    tmp = dst_wav + ".hp.wav"
    ffilter(raw, tmp, "highpass=f=80:poles=2,aresample=44100:resampler=soxr:precision=28")
    x, _ = sf.read(tmp, dtype="float32")
    for _ in range(5):  # gain -> limit -> re-measure (limiting shaves a little RMS)
        sf.write(tmp, x * 10 ** ((TARGET_RMS - rms_db(x)) / 20), SR, subtype="FLOAT")
        ffilter(tmp, tmp + ".lim.wav", "alimiter=limit=0.56:attack=3:release=60:level=disabled:asc=1")
        z, _ = sf.read(tmp + ".lim.wav", dtype="float32")
        if abs(rms_db(z) - TARGET_RMS) < 0.10:
            break
        x = x * 10 ** ((TARGET_RMS - rms_db(z)) / 20)
    z = np.concatenate([np.zeros(int(HEAD * SR), np.float32), z, np.zeros(int(TAIL * SR), np.float32)])
    z = z + room_tone(len(z), np.random.default_rng(2026))
    sf.write(dst_wav, z, SR, subtype="FLOAT")
    for f in (tmp, tmp + ".lim.wav"):
        os.remove(f)

def encode(src, dst):
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", src]
    if os.path.exists(COVER):
        cmd += ["-i", COVER, "-map", "0:a", "-map", "1:v", "-c:v", "mjpeg", "-disposition:v", "attached_pic",
                "-metadata:s:v", "title=Cover", "-metadata:s:v", "comment=Cover (front)"]
    cmd += ["-c:a", "libmp3lame", "-b:a", "192k", "-ar", str(SR), "-ac", "1", "-id3v2_version", "3",
            "-metadata", "title=Three Clues by Candlelight (Sample: Round One, Riddles One to Four)"]
    for k, v in TAGS.items():
        cmd += ["-metadata", f"{k}={v}"]
    run(cmd + [dst])

def measure(path):
    r = run(["ffmpeg", "-v", "info", "-nostats", "-i", path, "-af",
             "astats=metadata=0:measure_overall=RMS_level+Peak_level+Noise_floor:measure_perchannel=none,"
             "ebur128=peak=true,silencedetect=noise=-50dB:d=0.3,volumedetect", "-f", "null", "-"]).stderr
    g = lambda pat: float(re.findall(pat, r)[-1])
    starts = [float(v) for v in re.findall(r"silence_start: (-?[\d.]+)", r)]
    ends = [float(v) for v in re.findall(r"silence_end: ([\d.]+)", r)]
    p = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                        "stream=codec_name,sample_rate,channels,bit_rate:format=duration,bit_rate,size",
                        "-of", "json", path]).stdout)
    dur = float(p["format"]["duration"])
    st = p["streams"][0]
    lead = ends[0] if ends else 0.0
    tail = dur - starts[-1] if starts else 0.0
    res = {
        "file": os.path.basename(path),
        "bytes": int(p["format"]["size"]),
        "duration_s": round(dur, 2),
        "codec": st["codec_name"],
        "sample_rate": int(st["sample_rate"]),
        "channels": int(st["channels"]),
        "stream_bit_rate": int(st["bit_rate"]),
        "rms_astats_db": round(g(r"RMS level dB:\s*(-?[\d.]+)"), 2),
        "peak_astats_db": round(g(r"Peak level dB:\s*(-?[\d.]+)"), 2),
        "mean_vol_db": round(g(r"mean_volume:\s*(-?[\d.]+)"), 2),
        "max_vol_db": round(g(r"max_volume:\s*(-?[\d.]+)"), 2),
        "true_peak_dbtp": round(g(r"Peak:\s*(-?[\d.]+)\s*dBFS"), 2),
        "lufs": round(g(r"I:\s*(-?[\d.]+)\s*LUFS"), 2),
        "noise_floor_db": round(g(r"Noise floor dB:\s*(-?[\d.]+)"), 2),
        "lead_room_tone_s": round(lead, 2),
        "tail_room_tone_s": round(tail, 2),
    }
    print(json.dumps(res, indent=2))
    return res

def main():
    raw = os.path.join(WORK, "sample_raw.wav")
    mast = os.path.join(WORK, "sample_master.wav")
    master(raw, mast)
    encode(mast, SAMPLE)
    measure(SAMPLE)

if __name__ == "__main__":
    main()
