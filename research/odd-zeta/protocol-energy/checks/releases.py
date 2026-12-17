"""Source and cross-reference inventory. Python 3.9+, repository root as argument.

The keyword list is navigational. Classifying mathematical dependencies
needs the reading of the cited passages recorded in the ledger.
"""
from hashlib import sha256
from pathlib import Path
import re
import sys

REL = [
    "v1.23.0/schanuel.tex", "v1.23.0/schanuel.pdf",
    "v1.24.0/erh.tex", "v1.25.0/abc.tex",
    "v1.26.0/artin.tex", "v1.26.0/flt.tex", "v1.26.0/height.tex",
    "v1.27.0/pl4.tex",
]
VER = ["record-" + name + ".md" for name in
       ["logic", "cloud", "grid", "energy", "numerical"]]
VER += ["final-grid.md", "final-energy.md"]
NOTES = ["grid-notes.md", "review-energy.md", "review-grid-pa.md",
         "review-grid-cost.md", "review-cloud.md", "review-pad.md"]


def hash_list(repo):
    for prefix, group in (("releases", REL), ("verification/schanuel", VER),
                          ("research/primitive-schanuel/notes", NOTES)):
        for filename in group:
            path = Path(prefix, filename)
            print(sha256((repo / path).read_bytes()).hexdigest(), path)


def sections(repo):
    print("Forward reference check on selected PS sections")
    base = repo / "releases" / REL[0]
    rows = base.read_text().splitlines()

    def keep(n):
        return 457 <= n < 811 or 1006 <= n < 3794 or 21327 <= n < 23822

    labels = {lab: n for n, line in enumerate(rows, 1)
              for lab in re.findall(r"\\label\{([^}]+)\}", line)}
    for n, line in enumerate(rows, 1):
        if keep(n):
            for ref in re.findall(r"\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}", line):
                if not keep(labels.get(ref, 0)):
                    print(n, ref, labels.get(ref))
    print("Direct downstream citations and markers by line number")
    for filename in REL[2:]:
        path = repo / "releases" / filename
        lines = path.read_text().splitlines()
        print(filename)
        for key in ("Maxwell", "schanuel.tex", "PePS", "PeERH", "erh.tex"):
            hits = [n for n, line in enumerate(lines, 1) if key in line]
            if hits:
                print(key, *hits)
        if "abc.tex" in filename:
            print("S", *(n for n, line in enumerate(lines, 1)
                         if re.search(r"\{S(?:\}|,)", line)))
        if "pl4.tex" in filename:
            print("Pe", *(n for n, line in enumerate(lines, 1) if "{Pe}" in line))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    hash_list(root)
    sections(root)
