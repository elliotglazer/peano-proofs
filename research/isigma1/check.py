"""Check the local checkpoint and optionally replay the finite examples."""
from pathlib import Path
from hashlib import sha256
import argparse
import re
import subprocess
import sys

root = Path(__file__).resolve().parent


def require(value, explanation):
    if not value:
        raise SystemExit(explanation)


def verify():
    records = {}
    for line in (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        h, name = line.split("  ", 1)
        require(re.fullmatch("[0-9a-f]{64}", h) and name not in records, name)
        require(re.fullmatch(r"(?:checks/)?[A-Za-z0-9][A-Za-z0-9._-]*", name), name)
        records[name] = h
    for name, expected in records.items():
        data = (root / name).read_bytes()
        require(sha256(data).hexdigest() == expected, "Checksum mismatch " + name)
    print(len(records), "files matched SHA256SUMS", flush=True)

    index = (root / "NOTES.md").read_text(encoding="utf-8")
    files = re.findall(r"\]\((checks/[^)]+)\)", index)
    require(sorted(files) == sorted(k for k in records if k.startswith("checks/")),
            "Notes index and manifest differ")
    require(len(files) == 254, "Incomplete archive")
    print(len(files), "working files indexed", flush=True)
    concordance = (root / "SOURCES.md").read_text(encoding="utf-8")
    for stem, count in [("erh-isigma1", 33), ("schanuel-isigma1", 31)]:
        source = (root / (stem + ".tex")).read_text(encoding="utf-8")
        require(source.count(r"\end{document}") == 1, stem)
        labels = re.findall(r"\\label\{([^}]+)\}", source)
        refs = set(re.findall(r"\\(?:eqref|ref|pageref)\{([^}]+)\}", source))
        require(len(set(labels)) == len(labels), "Duplicate labels in " + stem)
        require(not refs.difference(labels), "Missing labels in " + stem)
        items = set(re.findall(r"\\bibitem(?:\[[^]]*\])?\{([^}]+)\}", source))
        cites = {k.strip() for c in re.findall(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}", source)
                 for k in c.split(",")}
        require(not cites.difference(items), "Missing citations in " + stem)
        lines = source.splitlines()
        marks = [i for i, s in enumerate(lines) if s.startswith("% ---- ") and s.endswith(" ----")]
        require(len(marks) == count, "Missing component in " + stem)
        for start, end in zip(marks, marks[1:] + [len(lines)]):
            while not lines[end - 1].strip():
                end -= 1
            name = lines[start][7:-5]
            entry = f"| {name}.tex | [{start+2}–{end}]({stem}.tex#L{start+2}-L{end}) |"
            require(entry in concordance, "Source line mismatch for " + name)
        print(stem, len(labels), "labels,", count, "components", flush=True)


def replay():
    require(sys.version_info >= (3, 10), "Python 3.10 or later is required")
    # The cases are fixed here. No commands or code are taken from the prose notes.
    commands = [
        "erh_lc.py --coeffs -8 -2 -1 1 --n 2 --details",
        "erh_lc.py --coeffs -5 0 1 --n 2",
        "erh_lc.py --coeffs 0 1 --n 10",
        "erh_lc.py --coeffs -1 0 1 --n 2",
        "erh_lc.py --encode --coeffs 0 1 --n 1",
        "erh_lc.py --bits 10010001011",
        "checks/msat-orders.py",
        "checks/msat-irreducible.py",
        "checks/msat-demo.py",
        "checks/msat-extra.py",
        "checks/dicross-check.py",
        "erh_clock.py",
        "schanuel_trace.py",
        "checks/qfinal-controls.py schanuel_trace.py",
    ]
    for command in commands:
        print("\nRunning", command, flush=True)
        subprocess.run([sys.executable, "-B", "-E", "-X", "utf8", *command.split()],
                       cwd=root, check=True)
    print(len(commands), "finite diagnostic commands completed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--examples", action="store_true", help="also run finite diagnostics")
    args = parser.parse_args()
    verify()
    if args.examples:
        replay()
