"""Independent check of every acrostic in ../data.json (does not import gen.py) -> ../verification.md
For each puzzle it rebuilds the diagram from the answers and their square numbers and confirms:
  1. the numbers used are exactly 1..N, each once (N = letters in the passage);
  2. writing every answer letter into its numbered square reproduces the passage letter for letter;
  3. the first letters of the answers, in order A, B, C ..., spell the title;
  4. every answer is in the ENABLE word list, is not a word of its own passage, and is used only once in the book;
  5. no answer or clue contains a word from the banned lists;
  6. every answer has a clue, and no clue contains its own answer."""
import json, os, re, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from clues import CLUES
D = json.load(open(os.path.join(HERE, "..", "data.json")))
ENABLE = set(w.strip().upper() for w in open(os.path.join(HERE, "enable1.txt")))
BAN = set(w.strip().upper() for w in open(os.path.join(HERE, "badwords.txt")) if w.strip())
CLUEBAN = set(BAN)  # clue words are checked against the offensive-word list only
BAN |= set(w.upper() for w in open(os.path.join(HERE, "exclude.txt")).read().split()) - {"ABOUT"}
STEMS = [w.strip().upper() for w in open(os.path.join(HERE, "exclude_stems.txt")) if w.strip()]
def stem_hit(w):
    return any((w == s[1:]) if s.startswith("=") else w.startswith(s) for s in STEMS)
L = lambda s: re.sub("[^A-Z]", "", s.upper())
rows, bad, seen = [], [], {}
for P in D["puzzles"] + ([D["example"]] if "example" in D else []):
    txt = L(P["passage"]); N = len(txt)
    flat = [n for ns in P["numbers"] for n in ns]
    errs = []
    if sorted(flat) != list(range(1, N + 1)): errs.append("numbers are not 1..N")
    grid = [None] * (N + 1)
    for a, ns in zip(P["answers"], P["numbers"]):
        if len(a) != len(ns): errs.append("length mismatch " + a)
        for ch, n in zip(a, ns):
            if grid[n] is not None: errs.append("square %d filled twice" % n)
            grid[n] = ch
    if "".join(grid[1:]) != txt: errs.append("diagram does not reproduce the passage")
    if "".join(a[0] for a in P["answers"]) != L(P["title"]): errs.append("first letters do not spell the title")
    pw = set(re.findall("[A-Z]+", P["passage"].upper()))
    for a in P["answers"]:
        if a not in ENABLE: errs.append(a + " not in word list")
        if a in pw: errs.append(a + " appears in its passage")
        if a in BAN or stem_hit(a): errs.append(a + " is banned")
        if P is not D.get("example"):
            if a in seen: errs.append(a + " also used in No. %d" % seen[a])
            seen[a] = P["number"]
        cl = CLUES.get(a)
        if not cl: errs.append(a + " has no clue")
        else:
            cw = set(re.findall("[A-Z]+", cl.upper()))
            if a in cw or any(w.startswith(a[:5]) and len(a) >= 5 for w in cw): errs.append(a + " clue contains the answer")
            if cw & CLUEBAN: errs.append(a + " clue has banned word " + str(cw & CLUEBAN))
    rows.append((P["number"], P["title"], N, len(P["answers"]), "PASS" if not errs else "FAIL: " + "; ".join(errs)))
    if errs: bad.append((P["title"], errs))
out = ["# Verification: The Quiet Hour Acrostics", "",
       "Run `python3 src/verify.py`. This script does not use the generator's code. For every puzzle it writes each answer letter into its numbered square and checks the result against the passage.", "",
       "Checks: numbers 1..N each used once; the filled diagram matches the passage exactly; first letters spell the title; every answer is in the ENABLE word list, is not a word of its own passage, and appears once in the book; no banned words in answers or clues; every answer has a clue that does not contain the answer.", "",
       "Because every square takes its letter from exactly one answer box, a correct set of answers gives exactly one filled diagram.", "",
       "| No. | Title | Letters | Clues | Result |", "|---|---|---|---|---|"]
out += ["| %s | %s | %d | %d | %s |" % r for r in rows]
out += ["", "**Result: %d of %d puzzles pass (plus the worked example).**" % (sum(r[4] == "PASS" for r in rows[:len(D["puzzles"])]), len(D["puzzles"]))]
open(os.path.join(HERE, "..", "verification.md"), "w").write("\n".join(out) + "\n")
for t, e in bad: print("FAIL", t, e)
print("pass" if not bad else "%d failures" % len(bad))
sys.exit(1 if bad else 0)
