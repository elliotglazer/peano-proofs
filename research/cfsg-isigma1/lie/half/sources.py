"""Verify the half-map source map against a pinned TauCeti checkout."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
PIN = "8da081f38942c3b2b4930ac863f772106d6ef9d8"
REPO = "TauCetiProject/TauCeti"
URL = "https://github.com/" + REPO + "/blob/"


def check(ok, problem):
    if not ok:
        raise ValueError(problem)


def main():
    parser = ArgumentParser()
    parser.add_argument("--source", type=Path, default=HERE.parents[1] / "tauceti")
    parser.add_argument("--emit", action="store_true", help="print calculated hashes")
    args = parser.parse_args()
    source = args.source.resolve()
    check(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=source,
                                  text=True).strip() == PIN, "wrong checkout")
    doc = (HERE / "README.md").read_text(encoding="utf8")
    refs = re.findall(re.escape(URL) + r'([0-9a-f]{40})/(TauCeti/[\w/]+\.lean)#L(\d+)-L(\d+)\)', doc)
    check(len(refs) == doc.count(URL) and refs, "unrecognized source reference")
    result = ["repository\tcommit\tpath\tfrom\tthrough\tsha256_utf8_lf"]
    checked = {}
    for pin, name, start, stop in sorted(set(refs)):
        check(pin == PIN, name)
        if name not in checked:
            original = subprocess.check_output(["git", "show", PIN+":"+name], cwd=source)
            check(original == (source / name).read_bytes(), "modified source " + name)
            checked[name] = original.decode("utf8").splitlines(keepends=True)
        a, b = int(start), int(stop)
        lines = checked[name]
        check(0 < a <= b <= len(lines), (name, a, b))
        digest = sha256(''.join(lines[a-1:b]).encode("utf8")).hexdigest()
        result.append('\t'.join((REPO, PIN, name, start, stop, digest)))
    data = '\n'.join(result) + '\n'
    if args.emit:
        print(data, end="")
    else:
        check(data == (HERE / "source-ranges.tsv").read_text(encoding="utf8"),
              "source hash mismatch")
        print("Verified", len(result)-1, "source ranges in", len(checked), "files against", PIN)


if __name__ == "__main__":
    main()
