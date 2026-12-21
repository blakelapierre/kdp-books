"""Builds the 50 acrostics -> ../data.json.  For each passage, finds one clue answer per title letter
(answer i starts with title letter i) so that the answers use every letter of the passage exactly once.
Answers come from the ENABLE word list (public domain) filtered to common words with wordfreq.
Then assigns each answer letter to a diagram square (numbered in reading order)."""
import json, os, re, random, sys
from collections import Counter
from wordfreq import zipf_frequency
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from passages import P
HERE = os.path.dirname(os.path.abspath(__file__))
BAN = set(w.strip().lower() for w in open(os.path.join(HERE, "badwords.txt")) if w.strip())
EXTRA_BAN = set(open(os.path.join(HERE, "exclude.txt")).read().split()) if os.path.exists(os.path.join(HERE, "exclude.txt")) else set()
_st = open(os.path.join(HERE, "exclude_stems.txt")).read().split()
STEMS = [w for w in _st if not w.startswith("=")]
EXACT = set(w[1:] for w in _st if w.startswith("="))
SAFE_BAN_PREFIX = set()
VIOLENT = "kill murder dead death die dying gun guns rifle shoot shot stab knife bomb blood bloody war wars weapon weapons slay slain corpse grave poison assault attack fight fights fighting punch crime crimes criminal prison jail drug drugs beer wine vodka whiskey sexy sex naked nude hell damn suicide victim victims terror torture hate rape abuse cancer disease".split()
def letters(s): return re.sub("[^A-Z]", "", s.upper())
words = {}
for w in open(os.path.join(HERE, "enable1.txt")):
    w = w.strip()
    if not (4 <= len(w) <= 11) or not w.isalpha(): continue
    if w in BAN or w in EXTRA_BAN or any(v == w or (len(v) >= 4 and w.startswith(v)) for v in VIOLENT): continue
    if any(w.startswith(b) for b in BAN if len(b) >= 5 and b not in SAFE_BAN_PREFIX) or any(w.startswith(st) for st in STEMS) or w in EXACT: continue
    z = zipf_frequency(w, "en")
    if z < 2.5: continue
    words[w.upper()] = z
print("vocab", len(words))
byfirst = {}
anag = {}
for w, z in words.items():
    if z >= 3.1: byfirst.setdefault(w[0], []).append(w)
    anag.setdefault((w[0], "".join(sorted(w))), []).append(w)
for kk in anag: anag[kk].sort(key=lambda w: -words[w])
RARE = Counter({c: v for c, v in zip("ETAOINSRHLDCUMFPGWYBVKXJQZ", range(26))})

import numpy as np
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def vec(w):
    v = np.zeros(26, dtype=np.int16)
    for ch in w: v[ord(ch) - 65] += 1
    return v
_tot = np.zeros(26)
for w in words: _tot += vec(w)
PE = _tot / _tot.sum()
FW = {f: lst for f, lst in byfirst.items()}
FV = {f: np.array([vec(w) for w in lst]) for f, lst in byfirst.items()}
FL = {f: np.array([len(w) for w in lst]) for f, lst in byfirst.items()}
FZ = {f: np.array([words[w] for w in lst]) for f, lst in byfirst.items()}

def fits(w, rem):
    c = Counter(w)
    return all(rem[k] >= v for k, v in c.items())

