"""Generate 120 word-ladder puzzles for The Word Ladders of Frostwood -> ../data.json
Run from src/: PYTHONHASHSEED=0 python3 gen.py
"""
import json, os, random, string
from collections import deque, defaultdict, Counter

SEED = 20261231
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
TITLE = "The Word Ladders of Frostwood"
SUBTITLE = "120 Cozy One-Letter-Change Word Puzzles for Kindle: Winter Word Games, Easy to Expert, with Tap-to-Jump Hints and Answers"

# Word length, allowed shortest lengths, number of decoys.
BANDS = {
    "Easy": dict(count=30, length=4, lengths=[3], decoys=3),
    "Medium": dict(count=30, length=4, lengths=[4], decoys=5),
    "Hard": dict(count=30, length=4, lengths=[5], decoys=7),
    "Expert": dict(count=30, length=5, lengths=[5, 6], decoys=9),
}
WINTER = set("""snow cold warm fire wood pine tree cake bake bread tea milk soup wool coat hats hat mint
hill hills lake lakes star stars moon night light lamp glow home homes quilt sled shed train rail
bell bells bell book books read rest sleep song sing wind white blue frost froze ice cabin lodge
cup cups mug mugs dish pot pots oven toast jam jars jar nuts nut seed seeds leaf leaves twig
bird birds owl owls bear deer fox robin nest nests soft kind calm cozy cosy peace sweet honey
spice apple pear cake pie pies roll rolls bun buns rice oat oats meal meals supper dinner lunch
shop shops store mail post post card cards page pages pen paper clock time day days week
scarf sock socks shoe shoes boots boot glove hand hands walk walks trail path paths road roads
mountain peak peaks stone stones rock rocks river water field fields forest woods green gold
""".split())

SETTINGS = {
 "Easy": ["the lodge library", "the breakfast room", "the great hall at Frostwood Lodge", "the lodge kitchen",
          "the sun room", "the reading nook", "the lodge porch", "the music room", "the bakehouse", "the sewing room"],
 "Medium": ["the village green", "the bakery", "the general store", "the village library", "the wool shop",
            "the post office", "the skating-pond kiosk", "the toy maker's workshop", "the village hall", "the flower shop"],
 "Hard": ["Frostwood Station", "Halfway Halt", "the station café", "the waiting room", "the parcel office",
          "the booking office", "the dining car", "the observation car", "the ticket hall", "the station library"],
 "Expert": ["Summit Ridge hut", "the ranger's cabin", "the High Pass shelter", "Pine Hollow camp", "the observatory",
            "the trail cabin", "the mountain tea hut", "the sledge shed", "the upper meadow hut", "the snowshoe lodge"],
}

def diff(a, b):
    return sum(x != y for x, y in zip(a, b))

def neighbors(words):
    words = sorted(words)
    ws = set(words)
    g = {w: [] for w in words}
    for w in words:
        for i in range(len(w)):
            for c in string.ascii_lowercase:
                if c == w[i]: continue
                v = w[:i] + c + w[i+1:]
                if v in ws:
                    g[w].append(v)
        g[w].sort()
    return g

def analyze(start, end, bank):
    """BFS shortest distance and number of shortest paths."""
    g = neighbors([start, end] + list(bank))
    dist = {start: 0}
    count = {start: 1}
    parent = {}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                count[v] = 0
                parent[v] = u
                q.append(v)
            if dist[v] == dist[u] + 1:
                count[v] += count[u]
    if end not in dist:
        return None, 0, [], g, dist
    p = [end]
    while p[-1] != start:
        p.append(parent[p[-1]])
    p.reverse()
    return dist[end], count[end], p, g, dist

def band_of(length, steps, bank_size):
    for name, b in BANDS.items():
        if length == b["length"] and steps in b["lengths"] and bank_size == steps - 1 + b["decoys"]:
            return name
    return None

def describe_steps(path):
    out = []
    for a, b in zip(path, path[1:]):
        i = next(i for i in range(len(a)) if a[i] != b[i])
        out.append(f"{a.upper()} → {b.upper()}: change letter {i+1}, {a[i].upper()} to {b[i].upper()}.")
    return out

def make_puzzle(p):
    path = p["path"]
    first = path[1]
    i = next(i for i in range(len(first)) if first[i] != path[0][i])
    p["steps"] = describe_steps(path)
    p["hint"] = (f"Begin by changing letter {i+1} of {path[0].upper()}, the {path[0][i].upper()}. "
                 f"Only one shortest ladder exists, and its first change is in that position.")
    return p

WORDS = [w.strip() for w in open(os.path.join(HERE, "words.txt"), encoding="utf-8") if w.strip()]
GRAPHS = {}
for L in (4, 5):
    GRAPHS[L] = neighbors([w for w in WORDS if len(w) == L])

