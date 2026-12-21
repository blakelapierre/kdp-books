"""Re-solves only the puzzles whose answers were judged unsuitable (proper nouns, unpleasant or obscure words),
keeping every other puzzle exactly as built. Unsuitable words are listed in exclude.txt. Usage: python3 fix_answers.py N N ..."""
import json, os, random, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
HERE = gen.HERE
PATH = os.path.join(HERE, "..", "data.json")
D = json.load(open(PATH))
BAD = set(int(x) for x in sys.argv[1:])
KEEP_USED = set(a for p in D["puzzles"] if p["number"] not in BAD for a in p["answers"])
# also skip words not in the Hunspell en_US dictionary in lowercase (proper nouns, oddities) and excluded words
_n = os.path.join(HERE, "..", "tmp", "not_in_hunspell.txt")
if os.path.exists(_n): KEEP_USED |= set(open(_n).read().upper().split())
KEEP_USED |= set(open(os.path.join(HERE, "exclude.txt")).read().upper().split())

def work(num):
    p = [q for q in D["puzzles"] if q["number"] == num][0]
    for seed in range(4000):
        ans = gen.solve(p["passage"], p["title"], KEEP_USED, seed * 104729 + num, budget=3000 if seed < 300 else 8000)
        if ans: return num, ans
    return num, None

if __name__ == "__main__":
    todo = sorted(BAD); taken = set()
    while todo:
        nxt = []
        pool = Pool(min(8, len(todo)))
        for num, ans in pool.imap_unordered(work, todo):
            if not ans: print("FAILED", num); continue
            if set(ans) & taken: nxt.append(num); continue
            taken |= set(ans)
            p = [q for q in D["puzzles"] if q["number"] == num][0]
            p["answers"] = ans
            rng = random.Random(1000 + num - 1)
            txt = gen.letters(p["passage"]); pos = {}
            for j, ch in enumerate(txt): pos.setdefault(ch, []).append(j + 1)
            for ch in pos: rng.shuffle(pos[ch])
            p["numbers"] = [[pos[ch].pop() for ch in a] for a in ans]
            print(num, p["title"], ans, flush=True)
            json.dump(D, open(PATH, "w"), indent=1)
        pool.close()
        KEEP_USED |= taken
        todo = nxt
    json.dump(D, open(PATH, "w"), indent=1)
