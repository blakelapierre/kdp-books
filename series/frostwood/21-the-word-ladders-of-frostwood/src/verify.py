"""Independent verification of every word ladder -> ../verification.md.
Does not import the generator. Expands complete paths layer by layer.
Run from src/: PYTHONHASHSEED=0 python3 verify.py [--epub]
"""
import json, os, re, sys, zipfile, posixpath
from collections import Counter
from xml.etree import ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
EPUB = os.path.join(ROOT, "frostwood-21-the-word-ladders-of-frostwood.epub")
NS = {"h": "http://www.w3.org/1999/xhtml"}

RULES = {
    "Easy":   dict(length=4, steps=(3,), decoys=3, min_branch=2),
    "Medium": dict(length=4, steps=(4,), decoys=5, min_branch=3),
    "Hard":   dict(length=4, steps=(5,), decoys=7, min_branch=4),
    "Expert": dict(length=5, steps=(5, 6), decoys=9, min_branch=5),
}
BANNED = re.compile(r"\b(christmas|xmas|santa|noel|rudolph|nativity|murder\w*|kill\w*|blood\w*|"
                    r"dead|death|die[ds]?|guns?|knife|knives|war|wars|sword\w*|violen\w*|"
                    r"bomb\w*|stab\w*|corpse\w*|shoot\w*)\b", re.I)

def adjacent(a, b):
    return len(a) == len(b) and len([i for i in range(len(a)) if a[i] != b[i]]) == 1

def shortest(start, end, bank):
    nodes = [start] + list(bank) + [end]
    graph = {w: sorted(v for v in nodes if adjacent(w, v)) for w in nodes}
    layer = [[start]]
    reached = {start}
    while layer:
        nxt = []
        for path in layer:
            for v in graph[path[-1]]:
                if v not in reached:
                    nxt.append(path + [v])
        done = [p for p in nxt if p[-1] == end]
        if done:
            return len(done[0]) - 1, done
        reached.update(p[-1] for p in nxt)
        layer = nxt
    return None, []

def classify(length, steps, bank_size):
    return [name for name, r in RULES.items()
            if length == r["length"] and steps in r["steps"]
            and bank_size == steps - 1 + r["decoys"]]

def check(p, vocab):
    errors = []
    def need(cond, msg):
        if not cond:
            errors.append(msg)
    start, end, bank, path = p["start"], p["end"], p["bank"], p["path"]
    nodes = [start, end] + bank
    need(len(nodes) == len(set(nodes)), "duplicate words in puzzle")
    need(all(w in vocab for w in nodes), "word outside vocabulary")
    need(all(re.fullmatch("[a-z]+", w) and len(w) == len(start) for w in nodes), "invalid word")
    need(bank == sorted(bank), "word list is not alphabetical")
    d, sols = shortest(start, end, bank)
    need(len(sols) == 1, f"{len(sols)} shortest solutions")
    need(bool(sols) and sols[0] == path, "stored answer differs from solver")
    need(d == p["shortest"], "stored shortest length differs")
    need(bool(path) and path[0] == start and path[-1] == end, "wrong endpoints")
    need(all(adjacent(a, b) for a, b in zip(path, path[1:])), "invalid letter change")
    need(all(w in nodes for w in path), "answer uses a word outside the list")
    bands = classify(len(start), d, len(bank)) if d is not None else []
    need(bands == [p["band"]], f"difficulty {bands} != {p['band']}")
    branch = 0
    for j, u in enumerate(path):
        degree = sum(adjacent(u, v) for v in nodes)
        expected = 1 if j in (0, len(path) - 1) else 2
        branch += max(0, degree - expected)
    need(branch == p["branching"], "branching differs")
    need(branch >= RULES[p["band"]]["min_branch"], "too few alternative choices")
    need(all(any(adjacent(w, v) for v in nodes) for w in bank), "isolated word")
    expected_steps = []
    for a, b in zip(path, path[1:]):
        positions = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
        if len(positions) == 1:
            i = positions[0]
            expected_steps.append(f"{a.upper()} → {b.upper()}: change letter {i+1}, {a[i].upper()} to {b[i].upper()}.")
    need(p["steps"] == expected_steps, "walk-through mismatch")
    if len(path) > 1:
        i = next(i for i in range(len(start)) if path[0][i] != path[1][i])
        need(f"letter {i+1} of {start.upper()}, the {start[i].upper()}." in p["hint"], "hint mismatch")
    return errors, d, len(sols), branch

