"""Rebuild The Word Ladders of Frostwood end-to-end.
Run from src/:
  PYTHONHASHSEED=0 python3 master.py
"""
import os, subprocess, sys, json, shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
env = os.environ.copy()
env["PYTHONHASHSEED"] = "0"

def run(script, *args):
    print("==>", script, *args)
    subprocess.check_call([sys.executable, script, *args], env=env)

run("gen.py")
run("verify.py")
run("illustrations.py")
run("cover.py")
run("epub_build.py")
run("verify.py", "--epub")

# optional EPUBCheck: set EPUBCHECK_JAR (and JAVA, if java is not on PATH)
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
java = os.environ.get("JAVA") or shutil.which("java")
jar = os.environ.get("EPUBCHECK_JAR") or ("/workspace/tools/epubcheck-5.1.0/epubcheck.jar" if os.path.exists("/workspace/tools/epubcheck-5.1.0/epubcheck.jar") else None)
if not java and os.path.exists("/workspace/tools/jdk-21.0.13.1+2-jre/bin/java"):
    java = "/workspace/tools/jdk-21.0.13.1+2-jre/bin/java"
epubcheck = "not run (no java / EPUBCHECK_JAR)"
if java and jar and os.path.exists(jar):
    r = subprocess.run([java, "-jar", jar, os.path.join(root, "frostwood-21-the-word-ladders-of-frostwood.epub")], capture_output=True, text=True)
    last = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith("Messages:")]
    epubcheck = ("PASS " if r.returncode == 0 else "FAIL ") + (last[0] if last else f"exit {r.returncode}")
    print("EPUBCheck:", epubcheck)
    if r.returncode != 0:
        print(r.stdout, r.stderr); sys.exit(1)

# phone-friendly copies whose names start with the distinguishing part
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
shutil.copyfile(os.path.join(root, "frostwood-21-the-word-ladders-of-frostwood.epub"), os.path.join(root, "ebook-frostwood-21-the-word-ladders-of-frostwood.epub"))
shutil.copyfile(os.path.join(root, "frostwood-21-the-word-ladders-of-frostwood-cover.jpg"), os.path.join(root, "cover-frostwood-21-the-word-ladders-of-frostwood.jpg"))

# build-info
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
data = json.load(open(os.path.join(root, "data.json")))
epub = os.path.join(root, "frostwood-21-the-word-ladders-of-frostwood.epub")
cover = os.path.join(root, "frostwood-21-the-word-ladders-of-frostwood-cover.jpg")
size = os.path.getsize(epub)
mb = size / (1024 * 1024)
fee_exact = mb * 0.15
fee = round(fee_exact, 2)
price = 3.99
royalty = round(0.70 * price - fee_exact, 2)
info = {
    "title": data["title"],
    "slug": "21-the-word-ladders-of-frostwood",
    "format": "Kindle ebook (EPUB 3)",
    "author": "Blake La Pierre",
    "series": "A Frostwood Puzzle Book",
    "series_number": 21,
    "seed": data["seed"],
    "pythonhashseed": 0,
    "total_puzzles": data["total"],
    "counts": data["counts"],
    "price_usd": price,
    "royalty_option": "70%",
    "delivery_fee_usd_per_mb": 0.15,
    "epub_bytes": size,
    "epub_mb": round(mb, 6),
    "delivery_fee_exact_usd": round(fee_exact, 6),
    "delivery_fee_usd": fee,
    "royalty_usd": royalty,
    "royalty_math": f"0.70 × {price} − {fee_exact:.6f} = {0.70 * price - fee_exact:.6f}",
    "cover_px": [1600, 2560],
    "cover_bytes": os.path.getsize(cover),
    "files": {
        "epub": "frostwood-21-the-word-ladders-of-frostwood.epub",
        "cover": "frostwood-21-the-word-ladders-of-frostwood-cover.jpg",
        "phone_copies": ["ebook-frostwood-21-the-word-ladders-of-frostwood.epub", "cover-frostwood-21-the-word-ladders-of-frostwood.jpg"],
    },
    "epubcheck": epubcheck,
    "rebuild": "cd src && PYTHONHASHSEED=0 python3 master.py  (optional: EPUBCHECK_JAR=/path/epubcheck.jar JAVA=/path/java)",
}
json.dump(info, open(os.path.join(root, "build-info.json"), "w"), indent=2)
print(json.dumps(info, indent=2))
