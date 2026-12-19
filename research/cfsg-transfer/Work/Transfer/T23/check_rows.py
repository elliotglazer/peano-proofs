"""Check the two fixed lists of explicit local arguments in Hering's assembly.

Run with one argument, the path of the pinned CFSG Git repository.
Reads one blob. This checks spelling, direct edges and overlap, without
inferring any imported dependency or any mathematical validity.
"""

import re
import subprocess
import sys

REVISION = "a41915e0ff87cecea74bdae2913db9b498a39c90"
FILE = "CFSG/RankThree/PartTwo/Sec21/HeringSec23Assembly.lean"
SLOT = re.compile(r"^  have (h_\w+)\s+")
REF = re.compile(r"\bh_\w+\b")


def require(test, problem):
    if not test:
        raise ValueError(problem)


def block(lines, first, last, target, count):
    rows = {}
    key = None
    require(lines[last - 1].strip() == "exact " + target, "terminal row")
    for line in lines[first - 1 : last - 1]:
        match = SLOT.match(line)
        if match:
            key = match.group(1)
            require(key not in rows, "duplicate " + key)
            rows[key] = []
            line = line[match.end() :]
        if key is not None:
            rows[key].extend(line.split())
    require(len(rows) == count, "unexpected number of local rows")
    seen = set()
    edges = {}
    for key, body in rows.items():
        refs = set(REF.findall(" ".join(body))) & rows.keys()
        require(refs <= seen, "forward reference at " + key)
        edges[key] = refs
        seen.add(key)
    reached = set()
    queue = [target]
    while queue:
        key = queue.pop()
        if key not in reached:
            reached.add(key)
            queue.extend(edges[key])
    require(rows.keys() - reached == {"h_KS222SL3Bar"}, "unexpected unused rows")
    require({"h_PhanChain", "h_CentralExtensionTrivial226", "h_LocalRankLowerBound226"}
            <= edges["h_Item226"], "missing 22.6 input")
    require({"h_Item612Sec21", "h_CentralExtensionTrivial229"}
            <= edges["h_Item229"], "missing 22.9 input")
    require({"h_Item226", "h_Item229", "h_Item222", "h_Item231IStar"}
            == edges["h_Item231"], "23.1 inputs")
    return rows


def check(lines):
    long = block(lines, 429, 1053, "h_Item233", 321)
    short = block(lines, 1060, 1654, "h_Item231", 310)
    require(list(short) == list(long)[: len(short)], "order differs")
    require(all(long[k] == short[k] for k in short), "common arguments differ")


def main(repo):
    argv = ["git", "--no-lazy-fetch", "-C", repo, "cat-file", "blob", REVISION + ":" + FILE]
    lines = subprocess.check_output(argv).decode("utf8").splitlines()
    check(lines)
    for n, old, new in [(429, "h_Item4_17", "changed"),
                        (430, "Sec4.", "Different."),
                        (964, "h_PhanChain", "unknown"),
                        (1053, "h_Item233", "h_Item231")]:
        bad = lines.copy()
        require(old in bad[n - 1], "bad test location")
        bad[n - 1] = bad[n - 1].replace(old, new, 1)
        try:
            check(bad)
        except ValueError:
            continue
        raise AssertionError("did not reject mutation at line " + str(n))
    print("310 and 321 rows, identical common prefix, four changes rejected")


if __name__ == "__main__":
    main(sys.argv[1])

