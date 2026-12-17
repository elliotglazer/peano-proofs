"""Assemble the standalone TeX file and check its cross-references (Python 3.9+)."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import argparse
import re

SECTIONS = ("preamble front limits price cones probes angular terms query profiles monomial windows pf sensor lid labs empirical hc-diagonal penalty exact joint deformation cascade kernel cheb jets hc-window calibration hc-markers hc-sweep hc-polar energy hc-rows neutral graph hc-graph sort null bibliog").split()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", action="store_true", help="allow missing parts")
    parser.add_argument("--verify", type=Path, help="verify an existing assembly")
    args = parser.parse_args()
    base = Path(__file__).parent.resolve()
    if (base / "modules").is_dir():
        base = base / "modules"
    parts = []
    for section in SECTIONS:
        src = base / (section + ".tex")
        if args.draft and not src.is_file():
            print("Draft missing", section)
            continue
        parts.append(f"% ===== {src.name} =====\n" + src.read_text(encoding="utf8").rstrip() + "\n")
        if section == "preamble":
            parts.append(r"\begin{document}" + "\n")
    parts.append(r"\end{document}" + "\n")
    text = "\n".join(parts)
    labels = Counter(re.findall(r'\\label\{([^}]+)\}', text))
    refs = Counter(re.findall(r'\\(?:eq|page)?ref\{([^}]+)\}', text))
    duplicates = sorted(k for k, n in labels.items() if n > 1)
    missing = sorted(set(refs)-set(labels))
    bibliography = set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', text))
    cited = {key.strip() for group in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}', text)
             for key in group.split(',')}
    print("Words", len(text.split()), "references", sum(refs.values()), "labels", len(labels))
    print("Duplicate labels", duplicates, "missing labels", missing)
    print("Missing citations", sorted(cited-bibliography), "uncited", sorted(bibliography-cited))
    if not args.draft and (duplicates or missing or cited-bibliography or bibliography-cited):
        raise SystemExit("Unresolved references")
    payload = text.encode("utf8")
    if args.verify is None:
        Path("height.tex").write_bytes(payload)
    elif args.verify.read_bytes() != payload:
        raise SystemExit("Assembly differs")
    print("height.tex SHA-256", sha256(payload).hexdigest())


if __name__ == "__main__":
    main()

