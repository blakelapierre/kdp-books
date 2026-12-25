# Verification Report — The Little Mysteries of Juniper Lane

Checked by `python3 src/verify.py --pdf`:

- **Total cases:** 36 / 36 passed
- **Logical uniqueness:** Every case encodes its formal constraints in `proof` (`eliminate`, `secret`, `contradiction`, `one_fibber`, `one_truth_one_fib`). The independent solver evaluates all suspects and asserts `len(solutions) == 1` and `solutions[0] == answer`.
  - Spring: 9 cases (1–9)
  - Summer: 9 cases (10–18)
  - Autumn: 9 cases (19–27)
  - Winter: 9 cases (28–36)
  - Case types: Who knew the secret? (7), What's wrong with this story? (7), Who took it? (7), Who's fibbing? (8), Who could reach it? (7)
- **Clue presence:** All required `clue_tokens` verified present in the story prose for all 36 cases.
- **Content guardrails:** 0 violent words; 0 holiday-specific words (truly evergreen).
- **Interior PDF:** 108 pages, 6.0 × 9.0 in (432 × 648 pts), all fonts embedded, zero page overflows.
- **Cover PDF:** 12.4932 × 9.25 in, spine 0.2432 in, barcode box clear, KDP guides visually inspected.
