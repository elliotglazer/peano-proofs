"""Check a release tree from the protocol folder, using Python 3.9+."""
from hashlib import sha256
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent


def check(path, digest):
    actual = sha256(path.read_bytes()).hexdigest()
    if digest != actual:
        raise ValueError(f"digest mismatch for {path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", type=Path)
    parser.add_argument("--growth", type=Path,
                        help="optional location of the sibling growth handoff")
    parser.add_argument("--amend", type=Path,
                        help="optional location of prior maxwell.tex")
    args = parser.parse_args()
    repo = args.repo.resolve()
    intended = repo / "research/odd-zeta/protocol-energy"

    def resolve(name):
        path = (intended / name).resolve()
        if path.is_relative_to(intended):
            return ROOT / path.relative_to(intended)
        growth = intended.parent / "bounds-growth"
        if args.growth and path.is_relative_to(growth):
            return args.growth / path.relative_to(growth)
        if args.amend and path == repo / "research/isigma1-review/schanuel/amend/maxwell.tex":
            return args.amend
        return path

    for entry in (ROOT / "checks/related.txt").read_text().splitlines():
        digest, rel = entry.split()
        check(resolve(rel), digest)
    print("prior and related source digests agree")
    count = 0
    for md in list(ROOT.glob("*.md")) + list((ROOT / "notes").glob("*.md")):
        for url in re.findall(r"\]\(([^)]+)\)", md.read_text()):
            if url.startswith(("http:", "https:", "#")):
                continue
            target = resolve(md.parent.relative_to(ROOT) / url.split("#")[0])
            if not target.exists():
                raise ValueError(f"unresolved local link from {md.name} to {url}")
            count += 1
    print(count, "local Markdown links resolve")
    for entry in (ROOT / "checks/review_pdf.txt").read_text().splitlines():
        parts = entry.split()
        if not len(parts) == 2:
            continue
        name, digest = parts
        check(repo / "releases/v1.28.0" / name, digest)
        if name.startswith("maxwell-pa"):
            check(ROOT / name, digest)
            check(ROOT / "drafts/m3" / name, digest)
        print(name, "agrees with release copy")


if __name__ == "__main__":
    main()