def check_epub(data, errors):
    checked = 0
    links = 0
    with zipfile.ZipFile(EPUB) as z:
        names = set(z.namelist())
        docs = {n: ET.fromstring(z.read(n)) for n in sorted(names)
                if n.endswith((".xhtml", ".opf", ".xml"))}
        ids = {}
        for n, doc in docs.items():
            seen = {}
            for el in doc.iter():
                if "id" in el.attrib:
                    if el.attrib["id"] in seen:
                        errors.append(f"EPUB duplicate id {n}#{el.attrib['id']}")
                    seen[el.attrib["id"]] = el
            ids[n] = seen
        for n, doc in docs.items():
            if not n.endswith(".xhtml"):
                continue
            txt = "".join(doc.find("h:body", NS).itertext())
            m = BANNED.search(txt)
            if m:
                errors.append(f"banned word in {n}: {m.group(0)}")
            for el in doc.iter():
                for attr in ("href", "src"):
                    if attr not in el.attrib:
                        continue
                    ref = el.attrib[attr]
                    if re.match(r"[a-z]+:", ref):
                        continue
                    f, _, frag = ref.partition("#")
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(n), f)) if f else n
                    links += 1
                    if target not in names:
                        errors.append(f"missing target {n}: {ref}")
                    elif frag and frag not in ids.get(target, {}):
                        errors.append(f"missing anchor {n}: {ref}")

        def field(el, name):
            for x in el.iter():
                if x.attrib.get("data-field") == name:
                    return x
            raise ValueError(f"missing field {name}")

        for p in data["puzzles"]:
            n = p["num"]
            pf = f"OEBPS/text/{p['band'].lower()}.xhtml"
            pz = ids[pf].get(f"p{n}")
            sol = ids["OEBPS/text/solutions.xhtml"].get(f"s{n}")
            hint = ids["OEBPS/text/hints.xhtml"].get(f"h{n}")
            if pz is None or sol is None or hint is None:
                errors.append(f"EPUB puzzle {n}: missing section")
                continue
            start = "".join(field(pz, "start").itertext()).strip().lower()
            end = "".join(field(pz, "end").itertext()).strip().lower()
            bank = [w.lower() for w in re.findall(r"[A-Z]+", "".join(field(pz, "bank").itertext()))]
            answer = [w.lower() for w in re.findall(r"[A-Z]+", "".join(field(sol, "answer").itertext()))]
            if (start, end, bank) != (p["start"], p["end"], p["bank"]):
                errors.append(f"EPUB puzzle {n}: printed words differ")
            d, sols = shortest(start, end, bank)
            if len(sols) != 1 or sols[0] != p["path"] or classify(len(start), d, len(bank)) != [p["band"]]:
                errors.append(f"EPUB puzzle {n}: printed puzzle failed solving")
            if answer != p["path"]:
                errors.append(f"EPUB puzzle {n}: printed answer differs")
            printed_steps = ["".join(li.itertext()) for li in sol.findall(".//h:ol/h:li", NS)]
            if printed_steps != p["steps"]:
                errors.append(f"EPUB puzzle {n}: printed walk-through differs")
            expected = [
                (pz, f"hints.xhtml#h{n}"),
                (pz, f"solutions.xhtml#s{n}"),
                (sol, f"{p['band'].lower()}.xhtml#p{n}"),
                (hint, f"{p['band'].lower()}.xhtml#p{n}"),
            ]
            for el, ref in expected:
                refs = [a.attrib.get("href") for a in el.iter() if a.tag.endswith("}a")]
                if ref not in refs:
                    errors.append(f"EPUB puzzle {n}: missing link {ref}")
            checked += 1
    return checked, links

