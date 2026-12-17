"""Generate all puzzles, grade them, order by difficulty within each band, write ../data.json.
Deterministic: fixed seed ranges per band (run with PYTHONHASHSEED=0)."""
import json, time, os
os.environ.setdefault("PYTHONHASHSEED", "0")
from multiprocessing import Pool
import gen
from gen import make, BANDS

# the worked example: a small 5x5 lantern walk solved with the T1 rules alone (the How to Play text describes it)
gen.BANDS["Example"] = dict(n=5, need=1, whatif=(0, 0), count=1, fill=(0.5, 0.7), minpearls=5, mincover=0.5)
EX_SEED = 8
BASES = (("Easy", 1900), ("Medium", 19000), ("Hard", 190000), ("Expert", 1900000))

if __name__ == "__main__":
    t0 = time.time(); out = {}
    ex = make(("Example", EX_SEED)); assert ex, "example seed failed"
    out["Example"] = [ex]
    with Pool(8) as pool:
        for band, base in BASES:
            want_pool = BANDS[band]["count"] * 3
            res = []; nxt = base; rounds = 0
            while len(res) < want_pool and rounds < 200:
                m = 64
                chunk = pool.map(make, [(band, nxt + i) for i in range(m)], chunksize=1)
                res += [r for r in chunk if r]; nxt += m; rounds += 1
            res = res[:want_pool]          # deterministic: first want_pool hits in seed order
            print(f"  {band}: {len(res)} candidates (seeds {base}..{nxt - 1})", flush=True)
            seen = set(); uniq = []
            for r in res:
                key = (r["n"], json.dumps(r["pearls"]))
                if key in seen: continue
                seen.add(key); uniq.append(r)
            uniq.sort(key=lambda r: (r["grade"]["whatif"], r["grade"]["t2"], -r["nclues"], r["seed"]))
            want = BANDS[band]["count"]
            assert len(uniq) >= want, (band, len(uniq))
            idx = [round(i * (len(uniq) - 1) / (want - 1)) for i in range(want)]
            out[band] = [uniq[i] for i in idx]
            print(band, len(out[band]), round(time.time() - t0, 1), "s", flush=True)
    num = 1
    for band in ("Easy", "Medium", "Hard", "Expert"):
        for r in out[band]:
            r["num"] = num; num += 1
    out["Example"][0]["num"] = 0
    json.dump(out, open("../data.json", "w"))
    print("wrote ../data.json", num - 1, "puzzles", round(time.time() - t0, 1), "s")
