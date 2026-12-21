"""Local repair: replaces unsuitable answers in one puzzle by re-solving only a few clue slots (the bad ones plus
up to 3 neighbours) over their pooled letters, so most of the puzzle stays as built. Uses a stricter vocabulary:
words gen.py allows, zipf >= 3.0, and present in lowercase in the Hunspell en_US dictionary (no proper nouns).
Usage: python3 repair.py NUM WORD [WORD ...]   (WORDs are the answers to replace). Rewrites ../data.json."""
import json, os, random, re, sys, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
HERE = gen.HERE; PATH = os.path.join(HERE, "..", "data.json")
BANX = set(w.upper() for w in open(os.path.join(HERE,'exclude.txt')).read().split())
NOTH = set(open(os.path.join(HERE, "..", "tmp", "not_in_hunspell.txt")).read().upper().split())
V = {w: z for w, z in gen.words.items() if z >= 3.0 and w not in NOTH}
BYF = {}
AN = {}
for w, z in V.items():
    BYF.setdefault(w[0], []).append(w); AN.setdefault((w[0], "".join(sorted(w))), []).append(w)
for k in BYF: BYF[k].sort(key=lambda w: -V[w])
for k in AN: AN[k].sort(key=lambda w: -V[w])

def main(num, badwords):
    D = json.load(open(PATH))
    P = [p for p in D["puzzles"] if p["number"] == num][0]
    ans = P["answers"]; n = len(ans)
    bad = [i for i, a in enumerate(ans) if a in badwords]
    assert bad, "no such words"
    used = set(a for p in D["puzzles"] for a in p["answers"]) - set(ans)
    pw = set(re.findall("[A-Z]+", P["passage"].upper()))
    def ok(w, chosen):
        if w in chosen or w in used or w in badwords or w in BANX: return False
        for p in pw:
            if w == p or (len(p) >= 5 and w[:5] == p[:5]) or (len(w) >= 5 and p.startswith(w)) or (len(p) >= 4 and w.startswith(p) and len(w) - len(p) <= 3): return False
        return True
    def sub(slots, pool, keep):
        L = [ans[i][0] for i in slots]
        cnt = [0]
        def rec(j, rem, chosen):
            cnt[0] += 1
            if cnt[0] > 20000: return None
            if j == len(slots) - 1:
                key = (L[j], "".join(sorted(rem.elements())))
                for w in AN.get(key, []):
                    if ok(w, chosen + keep): return chosen + [w]
                return None
            tot = sum(rem.values())
            for w in BYF[L[j]]:
                if len(w) > tot - 4 * (len(slots) - j - 1): continue
                c = Counter(w)
                if any(rem[k] < v for k, v in c.items()) or not ok(w, chosen + keep): continue
                r = rec(j + 1, rem - c, chosen + [w])
                if r: return r
            return None
        return rec(0, pool, [])
    others = [i for i in range(n) if i not in bad]
    rng = random.Random(num)
    for k in range(0, 6):
        combos = list(itertools.combinations(others, k)); rng.shuffle(combos)
        for extra in combos[:400]:
            slots = sorted(bad + list(extra))
            keep = [ans[i] for i in range(n) if i not in slots]
            pool = Counter("".join(ans[i] for i in slots))
            r = sub(slots, pool, keep)
            if r:
                new = list(ans)
                for i, w in zip(slots, r): new[i] = w
                assert Counter("".join(new)) == Counter(gen.letters(P["passage"]))
                P["answers"] = new
                rr = random.Random(1000 + num - 1)
                txt = gen.letters(P["passage"]); pos = {}
                for j, ch in enumerate(txt): pos.setdefault(ch, []).append(j + 1)
                for ch in pos: rr.shuffle(pos[ch])
                P["numbers"] = [[pos[ch].pop() for ch in a] for a in new]
                json.dump(D, open(PATH, "w"), indent=1)
                print(num, P["title"], "replaced", [ans[i] for i in slots], "->", r)
                return True
    print(num, "no repair found"); return False

if __name__ == "__main__":
    main(int(sys.argv[1]), set(w.upper() for w in sys.argv[2:]))
