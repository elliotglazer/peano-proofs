"""Check the recorded bytes, replay, local links and TeX cross-references."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys


base = Path(__file__).resolve().parent


def require(test, reason):
    if not test:
        raise SystemExit(reason)


def digest_list(name):
    seen = set()
    for line in (base / name).read_text(encoding="ascii").splitlines():
        recorded, path = line.split("  ", 1)
        require(path not in seen, f"duplicate entry {path}")
        seen.add(path)
        target = base / path
        require(target.is_file(), f"missing {path}")
        require(sha256(target.read_bytes()).hexdigest() == recorded,
                f"changed bytes {path}")
    require(seen, f"empty manifest {name}")
    return seen


def source_checks(files):
    root = (base / "strong-closure.tex").read_text(encoding="utf-8")
    included = re.findall(r"\\input\{([^}]+)\}", root)
    sources = [p + ".tex" for p in included if p != "preamble"]
    require(set(sources + ["preamble.tex", "strong-closure.tex"]) ==
            {p for p in files if p.endswith(".tex")}, "unmatched TeX inputs")
    require(len(set(included)) == len(included), "repeated TeX inputs")
    body = "\n".join((base / p).read_text(encoding="utf-8") for p in sources)
    labels = re.findall(r"\\label\{([^}]+)\}", body)
    labels += ["sc" + k + ":eq" + i
               for k, i in re.findall(r"\\tagged\{(\w)\}\{(\d+)\}", body)]
    require(len(set(labels)) == len(labels), "duplicate labels")
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", body)
    refs += ["sc" + k for k in re.findall(r"\\Chapter\{(\w)\}", body)]
    refs += ["sc" + k + ":" + i for k, i in
             re.findall(r"\\Sec\{(\w)\}\{(\d+)\}", body)]
    for k, a, b in re.findall(r"\\Secs\{(\w)\}\{(\d+)\}\{(\d+)\}", body):
        refs.extend(("sc" + k + ":" + a, "sc" + k + ":" + b))
    refs += ["sc" + k + ":eq" + i for k, i in
             re.findall(r"\\Eq\{(\w)\}\{(\d+)\}", body)]
    missing = sorted(set(refs) - set(labels))
    require(not missing, f"unknown TeX labels {missing}")
    starts = Counter(re.findall(r"\\begin\{(\w+)\}", body))
    ends = Counter(re.findall(r"\\end\{(\w+)\}", body))
    require(starts == ends, "unbalanced environments")
    require(len(re.findall(r"\\chapter\{", body)) == 10, "chapter count")
    require("q^4(q^3-q^2+1)" in body and "q^4(q^2-q+1)" not in body,
            "unitary formula in paper")
    print(f"TeX: {len(included)} inputs, {len(labels)} labels, {len(refs)} references")


def local_links(files):
    n = 0
    for path in sorted(p for p in files if p.endswith(".md")):
        text = (base / path).read_text(encoding="utf-8")
        for match in re.finditer(r"\]\(([^()\s]+)\)", text):
            link = match[1]
            if link.startswith(("https://", "http://")):
                continue
            name, _, fragment = link.partition("#")
            target = base / name
            require(target.exists(), f"broken target {path} {link}")
            if fragment.startswith("L"):
                lines = target.read_text(encoding="utf-8").splitlines()
                for line in re.findall(r"L(\d+)", fragment):
                    require(1 <= int(line) <= len(lines), f"line range {path} {link}")
            n += 1
    print(f"Markdown: {n} local links resolve")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--inputs"]), "usage: python verify.py [--inputs]")
    files = digest_list("SHA256SUMS")
    print(f"T05: {len(files)} recorded files match")
    if sys.argv[1:]:
        count = len(digest_list("INPUTS.sha256"))
        print(f"Inputs: {count} recorded files match")
    source_checks(files)
    local_links(files)
    result = subprocess.run([sys.executable, "-B", "-X", "utf8", "replay.py"],
                            cwd=base, capture_output=True, encoding="utf-8", check=True)
    require(not result.stderr, "unexpected replay diagnostics")
    require(result.stdout == (base / "checks.txt").read_text(encoding="utf-8"),
            "replay output changed")
    print("Replay: positive test and four negative tests match checks.txt")
