"""Assemble the paper as a single self-contained TeX file."""
from pathlib import Path
from hashlib import sha256
import json
import sys

PARTS = ("preamble.tex", "intro.tex", "finite.tex", "grid/primitive.tex",
         "cloud/large.tex", "return.tex", "bib.tex")
root = Path(__file__).resolve().parent


def assemble(destination):
    rows = []
    info = {}
    for part in PARTS:
        body = (root/part).read_bytes()
        lines = body.decode("utf-8").strip().splitlines()
        rows.append("% ---- "+part+" ----")
        first = len(rows)+1
        rows.extend(lines)
        info[part] = {"sha256": sha256(body).hexdigest(),
                      "lines": [first, len(rows)]}
        rows.append("")
    destination.mkdir(exist_ok=True, parents=True)
    result = "\n".join(rows).encode()
    (destination/"goldbach-isigma1.tex").write_bytes(result)
    (destination/"components.json").write_text(json.dumps(info, indent=2)+"\n", encoding="utf-8")
    print(len(rows)-1, "lines", sha256(result).hexdigest())


if __name__ == "__main__":
    assemble(Path(sys.argv[1]) if len(sys.argv)>1 else root/"article")

