"""Clues for every answer word, one per line as WORD: clue, in clues_*.txt (written for this book)."""
import glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
CLUES = {}
for f in sorted(glob.glob(os.path.join(HERE, "clues_*.txt"))):
    for line in open(f):
        if ":" in line:
            w, c = line.split(":", 1)
            CLUES[w.strip().upper()] = c.strip()
