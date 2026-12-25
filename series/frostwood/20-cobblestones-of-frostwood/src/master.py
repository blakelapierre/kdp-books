"""Generate all puzzles, grade them, order by difficulty within each band, write ../data.json.
Deterministic: fixed seed ranges per band (run with PYTHONHASHSEED=0).
Candidates are cached in ../tmp/cands-<band>.json so an interrupted run can resume."""
import json, time, os, sys
os.environ.setdefault("PYTHONHASHSEED", "0")
from multiprocessing import Pool
import gen
from gen import make, BANDS

EXTRA = 16   # candidates beyond the band count, spread evenly by difficulty
gen.BANDS["Example"] = dict(n=5, count=1)
TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tmp")

def key(r): return (r["grade"]["trials"], r["grade"]["t2"], r["grade"]["steps"], r["seed"])

if __name__ == "__main__":
    os.makedirs(TMP, exist_ok=True)
    t0 = time.time()
    out = {}
    s = 1
    while True:
        e = make(("Example", s))
        if e: break
        s += 1
    out["Example"] = [e]
    print("example seed", s, e["given"], e["reg"], e["sol"], e["grade"], flush=True)
    with Pool(6) as pool:
        for band, base in (("Easy", 1000), ("Medium", 20000), ("Hard", 300000), ("Expert", 4000000)):
            want_pool = BANDS[band]["count"] + EXTRA
            cache = os.path.join(TMP, f"cands-{band}.json")
            st = json.load(open(cache)) if os.path.exists(cache) else dict(res=[], nxt=base)
            res, nxt = st["res"], st["nxt"]
            while len(res) < want_pool:
                m = 12
                chunk = pool.map(make, [(band, nxt + i) for i in range(m)], chunksize=1)
                res += [r for r in chunk if r]; nxt += m
                json.dump(dict(res=res, nxt=nxt), open(cache, "w"))
                print(f"  {band}: {len(res)} after seeds {base}..{nxt - 1} ({round(time.time() - t0)} s)", flush=True)
            res = res[:want_pool]
            seen = set(); uniq = []
            for r in res:
                kk = (r["n"], tuple(map(tuple, r["reg"])), tuple(map(tuple, r["given"])))
                if kk in seen: continue
                seen.add(kk); uniq.append(r)
            uniq.sort(key=key)
            want = BANDS[band]["count"]
            assert len(uniq) >= want, (band, len(uniq))
            idx = [round(i * (len(uniq) - 1) / (want - 1)) for i in range(want)]
            out[band] = [uniq[i] for i in idx]
            print(band, len(out[band]), round(time.time() - t0, 1), "s", flush=True)
            json.dump(out, open("../data.json", "w"))
    num = 1
    for band in ("Easy", "Medium", "Hard", "Expert"):
        for r in out[band]:
            r["num"] = num; num += 1
    out["Example"][0]["num"] = 0
    json.dump(out, open("../data.json", "w"))
    print("wrote ../data.json", num - 1, "puzzles", round(time.time() - t0, 1), "s")
