"""Index the project-local imports of the rational abc root. No theorem checker."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from argparse import ArgumentParser
import re

ROOT = "P.AbcPolynomialMethod.AbcOverRationals.RationalAbcTheorem"
IMPORT = re.compile(r"^[ \t]*import[ \t]+([PQ]\.\S+)[ \t]*$", re.MULTILINE)


def inventory(src, root):
    stack = [root]
    seen = {}
    while stack:
        module = stack.pop()
        if module in seen:
            continue
        file = src.joinpath(*module.split(".")).with_suffix(".lean")
        raw = file.read_bytes()
        seen[module] = (len(raw), sha256(raw).hexdigest())
        stack.extend(IMPORT.findall(raw.decode("utf-8")))
    return seen


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path, help="the src directory in project 11")
    parser.add_argument("--all", action="store_true", help="report individual module hashes")
    args = parser.parse_args()
    files = inventory(args.src, ROOT)
    print("Root:", ROOT)
    print("Files:", len(files), "bytes:", sum(size for size, _ in files.values()))
    counts = Counter(name.split(".")[1] for name in files)
    for group, n in sorted(counts.items(), key=lambda t: (-t[1], t[0])):
        print(f"{n:4d}  {group}")
    rows = "".join(f"{sha}  {name}\n" for name, (_, sha) in sorted(files.items()))
    print("Inventory SHA256:", sha256(rows.encode()).hexdigest())
    if args.all:
        print(rows, end="")


if __name__ == "__main__":
    main()
