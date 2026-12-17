"""Check followup/ links and source bytes at the recorded Peano release layout. Read-only."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("checkout", type=Path, nargs="?", help="Peano checkout (otherwise infer)")
parser.add_argument("--inventory", action="store_true", help="print source manifest only")
args = parser.parse_args()
here = Path(__file__).resolve().parent
home = here.parent
root = args.checkout.resolve() if args.checkout else home.parents[2]
old = root / "research/abc-three"
virtual = old / "followup"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def rows(p):
    with p.open(encoding="utf-8", newline="") as f:
        yield from csv.reader(f, delimiter="\t")


def resolve(relative):
    candidate = Path(os.path.normpath(virtual / relative))
    need(candidate.is_relative_to(root), "outside archive: " + relative)
    if candidate.is_relative_to(virtual):
        return home / candidate.relative_to(virtual), False
    return candidate, True


# File names for the paper and the earlier diagnostics remain repository-relative.
sources = {root/p for p in ("scripts/check_four_level.py", "scripts/release_text.py",
                           "verification/r32/print/labels.tsv")}
markers = {}
for key, *tokens in rows(here / "anchors.tsv"):
    need(key not in markers and tokens, key)
    markers[key] = tokens
seen = set()
names = []
links = 0
ids = []
for doc in sorted(home.glob("*.md")):
    names.append(doc.name)
    content = doc.read_text(encoding="utf-8")
    need(not any(c in content for c in ("\u00ab", "\u00bb", "\ufffd", "\u00a4")), doc.name)
    fence = False
    display = False
    for number, line in enumerate(content.splitlines(), 1):
        if line.strip().startswith("```"):
            fence = not fence
        elif not fence:
            need(line.count("`") % 2 == 0, (doc.name, number, "code"))
            if line.strip() == "$$":
                display = not display
            else:
                need(line.count("$") % 2 == 0, (doc.name, number, "math"))
    need(not fence and not display, doc.name)
    ids.extend(re.findall(r"^## (T3H-\d\d)\.", content, re.M))
    urls = re.findall(r"\]\(([^()\s]+)\)", content)
    need(len(urls) == content.count("]("), (doc.name, "unparsed inline link"))
    for url in urls:
        links += 1
        relative, sep, anchor = url.partition("#")
        p, external = resolve(relative)
        need(p.is_file(), (doc.name, url))
        if external:
            sources.add(p)
        if not sep:
            continue
        match = re.fullmatch(r"L(\d+)-L(\d+)", anchor)
        need(match and p.suffix == ".tex", url)
        a, b = map(int, match.groups())
        lines = p.read_text(encoding="utf-8").splitlines()
        need(1 <= a <= b <= len(lines), url)
        part = "\n".join(lines[a-1:b])
        key = p.name + "#" + anchor
        for token in markers[key]:
            need(token in part, (key, token))
        seen.add(key)
need(seen == set(markers), ("unlinked anchors", set(markers) - seen))
need(sorted(ids) == ["T3H-%02d" % j for j in range(1, 17)], ids)
inventory = "".join(digest(p) + "  " + p.relative_to(root).as_posix() + "\n"
                    for p in sorted(sources, key=lambda path: path.as_posix()))
if args.inventory:
    print(inventory, end="")
    raise SystemExit

need(inventory == (here/"sources.sha256").read_text(encoding="utf-8"), "source versions")
print("Pages:", ", ".join(names))
print("Locations:", links, "links;", len(markers), "unique checked TeX line ranges.")
print("Live pages contain T3H-01 through T3H-16 exactly once as headings.")
print("Direct source hashes matched:", len(sources))
for key, tokens in sorted(markers.items()):
    print(key, " | ".join(tokens))
previous = (old/"SHA256SUMS").read_text(encoding="utf-8").splitlines()
for row in previous:
    expected, name = row.split("  ", 1)
    p = (old / name).resolve()
    need(p.is_relative_to(old) and digest(p) == expected, name)
print("Earlier abc-three manifest entries checked:", len(previous))
labels = [r for r in rows(root/"verification/r32/print/labels.tsv") if r[0] == "abc4"]
paper = (root/"releases/v1.28.0/abc4.tex").read_text(encoding="utf-8").splitlines()
for article, label, num, page, target, line in labels:
    need(article == "abc4" and "\\label{" + label + "}" in paper[int(line)-1], (label, line))
by_label = {r[1]: r[2] for r in labels}
expected = {"thm:main": "1.1", "wt:energy": "3.2", "wt:motion": "3.4",
            "thm:obs": "4.1", "lem:thresholds": "4.2", "pol:extension": "5.3",
            "pol:packet": "5.4", "pol:decoder": "5.5", "tr:transport": "6.1",
            "tr:correct": "6.4", "pr:residue": "7.3", "pr:entropy": "7.4",
            "pr:geometry": "8.1", "pr:detours": "8.2", "pr:errors": "8.2",
            "pr:word": "8.8", "aux:main": "10.1", "glue:scales": "11.2",
            "glue:room": "11.3"}
for label, num in expected.items():
    need(by_label[label] == num, (label, num))
print("R32 label lines:", len(labels), "selected printed numbers:", len(expected))
print("Only locations, source identity, reference numbers and simple textual diagnostics checked.")
