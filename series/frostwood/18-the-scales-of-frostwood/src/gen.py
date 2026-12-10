"""Generate the 120 balance-scale puzzles for The Scales of Frostwood -> ../data.json
Run from src/: PYTHONHASHSEED=0 python3 gen.py
"""
import json, os, random, sys
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scales import rate, rank, reduce_eq, single

SEED = 20261210
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

ITEMS = {
    "Easy": [("mug", "mugs"), ("teacup", "teacups"), ("spoon", "spoons"), ("candle", "candles"), ("honey jar", "honey jars"),
             ("jam jar", "jam jars"), ("biscuit", "biscuits"), ("bread roll", "bread rolls"), ("teapot", "teapots"),
             ("cocoa tin", "cocoa tins"), ("sugar bowl", "sugar bowls"), ("saucer", "saucers")],
    "Medium": [("mitten", "mittens"), ("sock", "socks"), ("scarf", "scarves"), ("pinecone", "pinecones"), ("apple", "apples"),
               ("pear", "pears"), ("soap bar", "soap bars"), ("yarn ball", "yarn balls"), ("thread spool", "thread spools"),
               ("brass bell", "brass bells"), ("wooden spoon", "wooden spoons"), ("button tin", "button tins")],
    "Hard": [("ticket punch", "ticket punches"), ("whistle", "whistles"), ("timetable", "timetables"), ("peaked cap", "peaked caps"),
             ("oil can", "oil cans"), ("signal lamp", "signal lamps"), ("pocket watch", "pocket watches"), ("coin purse", "coin purses"),
             ("parcel", "parcels"), ("luggage tag", "luggage tags"), ("ticket book", "ticket books"), ("postcard pack", "postcard packs")],
    "Expert": [("snowshoe", "snowshoes"), ("compass", "compasses"), ("map case", "map cases"), ("flask", "flasks"), ("oat bag", "oat bags"),
               ("rope coil", "rope coils"), ("wool hat", "wool hats"), ("hand warmer", "hand warmers"), ("lantern", "lanterns"),
               ("glove", "gloves"), ("trail tin", "trail tins"), ("candle box", "candle boxes")],
}
SETTINGS = {
    "Easy": ["the lodge kitchen", "the lodge pantry", "the tea table by the great fire", "the breakfast room", "the cocoa bar",
             "the baking corner", "the scullery", "the sun-room tea trolley", "the housekeeper's parlour", "the lodge larder"],
    "Medium": ["the general store counter", "the village post office", "the wool shop", "the winter market", "the bakery",
               "the village hall", "the cobbler's bench", "the skating-pond kiosk", "the toy maker's workshop", "the corner grocer"],
    "Hard": ["the parcel office at Frostwood Station", "the luggage van", "the signal box", "the station café", "the booking office",
             "Halfway Halt", "the guard's van", "the lamp room", "the lost-property office", "the engine shed"],
    "Expert": ["the Summit Ridge hut", "the ranger's hut", "the High Pass shelter", "the mountain supply store", "the observatory",
               "the trail cabin", "Pine Hollow camp", "the ski-patrol hut", "the Long Hill sledge shed", "the snowshoe trail lodge"],
}
WHO = {"Easy": "the cook", "Medium": "the shopkeeper", "Hard": "the stationmaster", "Expert": "the hut warden"}
# band: count, items, (min, max weight), kinds per scale, max brass, max combines
BANDS = {
    "Easy":   dict(count=30, n=2, w=(2, 9), kinds=(1, 2), brass=30, neg=0.2, deco=0.0),
    "Medium": dict(count=30, n=3, w=(2, 12), kinds=(1, 3), brass=45, neg=0.3, deco=0.15),
    "Hard":   dict(count=30, n=4, w=(2, 15), kinds=(2, 3), brass=55, neg=0.35, deco=0.15),
    "Expert": dict(count=30, n=5, w=(2, 18), kinds=(2, 4), brass=60, neg=0.35, deco=0.15),
}
PLACE = {"Easy": "the Lodge", "Medium": "the Village", "Hard": "the Railway", "Expert": "the Mountain"}