def solve(passage, title, used, seed, budget=3000):
    rng = np.random.default_rng(seed)
    T = letters(title); k = len(T)
    pw = set(re.findall("[A-Z]+", passage.upper()))
    rem0 = vec(letters(passage))
    nodes = [0]
    def ok_word(w, chosen):
        if w in chosen or w in used: return False
        for p in pw:
            if w == p or (len(p) >= 5 and w[:5] == p[:5]) or (len(w) >= 5 and p.startswith(w)) or (len(p)>=4 and w.startswith(p) and len(w)-len(p)<=3): return False
        return True
    def key_of(rv):
        return "".join(A[j] * int(rv[j]) for j in range(26))
    def rec(i, rem, chosen):
        nodes[0] += 1
        if nodes[0] > budget: return None
        r = k - i; tot = int(rem.sum())
        if not (4 * r <= tot <= 11 * r): return None
        need = vec(T[i:])
        if (rem < need).any(): return None
        f = T[i]
        V = FV[f]; Ls = FL[f]
        m = (V <= rem).all(axis=1) & (Ls <= tot - 4 * (r - 1)) & (Ls >= tot - 11 * (r - 1))
        idx = np.nonzero(m)[0]
        if r == 2:
            g = T[i + 1]
            for j in rng.permutation(idx):
                w = FW[f][j]
                if not ok_word(w, chosen): continue
                rv = rem - V[j]
                for w2 in anag.get((g, key_of(rv)), []):
                    if w2 != w and ok_word(w2, chosen): return chosen + [w, w2]
            return None
        if len(idx) == 0: return None
        avg = tot / r
        scarce = (rem <= 2) & (rem > 0)
        rare_w = np.array([RARE[ch] for ch in A], dtype=float) * scarce
        after = rem[None, :] - V[idx]
        ta = (tot - Ls[idx])[:, None]
        exp = PE[None, :] * ta
        bal = (((after - exp) ** 2) / (exp + 1.0)).sum(axis=1)
        sc = FZ[f][idx] * 0.5 - bal * 0.25 - np.abs(Ls[idx] - avg) * 0.3 + rng.random(len(idx)) * 1.2
        order = idx[np.argsort(-sc)]
        tried = 0
        for j in order:
            w = FW[f][j]
            if not ok_word(w, chosen): continue
            tried += 1
            out = rec(i + 1, rem - V[j], chosen + [w])
            if out: return out
            if nodes[0] > budget or tried >= 6: return None
        return None
    return rec(0, rem0, [])

def main():
    order = sorted(range(len(P)), key=lambda i: len(letters(P[i][1])) / len(letters(P[i][0])))
    order = sorted(order, key=lambda i: 0 if P[i][0] == "Apple Picking" else 1)  # hardest passage first so its verified answer set is kept
    out = []; used = set(); FAILS = []
    prev = {}
    CACHE = os.path.join(HERE, "..", "tmp", "answers-cache.json")
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    if os.path.exists(CACHE):
        prev = json.load(open(CACHE))
    for n, i in enumerate(order):
        title, passage = P[i]
        ans = None
        if title in prev and Counter("".join(prev[title])) == Counter(letters(passage)) and not (set(prev[title]) & (used | EXTRA_BAN_U)) and all(a in words for a in prev[title]):
            ans = prev[title]
        for seed in range(1500):
            if ans: break
            ans = solve(passage, title, used, seed * 7919 + i, budget=3000 if seed < 200 else 8000)
        if not ans:
            print("FAILED", title, flush=True); FAILS.append(title); continue
        used |= set(ans)
        prev[title] = ans; json.dump(prev, open(CACHE, "w"), indent=0)
        out.append(dict(title=title, passage=passage, answers=ans))
        print(n + 1, title, ans, flush=True)
    if FAILS:
        print("FAILS", FAILS); sys.exit(1)
    out.sort(key=lambda p: len(letters(p["passage"])) / len(letters(p["title"])))
    # assign squares
    for n, p in enumerate(out):
        rng = random.Random(1000 + n)
        txt = letters(p["passage"])
        pos = {}
        for j, ch in enumerate(txt): pos.setdefault(ch, []).append(j + 1)
        for ch in pos: rng.shuffle(pos[ch])
        nums = []
        for a in p["answers"]:
            nums.append([pos[ch].pop() for ch in a])
        p["numbers"] = nums
        p["number"] = n + 1
        p["level"] = "Gentle" if n < 18 else ("Steady" if n < 36 else "Deep")
    json.dump(dict(puzzles=out), open(os.path.join(HERE, "..", "data.json"), "w"), indent=1)

EXTRA_BAN_U = set(w.upper() for w in EXTRA_BAN)
if __name__ == "__main__":
    main()
