"""Adds the small worked example used on the how-to page to ../data.json."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen
HERE = os.path.dirname(os.path.abspath(__file__))
TITLE, PASSAGE = "Tea Time", "A pot of tea makes any quiet hour feel like home."
path = os.path.join(HERE, "..", "data.json")
D = json.load(open(path))
used = set(a for p in D["puzzles"] for a in p["answers"])
for seed in range(2000):
    ans = gen.solve(PASSAGE, TITLE, used, seed)
    if ans: break
assert ans
rng = random.Random(7)
txt = gen.letters(PASSAGE); pos = {}
for j, ch in enumerate(txt): pos.setdefault(ch, []).append(j + 1)
for ch in pos: rng.shuffle(pos[ch])
D["example"] = dict(title=TITLE, passage=PASSAGE, answers=ans, numbers=[[pos[ch].pop() for ch in a] for a in ans], number=0, level="Example")
json.dump(D, open(path, "w"), indent=1)
print(ans)
