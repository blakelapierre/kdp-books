import json, sys, os
import gen
title = sys.argv[1]
CACHE = os.path.join(gen.HERE, "..", "tmp", "answers-cache.json")
c = json.load(open(CACHE))
titles = [t for t, _ in gen.P]
used = set()
for t in titles:
    if t != title and t in c and all(a in gen.words for a in c[t]): used |= set(c[t])
passage = dict(gen.P)[title]
for seed in range(5000):
    ans = gen.solve(passage, title, used, seed * 31 + 5, budget=8000)
    if ans:
        json.dump(dict(title=title, answers=ans), open(os.path.join(gen.HERE, "..", "tmp", "retry-%s.json" % title.replace(" ", "_").replace("'", "")), "w"))
        print(title, ans); break
