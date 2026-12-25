"""Independent logical uniqueness and content verifier for The Little Mysteries of Juniper Lane.

Checks all 36 cases:
1. Exact schema, numbering 1..36, unique titles, 3-5 suspects, valid season & kind.
2. Formal logical uniqueness: evaluates every suspect against the case's declarative
   constraint proof and asserts EXACTLY ONE suspect satisfies it and matches case["answer"].
3. Clue presence: every clue token in proof["clue_tokens"] appears in the case story text.
4. Cozy & evergreen guardrails: zero violent words, zero holiday-specific words.
5. Optional PDF check (--pdf): verifies interior page count, trim size, embedded fonts,
   and cover wrap dimensions.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

VALID_SEASONS = {"Spring", "Summer", "Autumn", "Winter"}
VALID_KINDS = {
    "Who took it?",
    "Who's fibbing?",
    "What's wrong with this story?",
    "Who knew the secret?",
    "Who could reach it?",
}

BANNED_VIOLENCE = [
    r"\bkill\w*\b", r"\bmurder\w*\b", r"\bdead\b", r"\bdeath\b",
    r"\bblood\w*\b", r"\bknife\b", r"\bknives\b", r"\bgun\w*\b",
    r"\bweapon\w*\b", r"\bpoison\w*\b", r"\bstab\w*\b", r"\bshoot\w*\b",
    r"\bcorpse\b", r"\bbody\b", r"\bstrangl\w*\b", r"\battack\w*\b",
    r"\binjur\w*\b", r"\bwound\w*\b", r"\bviolen\w*\b",
]
BANNED_HOLIDAY = [
    r"\bchristmas\b", r"\bsanta\b", r"\badvent\b", r"\bhalloween\b",
    r"\beaster\b", r"\bthanksgiving\b", r"\byuletide\b",
]


def eval_rule(rule, culprit):
    t = rule["type"]
    if t == "eq":
        return culprit == rule["target"]
    if t == "neq":
        return culprit != rule["target"]
    if t == "in":
        return culprit in rule["targets"]
    if t == "not_in":
        return culprit not in rule["targets"]
    raise ValueError(f"Unknown rule type: {t}")


def solve_case(case):
    suspects = [s[0] for s in case["suspects"]]
    proof = case["proof"]
    mode = proof["mode"]

    if mode == "eliminate":
        attrs = proof["suspect_attrs"]
        req = proof["required"]
        assert set(attrs.keys()) == set(suspects), f"Case {case['number']}: attrs keys mismatch"
        sols = [s for s in suspects if all(attrs[s].get(k) == v for k, v in req.items())]
        return sols

    if mode == "secret":
        disclosed = set(proof.get("disclosed_to", []))
        mentioned = set(proof["mentioned_by"])
        assert disclosed <= set(suspects) and mentioned <= set(suspects)
        sols = [s for s in suspects if s in mentioned and s not in disclosed]
        return sols

    if mode == "contradiction":
        facts = proof["established_facts"]
        claims = proof["claims"]
        assert set(claims.keys()) == set(suspects), f"Case {case['number']}: claims keys mismatch"
        sols = [
            s for s in suspects
            if any(claims[s][k] != facts[k] for k in claims[s])
        ]
        return sols

    if mode == "one_fibber":
        stmts = proof["statements"]
        assert set(stmts.keys()) == set(suspects), f"Case {case['number']}: statements keys mismatch"
        k_fibs = proof.get("num_fibbers", 1)
        culprit_must_fib = proof.get("culprit_is_fibber", False)
        sols = []
        for cand in suspects:
            fibbers = [s for s in suspects if not eval_rule(stmts[s], cand)]
            if len(fibbers) == k_fibs:
                if culprit_must_fib and cand not in fibbers:
                    continue
                sols.append(cand)
        return sols

    if mode == "one_truth_one_fib":
        stmts = proof["statements"]
        assert set(stmts.keys()) == set(suspects), f"Case {case['number']}: statements keys mismatch"
        sols = []
        for cand in suspects:
            ok = True
            for s in suspects:
                r1, r2 = stmts[s]
                t_count = int(eval_rule(r1, cand)) + int(eval_rule(r2, cand))
                if t_count != 1:
                    ok = False
                    break
            if ok:
                sols.append(cand)
        return sols

    raise ValueError(f"Unknown proof mode: {mode}")


def verify_all(cases):
    errors = []
    titles = set()
    season_counts = {}
    kind_counts = {}

    if len(cases) != 36:
        errors.append(f"Expected 36 cases, got {len(cases)}")

    for idx, c in enumerate(cases, 1):
        num = c["number"]
        if num != idx:
            errors.append(f"Case index {idx} has number {num}")
        if c["title"] in titles:
            errors.append(f"Duplicate title: {c['title']}")
        titles.add(c["title"])

        if c["season"] not in VALID_SEASONS:
            errors.append(f"Case {num}: invalid season {c['season']}")
        season_counts[c["season"]] = season_counts.get(c["season"], 0) + 1

        if c["kind"] not in VALID_KINDS:
            errors.append(f"Case {num}: invalid kind {c['kind']}")
        kind_counts[c["kind"]] = kind_counts.get(c["kind"], 0) + 1

        suspects = [s[0] for s in c["suspects"]]
        if not (3 <= len(suspects) <= 5):
            errors.append(f"Case {num}: suspect count {len(suspects)} not in 3..5")
        if c["answer"] not in suspects:
            errors.append(f"Case {num}: answer {c['answer']!r} not in suspects")

        # Formal logical uniqueness
        try:
            sols = solve_case(c)
            if len(sols) != 1:
                errors.append(f"Case {num} ({c['title']}): expected 1 solution, got {sols}")
            elif sols[0] != c["answer"]:
                errors.append(f"Case {num} ({c['title']}): solver got {sols[0]!r}, answer is {c['answer']!r}")
        except Exception as e:
            errors.append(f"Case {num} ({c['title']}): proof error: {e}")

        # Story text checks
        story_text = " ".join(c["story"])
        full_text = " ".join([c["title"], c["hook"], story_text, c["hint"], c["solution"]])
        low_story = story_text.lower()
        low_full = full_text.lower()

        for tok in c["proof"].get("clue_tokens", []):
            if tok.lower() not in low_story:
                errors.append(f"Case {num} ({c['title']}): missing clue token {tok!r} in story")

        for pat in BANNED_VIOLENCE:
            m = re.search(pat, low_full)
            if m:
                errors.append(f"Case {num} ({c['title']}): banned violent word {m.group(0)!r}")

        for pat in BANNED_HOLIDAY:
            m = re.search(pat, low_full)
            if m:
                errors.append(f"Case {num} ({c['title']}): banned holiday word {m.group(0)!r}")

    return errors, season_counts, kind_counts


def verify_pdfs():
    errs = []
    int_pdf = os.path.join(ROOT, "the-little-mysteries-of-juniper-lane-interior.pdf")
    cov_pdf = os.path.join(ROOT, "the-little-mysteries-of-juniper-lane-cover.pdf")
    if not os.path.exists(int_pdf):
        errs.append("Missing interior PDF")
        return errs, {}
    out = subprocess.check_output(["pdfinfo", int_pdf], text=True)
    m_pages = re.search(r"Pages:\s+(\d+)", out)
    m_size = re.search(r"Page size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts", out)
    pages = int(m_pages.group(1)) if m_pages else 0
    w_pt, h_pt = (float(m_size.group(1)), float(m_size.group(2))) if m_size else (0, 0)
    if abs(w_pt - 432.0) > 0.5 or abs(h_pt - 648.0) > 0.5:
        errs.append(f"Interior page size {w_pt}x{h_pt} pts != 432x648 (6x9 in)")
    if pages % 2 != 0 or pages > 110:
        errs.append(f"Interior pages {pages} must be even and <= 110")

    fonts_out = subprocess.check_output(["pdffonts", int_pdf], text=True)
    for line in fonts_out.splitlines()[2:]:
        parts = line.split()
        if len(parts) >= 5 and parts[3] != "yes":
            errs.append(f"Font not embedded in interior: {line}")

    cov_info = {}
    if os.path.exists(cov_pdf):
        cout = subprocess.check_output(["pdfinfo", cov_pdf], text=True)
        cm_size = re.search(r"Page size:\s+([\d.]+)\s+x\s+([\d.]+)\s+pts", cout)
        cw_pt, ch_pt = (float(cm_size.group(1)), float(cm_size.group(2))) if cm_size else (0, 0)
        exp_spine = pages * 0.002252
        exp_w = (0.125 + 6.0 + exp_spine + 6.0 + 0.125) * 72
        exp_h = 9.25 * 72
        if abs(cw_pt - exp_w) > 0.5 or abs(ch_pt - exp_h) > 0.5:
            errs.append(f"Cover size {cw_pt:.2f}x{ch_pt:.2f} != expected {exp_w:.2f}x{exp_h:.2f}")
        cov_info = {"cover_w_in": round(cw_pt / 72, 4), "cover_h_in": round(ch_pt / 72, 4), "spine_in": round(exp_spine, 4)}
    else:
        errs.append("Missing cover PDF")

    return errs, {"pages": pages, "w_in": round(w_pt / 72, 3), "h_in": round(h_pt / 72, 3), **cov_info}


if __name__ == "__main__":
    from cases import CASES
    errors, seasons, kinds = verify_all(CASES)
    print(f"Verified {len(CASES)} cases.")
    print("Seasons:", seasons)
    print("Kinds:", kinds)
    if "--pdf" in sys.argv:
        perrs, pinfo = verify_pdfs()
        errors.extend(perrs)
        print("PDF info:", pinfo)
    if errors:
        print("ERRORS:")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print("ALL CHECKS PASSED (36/36 unique solutions, 0 banned words, all clue tokens verified).")