def main():
    data = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
    vocab = set(open(os.path.join(HERE, "words.txt"), encoding="utf-8").read().split())
    puzzles = data["puzzles"]
    errors = []
    if len(puzzles) != 120 or data["total"] != 120:
        errors.append("expected 120 puzzles")
    if [p["num"] for p in puzzles] != list(range(1, 121)):
        errors.append("puzzle numbering")
    counts = Counter(p["band"] for p in puzzles)
    if counts != Counter({b: 30 for b in RULES}):
        errors.append(f"band counts {dict(counts)}")
    pairs = set()
    rows = []
    duplicates = 0
    passed = Counter()
    for p in [data["example"]] + puzzles:
        errs, d, ns, branch = check(p, vocab)
        pair = tuple(sorted((p["start"], p["end"])))
        if pair in pairs:
            duplicates += 1
            errs.append("duplicate start/end pair")
        pairs.add(pair)
        blob = " ".join([p["start"], p["end"], *p["bank"], p["setting"], p["hint"]])
        m = BANNED.search(blob)
        if m:
            errs.append("banned word: " + m.group(0))
        errors.extend(f"Puzzle {p['num']}: {e}" for e in errs)
        if p["num"]:
            if not errs:
                passed[p["band"]] += 1
            rows.append(f"| {p['num']} | {p['band']} | {p['start'].upper()} → {p['end'].upper()} | {len(p['start'])} | {d} | {len(p['bank'])} | {branch} | {ns} | {'FAIL' if errs else 'PASS'} |")

    epub_note = "EPUB not checked in this run."
    if "--epub" in sys.argv:
        checked, links = check_epub(data, errors)
        epub_note = (f"Final EPUB: re-solved {checked} puzzles from their printed word lists, checked printed answers, "
                     f"hint and answer links and return links, and checked {links} internal links and resources.")
    failed = sum(r.endswith("| FAIL |") for r in rows)
    summary = (f"**Result: {120-failed} of 120 puzzles pass. Failures: {failed}. Duplicates: {duplicates}. "
               f"Total reported errors: {len(errors)}.**")
    md = [
        f"# Verification: {data['title']}", "",
        "Independent verifier src/verify.py (does not import the generator). "
        f"Seed {data['seed']}, PYTHONHASHSEED=0.", "",
        "The verifier expands complete paths layer by layer. It finds the shortest ladder and every ladder "
        "of that length, using only the start word, the end word and the puzzle's printed word list. "
        "Each change replaces exactly one letter and keeps all letters in their positions. "
        "It also checks the worked example, vocabulary, answer walk-throughs, hints, difficulty bands, "
        "branching, duplicate puzzles, and a no-Christmas / no-violence word scan.", "",
        summary, "", epub_note, "",
        "| Band | Puzzles | Letters | Shortest ladder (changes) | Words in list | Minimum branching | Pass |",
        "|---|---|---|---|---|---|---|",
    ]
    for b, r in RULES.items():
        bs = counts[b]
        sizes = sorted({s - 1 + r["decoys"] for s in r["steps"]})
        md.append(f"| {b} | {bs} | {r['length']} | {' or '.join(map(str, r['steps']))} | "
                  f"{' or '.join(map(str, sizes))} | {r['min_branch']} | {passed[b]}/{bs} |")
    md += ["", "Branching counts the extra connections of words along the answer ladder, beyond the connections "
           "needed by the answer itself.", ""]
    if errors:
        md += ["## Errors", ""] + [f"- {e}" for e in errors] + [""]
    md += ["| No. | Band | Start → end | Letters | Shortest changes | List size | Branching | Shortest solutions | Result |",
           "|---|---|---|---|---|---|---|---|---|"] + rows
    with open(os.path.join(ROOT, "verification.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(summary)
    print(epub_note)
    if errors:
        print("\n".join(errors))
        sys.exit(1)

if __name__ == "__main__":
    main()