def make_scale(rng, b, n, w, nk):
    idx = sorted(rng.sample(range(n), nk))
    a = [0] * n
    for i in idx:
        a[i] = rng.randint(1, 3) * (-1 if rng.random() < b["neg"] else 1)
    c = sum(x * y for x, y in zip(a, w))
    if all(x <= 0 for x in a) or (c < 0 and rng.random() < 0.5):
        a = [-x for x in a]; c = -c
    if all(x <= 0 for x in a):
        return None
    # pans
    left, right = [0] * n, [0] * n
    for i in range(n):
        if a[i] > 0: left[i] = a[i]
        elif a[i] < 0: right[i] = -a[i]
    for i in range(n):
        if a[i] > 0 and rng.random() < b["deco"]:
            left[i] += 1; right[i] += 1
    lb, rb = (0, c) if c >= 0 else (-c, 0)
    if max(lb, rb) > b["brass"] or sum(left) > 6 or sum(right) > 6:
        return None
    return {"a": a, "c": c, "left": left, "right": right, "lbrass": lb, "rbrass": rb}

def term(cnt, sg, pl):
    return f"{cnt} {sg if cnt == 1 else pl}"

def pan_text(counts, brass, items):
    parts = [term(c, items[i][0], items[i][1]) for i, c in enumerate(counts) if c]
    if brass: parts.append(f"{brass} oz")
    return " + ".join(parts)

def scale_text(s, items):
    verb = "balances" if (sum(s["left"]) == 1 and not s["lbrass"]) else "balance"
    return f"{pan_text(s['left'], s['lbrass'], items)} {verb} {pan_text(s['right'], s['rbrass'], items)}."

def eq_text(coef, i, c2, items):
    if coef < 0: coef, c2 = -coef, -c2
    return coef, c2, f"{term(coef, items[i][0], items[i][1])} = {c2} oz"

def known_phrase(idxs, known, items):
    bits = [f"each {items[j][0]} at {int(known[j])} oz" for j in idxs]
    if not bits: return ""
    return bits[0] if len(bits) == 1 else ", ".join(bits[:-1]) + " and " + bits[-1]

def scale_name(si, m):
    return f"Scale {si + 1}" if m == 1 else f"two lots of Scale {si + 1}"

def art(word):
    return ("an " if word[0] in "aeiou" else "a ") + word

def step_texts(steps, scales, items):
    """Return (walk-through lines, hint for the first step)."""
    out, hints = [], []
    known = {}
    for st in steps:
        kind, p, q, mult, i, coef, c2, v = st
        co, cc, eq = eq_text(coef, i, c2, items)
        res = f"so {art(items[i][0])} weighs {int(v)} oz."
        if kind == "peel":
            sc = scales[p]
            used = [j for j in range(len(items)) if sc["a"][j] != 0 and j in known]
            both = [j for j in range(len(items)) if sc["left"][j] and sc["right"][j]]
            kp = known_phrase(used, known, items)
            off = ""
            if both:
                off = ". Take " + " and ".join(term(min(sc["left"][j], sc["right"][j]), items[j][0], items[j][1]) for j in both) + " off each pan"
            if not kp:
                t = f"Scale {p + 1} holds only {items[i][1]}{off}: it comes down to {eq}, {res}"
                h = f"Start with Scale {p + 1}: it holds only one kind of item."
            else:
                t = f"Scale {p + 1}: with {kp}, it comes down to {eq}, {res}"
                h = f"Start with Scale {p + 1}."
        else:
            m1, m2, sg = mult
            a = [m1 * x + sg * m2 * y for x, y in zip(scales[p]["a"], scales[q]["a"])]
            used = [j for j in range(len(items)) if a[j] != 0 and j in known]
            gone = [j for j in range(len(items)) if (scales[p]["a"][j] or scales[q]["a"][j]) and a[j] == 0]
            if sg == -1:
                head = f"Take {scale_name(q, m2)} away from {scale_name(p, m1)} (its left pan from the left pan, its right pan from the right pan)"
            else:
                head = f"Put {scale_name(p, m1)} and {scale_name(q, m2)} together on one big scale (left pans together, right pans together)"
            g = [items[j][1] for j in gone]
            gtxt = (g[0] if len(g) == 1 else ", ".join(g[:-1]) + " and " + g[-1]) if g else ""
            mid = f": the {gtxt} cancel out" if g else ""
            kp = known_phrase(used, known, items)
            tail = f"; with {kp}, " if kp else ", and "
            t = f"{head}{mid}{tail}it comes down to {eq}, {res}"
            h = f"{head}. " + (f"The {gtxt} cancel out" if g else "Most things cancel out") + (", and you can swap in what you already know." if kp else ".")
        known[i] = v
        out.append(t); hints.append(h)
    # hint: the first step; in Hard/Expert, if the first step is a plain peel, hint the first combine too
    hint = hints[0]
    kinds = [s[0] for s in steps]
    if kinds[0] == "peel" and "combine" in kinds:
        hint += " After that, " + hints[kinds.index("combine")][0].lower() + hints[kinds.index("combine")][1:]
    return out, hint

