"""Locate paper labels and verify retained module hashes. Run in phase-weighted/."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re


def parse_lines(filename):
    for row in Path(filename).read_text().splitlines():
        digest, name = row.split("  ", 1)
        yield name, digest


checked = dict(parse_lines("checks/inputs.sha256"))
for name, digest in checked.items():
    assert sha256(Path(name).read_bytes()).hexdigest() == digest, name
print("PT-F01 bound external files", len(checked))

final = ["weighted.tex", "inverse.tex"]
for new, old in zip(final, ["drafts/05-weighted.tex", "drafts/02-inverse.tex"]):
    assert Path(new).read_bytes() == Path(old).read_bytes()
    print(new, sha256(Path(new).read_bytes()).hexdigest())

earlier = Path("../phase-root/drafts/02")
lines = (earlier / "pairs.tex").read_text().splitlines()
h = dict(parse_lines(earlier / "INPUTS.sha256"))
for row in (earlier / "lines.tsv").read_text().splitlines():
    lo, hi, path = row.split("\t")
    if path not in {"phase-weighted/weighted.tex", "phase-weighted/inverse.tex",
                    "phase-root/net.tex", "phase-root/measure.tex"}:
        continue
    matches = {"phase-weighted/weighted.tex": "drafts/04-weighted.tex",
               "phase-weighted/inverse.tex": "drafts/02-inverse.tex"}
    source = Path(matches.get(path, "../" + path)).read_bytes()
    assert sha256(source).hexdigest() == h[path]
    assert lines[int(lo)-1:int(hi)] == source.decode().rstrip("\n").splitlines()
    print("assembly 02", lo, hi, path, h[path][:12])

deps = [
    "../phase-root/measure.tex", "../phase-root/net.tex",
    "../phase-ordered/drafts/04/ordered.tex",
    "../phase-ordered/drafts/04/interpolation.tex",
    "../phase-walsh/drafts/01-walsh.tex",
    "../phase-gram/drafts/08/gram.tex",
    "../phase-review/drafts/04-pattern.tex",
]
labels = {}
uses = Counter()
for name in final + deps:
    for i, line in enumerate(Path(name).read_text().splitlines(), 1):
        for key in re.findall(r"\\label\{([^}]+)\}", line):
            assert key not in labels, key
            labels[key] = (name, i)
        if name in final:
            uses.update(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", line))
for key in sorted(uses):
    text, li = labels[key]
    print(key, uses[key], text, li)
print("PT-F02 uses", sum(uses.values()), "distinct", len(uses),
      "missing", len(uses.keys() - labels.keys()))
