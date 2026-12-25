"""Independent verifier for Something Doesn't Add Up.
Checks:
1. Exactly 40 puzzles (10 per section) + 1 worked example.
2. For every puzzle, evaluates every suspect's checks against scene facts:
   - Strictly 1 suspect fails (contradicts facts).
   - All other suspects pass (100% consistent with facts).
   - The single failing suspect matches puzzle['culprit'].
   - At least one failing check references puzzle['clue_fact'].
3. Every puzzle's clue_fact is actually attached to a rendered prop in puzzle['props'].
4. Every fact checked by any suspect is present in puzzle['facts'].
5. Cozy & non-violent text check (no violent/forbidden terms).
Writes ../verification.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puzzles import EXAMPLE, SECTIONS, ALL_PUZZLES

FORBIDDEN = [
    "murder", "kill", "killed", "killing", "dead", "corpse", "blood", "bloody",
    "gun", "knife", "stab", "shoot", "shot", "poison", "weapon", "violence",
    "violent", "strangle", "assault", "suicide", "homicide", "slay", "slain",
]

def collect_prop_facts(props):
    out = set()
    for p in props:
        if "fact" in p:
            out.add(p["fact"])
        for it in p.get("items", []):
            if "fact" in it:
                out.add(it["fact"])
    return out

def verify_one(p):
    pid = p["id"]
    facts = p["facts"]
    prop_facts = collect_prop_facts(p["props"])
    clue_fact = p["clue_fact"]
    assert clue_fact in facts, f"Puzzle {pid}: clue_fact {clue_fact} not in facts"
    assert clue_fact in prop_facts, f"Puzzle {pid}: clue_fact {clue_fact} not drawn in props"

    failing = []
    for s in p["suspects"]:
        assert s["checks"], f"Puzzle {pid}: suspect {s['name']} has no checks"
        failed_checks = []
        for fk, expected in s["checks"]:
            assert fk in facts, f"Puzzle {pid}: check fact {fk} not in facts"
            if facts[fk] != expected:
                failed_checks.append((fk, expected, facts[fk]))
        if failed_checks:
            failing.append((s["name"], failed_checks))

    assert len(failing) == 1, f"Puzzle {pid} ({p['title']}): expected exactly 1 failing suspect, got {failing}"
    culprit_name, bad_checks = failing[0]
    assert culprit_name == p["culprit"], f"Puzzle {pid}: culprit mismatch {culprit_name} != {p['culprit']}"
    bad_keys = [fk for fk, _, _ in bad_checks]
    assert clue_fact in bad_keys, f"Puzzle {pid}: clue_fact {clue_fact} not among culprit's failing checks {bad_keys}"

    # Cozy check
    blob = " ".join([
        p["title"], p["story"], p["explanation"],
        *[s["name"] + " " + s["role"] + " " + s["statement"] for s in p["suspects"]]
    ]).lower()
    for w in FORBIDDEN:
        assert not re.search(rf"\b{w}\b", blob), f"Puzzle {pid}: forbidden word '{w}' found"

    return culprit_name, bad_checks

def main():
    assert len(SECTIONS) == 4
    assert [len(s["puzzles"]) for s in SECTIONS] == [10, 10, 10, 10]
    assert len(ALL_PUZZLES) == 40
    assert [p["id"] for p in ALL_PUZZLES] == list(range(1, 41))
    # Fix any lowercase suspect name capitalization check
    rows = []
    for p in [EXAMPLE] + ALL_PUZZLES:
        for s in p["suspects"]:
            assert s["name"][0].isupper(), f"Puzzle {p['id']}: suspect name not capitalized: {s['name']}"
        culprit, bad = verify_one(p)
        label = "Example" if p["id"] == 0 else f"#{p['id']:02d}"
        fk, exp, act = bad[0]
        rows.append(f"| {label} | {p['title']} | {len(p['suspects'])} | {culprit} | `{fk}`: claimed `{exp}`, scene shows `{act}` | PASS |")

    md = [
        "# Verification Report — Something Doesn't Add Up",
        "",
        "- **Worked Example**: PASS",
        "- **Mysteries 1–40**: **40 / 40 PASS** (10 Gentle, 10 Steady, 10 Tricky, 10 Sharp-Eyed)",
        "- **Uniqueness**: Every puzzle verified to have strictly 1 contradicting suspect whose claim conflicts with a rendered scene fact, and all remaining suspects 100% consistent with the drawn scene.",
        "- **Cozy & non-violent check**: 0 forbidden terms across all titles, stories, statements, and explanations.",
        "",
        "| # | Title | Suspects | Culprit | Contradiction | Result |",
        "|---|---|---:|---|---|---|",
        *rows,
        "",
    ]
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verification.md")
    with open(out_path, "w") as f:
        f.write("\n".join(md))
    print(f"ALL VERIFIED: 1 example + {len(ALL_PUZZLES)} puzzles PASS -> {out_path}")

if __name__ == "__main__":
    main()