def main():
    rng = random.Random(SEED)
    puzzles, seen = [], set()
    num = 0
    for band, b in BANDS.items():
        n = b["n"]; got = 0; si_ = 0
        tries = 0
        while got < b["count"]:
            tries += 1
            w = rng.sample(range(b["w"][0], b["w"][1] + 1), n)
            scales = []
            for k in range(n):
                if band in ("Easy", "Medium") and k == 0:
                    nk = 1
                else:
                    nk = rng.randint(max(2, b["kinds"][0]), min(n, b["kinds"][1]))
                s = None
                for _ in range(50):
                    s = make_scale(rng, b, n, w, nk)
                    if s: break
                if not s: break
                scales.append(s)
            if len(scales) < n: continue
            rng.shuffle(scales)
            eqs = [(s["a"], s["c"]) for s in scales]
            if rank(eqs, n) != n: continue
            singles = sum(1 for a, c in eqs if single(a) is not None)
            cmb, steps = rate(eqs, n)
            if cmb is None: continue
            ok = {"Easy": cmb == 0 and singles == 1, "Medium": cmb == 0 and singles == 1,
                  "Hard": cmb == 1 and singles == 0, "Expert": cmb in (2, 3) and singles == 0}[band]
            if not ok: continue
            if band == "Medium" and len(steps) != 3: continue
            # every item must appear in at least two scales in Hard and Expert
            if band in ("Hard", "Expert") and any(sum(1 for a, c in eqs if a[i]) < 2 for i in range(n)): continue
            sig = (band, tuple(sorted((tuple(s["left"]), tuple(s["right"]), s["lbrass"], s["rbrass"]) for s in scales)))
            if sig in seen: continue
            seen.add(sig)
            items = rng.sample(ITEMS[band], n)
            setting = SETTINGS[band][si_ % len(SETTINGS[band])]; si_ += 1
            num += 1; got += 1
            texts, hint = step_texts(steps, scales, items)
            puzzles.append({
                "num": num, "band": band, "place": PLACE[band], "items_n": n, "setting": setting, "who": WHO[band],
                "items": [{"name": s, "plural": p, "weight": int(x)} for (s, p), x in zip(items, w)],
                "scales": [{"text": scale_text(s, items), "left": s["left"], "right": s["right"],
                            "lbrass": s["lbrass"], "rbrass": s["rbrass"]} for s in scales],
                "combines": cmb, "steps": texts, "hint": hint,
                "step_kinds": [st[0] for st in steps],
            })
        print(band, got, "tries", tries, flush=True)
    counts = {bd: sum(1 for p in puzzles if p["band"] == bd) for bd in BANDS}
    data = {"title": "The Scales of Frostwood",
            "subtitle": "120 Cozy Balance Scale Logic Puzzles for Kindle: Winter Weighing Brain Teasers, Easy to Expert, with Tap-to-Jump Hints and Answers",
            "seed": SEED, "total": len(puzzles), "counts": counts,
            "bands": {bd: {"items": v["n"], "scales": v["n"], "weights": list(v["w"]), "max_brass": v["brass"]} for bd, v in BANDS.items()},
            "puzzles": puzzles}
    json.dump(data, open(os.path.join(ROOT, "data.json"), "w"), indent=1, ensure_ascii=False)
    print("wrote data.json", counts)

if __name__ == "__main__":
    main()
