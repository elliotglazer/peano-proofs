"""Expand PL4 sources and check labels and references (Python 3.9+)."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BASE = HERE / "modules" if (HERE / "modules").is_dir() else HERE
HEAD = "preamble front numbers linear chains motions geometry pins".split()
LAST = "assembly end references".split()
LOCAL = "handles relative charge cable page polygon sew".split()


def order(draft):
    inputs = []
    for line in (BASE / "cloud.tex").read_text(encoding="utf8").splitlines():
        line = line.split("%", 1)[0].strip()
        if not line:
            continue
        mod = re.fullmatch(r"\\input\{([a-z0-9-]+)(?:\.tex)?\}", line)
        if not mod:
            raise SystemExit(f"Unexpected line in cloud.tex: {line}")
        inputs.append(mod[1])
    rest = [name for name in LOCAL if name not in inputs]
    if rest and not draft:
        raise SystemExit("Sections missing from cloud.tex: " + ", ".join(rest))
    names = HEAD + inputs + rest + LAST
    if len(set(names)) != len(names):
        raise SystemExit("A section is listed more than once")
    return names


def assemble(draft):
    parts = []
    names = order(draft)
    for name in names:
        path = BASE / (name + ".tex")
        if draft and not path.is_file():
            print("Missing part in draft", path.name)
            continue
        parts.append(f"% ===== {path.name} =====\n" +
                     path.read_text(encoding="utf8").rstrip() + "\n")
        if name == "preamble":
            parts.append("\\begin{document}\n")
    parts.append("\\end{document}\n")
    text = "\n".join(parts)
    labels = Counter(re.findall(r"\\label\{([^}]+)\}", text))
    refs = Counter(re.findall(r"\\(?:eq|page)?ref\{([^}]+)\}", text))
    bibliography = Counter(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", text))
    cited = {key.strip()
             for group in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", text)
             for key in group.split(",")}
    issues = {
        "Missing labels": refs.keys() - labels.keys(),
        "Duplicate labels": {k for k, n in labels.items() if n > 1},
        "Missing bibliography entries": cited - bibliography.keys(),
        "Uncited bibliography entries": bibliography.keys() - cited,
        "Duplicate bibliography entries": {k for k, n in bibliography.items() if n > 1},
        "Unexpanded inputs": set(re.findall(r"\\input\{([^}]+)\}", text)),
        "Draft markers": set(re.findall(r"P4-DRAFT[^\n]*", text)),
    }
    print("Modules", len(names), "labels", len(labels), "references", sum(refs.values()),
          "sources", len(bibliography))
    for label, values in issues.items():
        if values:
            print(label, sorted(values))
    if not draft and any(issues.values()):
        raise SystemExit("Assembly check failed")
    return text.encode("utf8")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true", help="allow incomplete work")
    target = parser.add_mutually_exclusive_group()
    target.add_argument("--out", type=Path, default=Path("pl4.tex"))
    target.add_argument("--verify", type=Path, help="compare instead of writing")
    args = parser.parse_args()
    payload = assemble(args.draft)
    if args.verify is not None:
        if args.verify.read_bytes() != payload:
            raise SystemExit("Assembly differs")
    else:
        args.out.write_bytes(payload)
    print("pl4.tex SHA-256", sha256(payload).hexdigest())


if __name__ == "__main__":
    main()
