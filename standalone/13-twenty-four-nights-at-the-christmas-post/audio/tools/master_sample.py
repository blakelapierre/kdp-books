"""Master the raw sample -> ../standalone-13-twenty-four-nights-at-the-christmas-post-audio-sample.mp3 and print measured levels.

Chain: high-pass 80 Hz -> resample 44.1 kHz (soxr) -> gain to -20 dBFS RMS -> limiter (peaks <= about -5 dBFS)
-> 0.75 s room tone at the start, 2.5 s at the end, faint room-tone bed -> MP3 192 kbps CBR, 44.1 kHz, mono.
Usage: python master_sample.py   (after narrate_sample.py; same $AUDIO_WORK)
"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))
WORK = os.environ.get("AUDIO_WORK", "/tmp/tts13/work")
COVER = os.path.join(OUT, "..", "standalone-13-twenty-four-nights-at-the-christmas-post-cover.jpg")
SAMPLE = os.path.join(OUT, "standalone-13-twenty-four-nights-at-the-christmas-post-audio-sample.mp3")
SR, TARGET_RMS, HEAD, TAIL = 44100, -20.0, 0.75, 2.5
TAGS = dict(artist="Blake La Pierre", album_artist="Blake La Pierre", album="Twenty-Four Nights at the Christmas Post",
            genre="Audiobook", date="2026", copyright="© 2026 Blake La Pierre",
            comment="Narrated by a digital voice (Kokoro-82M, af_heart)")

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
    for _ in range(4):  # gain -> limit -> re-measure (limiting shaves a little RMS)
        sf.write(tmp, x * 10 ** ((TARGET_RMS - rms_db(x)) / 20), SR, subtype="FLOAT")
        ffilter(tmp, tmp + ".lim.wav", "alimiter=limit=0.56:attack=3:release=60:level=disabled:asc=1")
        z, _ = sf.read(tmp + ".lim.wav", dtype="float32")
        if abs(rms_db(z) - TARGET_RMS) < 0.15:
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
            "-metadata", "title=Twenty-Four Nights at the Christmas Post (Sample: Night One)"]
    for k, v in TAGS.items():
        cmd += ["-metadata", f"{k}={v}"]
    run(cmd + [dst])

def measure(path):
    r = run(["ffmpeg", "-v", "info", "-nostats", "-i", path, "-af",
             "astats=metadata=0:measure_overall=RMS_level+Peak_level+Noise_floor:measure_perchannel=none,"
             "ebur128=peak=true,silencedetect=noise=-50dB:d=0.3", "-f", "null", "-"]).stderr
    g = lambda pat: float(re.findall(pat, r)[-1])
    starts = [float(v) for v in re.findall(r"silence_start: (-?[\d.]+)", r)]
    ends = [float(v) for v in re.findall(r"silence_end: ([\d.]+)", r)]
    p = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                        "stream=codec_name,sample_rate,channels,bit_rate:format=duration,bit_rate",
                        "-of", "json", path]).stdout)
    dur = float(p["format"]["duration"])
    vd = run(["ffmpeg", "-v", "info", "-nostats", "-i", path, "-af", "volumedetect", "-f", "null", "-"]).stderr
    return dict(duration_s=round(dur, 2), codec=p["streams"][0]["codec_name"],
                sample_rate=int(p["streams"][0]["sample_rate"]), channels=p["streams"][0]["channels"],
                stream_bit_rate=int(p["streams"][0]["bit_rate"]),
                rms_db=g(r"RMS level dB: (-?[\d.]+)"), peak_db=g(r"Peak level dB: (-?[\d.]+)"),
                true_peak_dbtp=g(r"Peak:\s+(-?[\d.]+) dBFS"), lufs=g(r"I:\s+(-?[\d.]+) LUFS"),
                noise_floor_db=g(r"Noise floor dB: (-?[\d.]+)"),
                volumedetect_mean_db=float(re.findall(r"mean_volume: (-?[\d.]+)", vd)[-1]),
                volumedetect_max_db=float(re.findall(r"max_volume: (-?[\d.]+)", vd)[-1]),
                lead_silence_s=round(ends[0], 2) if starts and starts[0] <= 0.01 else 0.0,
                tail_silence_s=round(dur - starts[-1], 2) if starts and len(starts) > len(ends) or (starts and abs(ends[-1] - dur) < 0.1) else 0.0)

def main():
    wav = os.path.join(WORK, "sample_master.wav")
    master(os.path.join(WORK, "sample_raw.wav"), wav)
    encode(wav, SAMPLE)
    m = dict(file=os.path.basename(SAMPLE), bytes=os.path.getsize(SAMPLE), **measure(SAMPLE))
    json.dump(m, open(os.path.join(WORK, "sample_levels.json"), "w"), indent=1)
    print(json.dumps(m, indent=1))

if __name__ == "__main__":
    main()
