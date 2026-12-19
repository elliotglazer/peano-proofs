"""Reproduce the two alternative search calculations mentioned in the notes."""
import json
from pathlib import Path
import sys
from weighted import solution

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from verify import verify

assert __debug__
data = json.loads((base / "words.json").read_bytes())
for by_length in (True, False):
    out = []
    for a in data["rows"]:
        d, words = a["generators"], a["words"]
        out.extend(verify(a["name"], d, words, solution(words, d, by_length)))
    assert len(out) == 124
    print("weight", "length" if by_length else "unit", "max balanced length", max(r[0] for r in out),
          "max pairs", max(r[1] for r in out), "max abs coeff", max(r[2] for r in out))
