"""Local build diagnostics for the two standalone manuscripts.

Run in high/five-work after the H3, supplement and joint TeX builds.
An optional --integration records the separate cross-reference run.
No mathematical claim is inferred from these checks.
"""

import hashlib
from pathlib import Path
import re
import sys


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def all_inputs(source):
    yield source
    for name in re.findall(r'\\input\{([^}]*)\}', source.read_text()):
        yield from all_inputs(Path(name + ".tex"))


def labels(aux):
    pairs = re.findall(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}', aux.read_text())
    assert len(pairs) == len(dict(pairs)), "duplicate label"
    return dict(pairs)


def validate_short(h3):
    declared = dict(re.findall(
        r'vhigh-(hi:[a-z]+)\\endcsname\{([^}]+)\}',
        Path("five-work.tex").read_text()))
    used = set()
    for source in all_inputs(Path("five-work.tex")):
        used.update(re.findall(r'\\VHigh\{(hi:[a-z]+)\}', source.read_text()))
    assert used == set(declared)
    for name in sorted(used):
        assert h3.get(name) == declared[name], "inconsistent H3 label"
    return len(used)


def inspect(base):
    aux = Path("build") / (base + ".aux")
    data = labels(aux)
    log = aux.with_suffix(".log").read_text()
    for bad in ("Warning:", "Overfull", "Underfull", "undefined"):
        assert bad not in log, bad
    n = re.search(r'Output written on .*?\((\d+) pages', log).group(1)
    print(base, "pages", n, "labels", len(data), "PDF", digest(aux.with_suffix(".pdf")))


def run():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    if sys.argv[1:] == ["--integration"]:
        inspect("integration-check")
        for path in all_inputs(Path("integration-check.tex")):
            print(digest(path), path)
        return
    assert not sys.argv[1:]
    h3 = labels(Path("../build/high.aux"))
    print("H3 short references", validate_short(h3))
    try:
        validate_short(dict(h3, **{"hi:fill": "0.0"}))
    except AssertionError as error:
        assert str(error) == "inconsistent H3 label"
        print("Rejected corrupted H3 filling label")
    else:
        raise AssertionError("negative control was accepted")
    for name in ("five-work", "higher"):
        inspect(name)
    print("Higher assembly sources")
    for path in all_inputs(Path("higher.tex")):
        print(digest(path), path)


if __name__ == "__main__":
    run()
