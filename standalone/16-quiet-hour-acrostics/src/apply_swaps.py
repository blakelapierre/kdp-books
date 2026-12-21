"""2026-12-07: applies hand-picked answer swaps found by a pooled-letter search (same letters, same first letters),
then renumbers that puzzle's squares the same way gen.py does. Usage: python3 apply_swaps.py"""
import json, os, random, re
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); PATH = os.path.join(HERE, "..", "data.json")
SWAPS = {2: {"PINTS": "PAINTS", "RATES": "REST"},
         17: {"STRIKER": "SKIRTS", "COOLS": "COOLER"},
         34: {"TAXPAYERS": "TRACTION", "HISTORY": "HEYDAY", "EVIDENCE": "EXPRESSIVE"}}
L = lambda s: re.sub("[^A-Z]", "", s.upper())
D = json.load(open(PATH))
for num, sw in SWAPS.items():
    P = D["puzzles"][num - 1]; assert P["number"] == num
    if not any(a in sw for a in P["answers"]): continue
    new = [sw.get(a, a) for a in P["answers"]]
    assert Counter("".join(new)) == Counter(L(P["passage"])), num
    assert all(a[0] == b[0] for a, b in zip(new, P["answers"]))
    P["answers"] = new
    rr = random.Random(1000 + num - 1); txt = L(P["passage"]); pos = {}
    for j, ch in enumerate(txt): pos.setdefault(ch, []).append(j + 1)
    for ch in pos: rr.shuffle(pos[ch])
    P["numbers"] = [[pos[ch].pop() for ch in a] for a in new]
    print(num, new)
json.dump(D, open(PATH, "w"), indent=1)