def full_distances(g, start):
    d = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in d:
                d[v] = d[u] + 1
                q.append(v)
    return d

def candidate(rng, band, usage):
    b = BANDS[band]
    L = b["length"]
    g = GRAPHS[L]
    steps = rng.choice(b["lengths"])
    pool = [w for w in sorted(g) if len(g[w]) >= 2 and usage[w] < 5]
    winter = [w for w in pool if w in WINTER]
    start = rng.choice(winter) if winter and rng.random() < 0.75 else rng.choice(pool)
    ds = full_distances(g, start)
    targets = [w for w in sorted(ds) if ds[w] == steps and diff(start, w) >= min(steps, 3)
               and usage[w] < 5]
    if not targets:
        return None
    tw = [w for w in targets if w in WINTER]
    end = rng.choice(tw) if tw and rng.random() < 0.45 else rng.choice(targets)
    de = full_distances(g, end)
    path = [start]
    while path[-1] != end:
        u = path[-1]
        opts = [v for v in g[u] if de.get(v, 999) == de[u] - 1]
        weights = [3 if v in WINTER else 1 for v in opts]
        path.append(rng.choices(opts, weights=weights, k=1)[0])
    if any(usage[w] >= 4 for w in path):
        return None

    bank = list(path[1:-1])
    decoys = []
    # Prefer decoys connected to the ladder, so the list offers real choices.
    nearby = sorted({v for u in path for v in g[u]} - set(path))
    second = sorted({v for u in nearby for v in g[u]} - set(path) - set(nearby))
    rng.shuffle(nearby)
    rng.shuffle(second)
    # Keep a useful number of nearby decoys, but some puzzles need second-ring words.
    order = nearby[:] + second[:]
    for v in order:
        if len(decoys) >= b["decoys"]:
            break
        if usage[v] >= 8:
            continue
        trial = bank + [v]
        d, c, p, _, _ = analyze(start, end, trial)
        if d == steps and c == 1 and p == path:
            bank.append(v)
            decoys.append(v)
    if len(decoys) != b["decoys"]:
        return None

    d, c, p, local, dist = analyze(start, end, bank)
    # Require decoys to be reachable from some part of the puzzle and provide branching.
    branching = sum(max(0, len(local[u]) - (1 if j in (0, len(path)-1) else 2)) for j, u in enumerate(path))
    min_branch = {"Easy": 2, "Medium": 3, "Hard": 4, "Expert": 5}[band]
    if branching < min_branch:
        return None
    if any(len(local[v]) == 0 for v in bank):
        return None
    # Avoid a trivial puzzle where every position changes only once? No: that is normal.
    return make_puzzle(dict(band=band, start=start, end=end, bank=sorted(bank), path=path,
                            shortest=d, branching=branching))

def main():
    rng = random.Random(SEED)
    puzzles = []
    usage = Counter()
    seen_pairs = set()

    # Generate example first, with a separate deterministic stream.
    erng = random.Random(SEED + 1)
    example = None
    while example is None:
        example = candidate(erng, "Easy", Counter())
        if example and not (example["start"] in {"snow", "cold", "warm", "pine", "cake", "book", "lamp", "coat"} and example["end"] in (WINTER | {"home", "cake", "bake", "milk", "moon"})):
            example = None
    example.update(num=0, setting="the lodge library")
    seen_pairs.add(tuple(sorted((example["start"], example["end"]))))

    num = 0
    for band in BANDS:
        made = 0
        attempts = 0
        while made < BANDS[band]["count"]:
            attempts += 1
            if attempts > 20000:
                raise RuntimeError(f"Could not generate {band}: {made}")
            p = candidate(rng, band, usage)
            if p is None:
                continue
            pair = tuple(sorted((p["start"], p["end"])))
            if pair in seen_pairs:
                continue
            # Keep ladders varied: reject substantial overlap with an earlier solution.
            ps = set(p["path"])
            if any(len(ps & set(q["path"])) >= (3 if len(ps) <= 4 else 4)
                   for q in [example] + puzzles):
                continue
            num += 1
            made += 1
            seen_pairs.add(pair)
            p["num"] = num
            p["setting"] = SETTINGS[band][(made - 1) % len(SETTINGS[band])]
            puzzles.append(p)
            usage.update([p["start"], p["end"]] + p["bank"])
        print(band, made, "attempts", attempts, flush=True)

    data = dict(title=TITLE, subtitle=SUBTITLE, author="Blake La Pierre", seed=SEED,
                total=len(puzzles), counts={b: sum(p["band"] == b for p in puzzles) for b in BANDS},
                example=example, puzzles=puzzles)
    with open(os.path.join(ROOT, "data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

if __name__ == "__main__":
    main()
