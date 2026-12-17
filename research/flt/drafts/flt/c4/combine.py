"""Assemble the Fermat manuscript as one standalone source, with no input files."""
import argparse
import collections
import hashlib
import pathlib
import re

ORDER = ("preamble", "front", "notation", "small", "five", "rational", "triangle", "bound", "expansion", "conclusion", "bibliog")


def combine(draft):
    root = pathlib.Path(__file__).parent
    if (root / "modules").is_dir():
        root = root / "modules"
    parts = []
    for name in ORDER:
        path = root / (name + ".tex")
        if draft and not path.exists():
            print("Missing in draft", path.name)
            continue
        parts.append("% ===== " + path.name + " =====\n" +
                     path.read_text(encoding="utf8").rstrip() + "\n")
        if name == "preamble":
            parts.append("\\begin{document}\n")
    parts.append("\\end{document}\n")
    text = "\n".join(parts)
    labels = collections.Counter(re.findall(r"\\label\{([^}]+)\}", text))
    refs = set(re.findall(r"\\(?:eq|page)?ref\{([^}]+)\}", text))
    keys = collections.Counter(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", text))
    cites = {v.strip() for q in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", text)
             for v in q.split(",")}
    problems = {
        "Missing labels": refs - labels.keys(),
        "Duplicate labels": {k for k, v in labels.items() if v > 1},
        "Missing sources": cites - keys.keys(),
        "Duplicate sources": {k for k, v in keys.items() if v > 1},
        "Uncited sources": keys.keys() - cites,
    }
    print("Labels", len(labels), "distinct references", len(refs), "sources", len(keys))
    for title, items in problems.items():
        if items:
            print(title, sorted(items))
    if not draft and any(problems.values()):
        raise SystemExit("Cross-reference check failed")
    return text.encode("utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true", help="permit unfinished sections")
    parser.add_argument("--verify", type=pathlib.Path, help="compare an existing manuscript")
    parser.add_argument("--out", type=pathlib.Path, default=pathlib.Path("flt.tex"))
    args = parser.parse_args()
    data = combine(args.draft)
    if args.verify:
        if args.verify.read_bytes() != data:
            raise SystemExit("Assembled source differs")
    else:
        args.out.write_bytes(data)
    print("SHA-256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()

