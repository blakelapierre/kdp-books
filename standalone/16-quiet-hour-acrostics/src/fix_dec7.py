"""2026-12-07 repair pass: replaces off-tone answers puzzle by puzzle using repair.py's local re-solve
(only the bad slots plus a few neighbours change). Usage: python3 fix_dec7.py NUM:WORD,WORD NUM:WORD ..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import repair
for arg in sys.argv[1:]:
    n, ws = arg.split(":")
    repair.main(int(n), set(w.upper() for w in ws.split(",")))
