"""Check the actual calls between PL dimension arguments in J1 and J2.

This is a structural guard on the reviewed instances. It proves no theorem.
Run with python3 -I -B consumer.py from the containing directory.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import csv
import re


ROOT = Path("../..")
J = ROOT / "join/drafts"
ORIGINALS = {"high": ROOT / "high", "five": ROOT / "high/five-work",
             "low": ROOT / "low/drafts/a4", "core": ROOT / "core/drafts/04"}
OLD = r"""identity component.
\end{lemma}
\begin{proof}
Externally, by the published theorem of"""
NEW = r"""identity component in the finite-chain sense above. For this
interpretation the given descriptions and margins are certified
in arithmetic, or are hypotheses on the data. Ordinary totality
of an arbitrary program is not inferred in $\PA$.
\end{lemma}
\begin{proof}
Externally, by the published theorem of"""
MACRO = "\\providecommand{\\VHigh}[1]{\\ref{#1}}\n"
# The order within each body is part of the test.
CALLS = {
    'five/collar':  ['hi:large', 'hi:fill', 'hi:pieces'],
    'five/level':   ['hi:pieces'],
    'five/surgery': ['hi:position', 'hi:cancelcross', 'hi:fill',
                     'hi:fill', 'hi:product', 'hi:moves'],
    'high/moves':   ['lo:tests'],
    'low/third':    ['hi:moves', 'v:allhigh'],
    'join/front':   ['lo:tests', 'co:codes', 'co:smoothsection',
                     'hi:calculus', 'hi:whitney', 'hi:handles',
                     'v:cerf', 'v:surgery'],
    'join/goal':    ['lo:predicate', 'lo:goal'],
    'join/end':     ['lo:predicate', 'v:five', 'hi:large', 'lo:through',
                     'lo:n4', 'lo:goal'],
}
TARGETS = {
    'low/statement': ['lo:tests', 'lo:predicate', 'lo:goal'],
    'low/third': ['lo:through'], 'low/four': ['lo:n4'],
    'core/coding': ['co:codes'], 'core/smoothing': ['co:smoothsection'],
    'high/moves': ['hi:calculus', 'hi:pieces', 'hi:moves'],
    'high/disks': ['hi:position', 'hi:cancelcross', 'hi:whitney'],
    'high/handles': ['hi:handles', 'hi:product', 'hi:large'],
    'high/five': ['hi:fill'],
    'five/cerf': ['v:cerf'], 'five/surgery': ['v:surgery', 'v:five'],
    'join/end': ['v:allhigh'],
}
NAMES = {name: part for part, ns in TARGETS.items() for name in ns}
BIND = re.compile(r'\\label\{([^}]+)\}')
USE = re.compile(r'\\(?:ref|eqref)\{([^}]+)\}')


def check(condition, why):
    if not condition:
        raise ValueError(why)


def digest(data):
    return sha256(data).hexdigest()


def inventory(version):
    directory = J / version
    source = (directory / "pl-spheres.tex").read_bytes()
    parts = list(csv.DictReader((directory / "pl-spheres.tsv").read_text().splitlines(),
                                delimiter="\t"))
    lines = source.decode("utf-8").splitlines(keepends=True)
    bodies = {}
    starts = {}
    for r in parts:
        key = r["part"]
        group, short = key.split("/")
        name = short + ".tex"
        original = (ORIGINALS.get(group, directory) / name).read_bytes()
        check(digest(original) == r["original"], "original " + key)
        a, b = int(r["start"]), int(r["stop"])
        check(lines[a - 2].strip() == "% ===== " + key + ".tex =====", "header")
        actual = "".join(lines[a - 1:b])
        check(digest(actual.encode()) == r["edited"], "body " + key)
        if group == "high" or group == "five":
            expected = original.decode("utf-8").rstrip("\n") + "\n"
            if key == "five/cerf":
                check(expected.startswith(MACRO) and expected.count(OLD) == 1, key)
                expected = expected[len(MACRO):].replace(OLD, NEW)
            expected = expected.replace(r"\VHigh{hi:", r"\ref{hi:")
            check(actual == expected, "changed high argument " + key)
        if key in ("low/preamble", "low/statement"):
            common = (ROOT / "high/common" / name).read_bytes()
            check(common == original, "common source")
            check(actual.encode() == original.rstrip(b"\n") + b"\n", "common body")
        check(key not in bodies, "duplicate")
        bodies[key] = actual
        starts[key] = a
    check(len(bodies) == 42, "part count")
    for regex in (USE, BIND):
        all_in = regex.findall(source.decode())
        covered = [ref for body in bodies.values() for ref in regex.findall(body)]
        check(all_in == covered, "outside intervals")
    print("J" + version, digest(source), len(parts), "parts",
          sum(k.startswith(("high/", "five/")) for k in bodies), "higher")
    return bodies, starts


def routing(bodies, starts, verbose=False):
    def line(name, p):
        return starts[name] + bodies[name].count("\n", 0, p)

    labels = {}
    for part, body in bodies.items():
        for m in BIND.finditer(body):
            name = m[1]
            check(name not in labels, "duplicate label")
            labels[name] = part, line(part, m.start())
    for name, target in NAMES.items():
        check(labels[name][0] == target, "label destination")
    found = {}
    entries = []
    count = Counter()
    for part, body in bodies.items():
        for m in USE.finditer(body):
            name = m[1]
            target, n = labels[name]
            p = part.split("/")[0]
            q = target.split("/")[0]
            count[p, q] += 1
            if p == q or {p, q} <= {"low", "core"}:
                continue
            found.setdefault(part, []).append(name)
            entries.append((line(part, m.start()), n, name))
    check(found == CALLS, "routed to a different lemma")
    print(len(labels), "labels", sum(count.values()), "uses", len(entries),
          "reviewed cross-dimension or front/end calls")
    if verbose:
        for a, b, label in entries:
            print("%5d -> %5d  %s" % (a, b, label))


def controls(bodies, starts):
    # Deliberately choose an existing label of the same theorem kind.
    # Plain TeX resolution and the raw label sets alone would accept these.
    swaps = {
        "hi:large": "v:allhigh", "hi:fill": "v:gamma", "hi:pieces": "hi:position",
        "hi:position": "hi:pieces", "hi:cancelcross": "hi:geom",
        "hi:product": "lo:three", "hi:moves": "hi:cancelcross",
    }
    rejected = 0
    for part in ("five/collar", "five/level", "five/surgery"):
        section = bodies[part]
        for m in USE.finditer(section):
            name = m[1]
            if name not in swaps:
                continue
            wrong = dict(bodies)
            wrong[part] = section[:m.start(1)] + swaps[name] + section[m.end(1):]
            try:
                routing(wrong, starts)
            except ValueError as err:
                check(str(err) == "routed to a different lemma", "unexpected reason")
                rejected += 1
            else:
                raise ValueError("accepted substitution")
    check(rejected == 10, "controls")
    print(rejected, "misdirected calls rejected")


def main():
    j1, a = inventory("01")
    routing(j1, a)
    controls(j1, a)
    j2, b = inventory("02")
    routing(j2, b, True)
    controls(j2, b)
    diff = sorted(k for k in j1 if j1[k] != j2[k])
    check(diff == ["core/limits", "join/front"], "unexpected J2 change")
    print("J1 to J2:", ", ".join(diff))


if __name__ == "__main__":
    main()
