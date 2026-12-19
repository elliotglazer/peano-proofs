"""Count local source files reached by lexical imports, never by theorem dependencies."""
from pathlib import Path
from collections import Counter
from hashlib import sha1, sha256
import sys

root = Path(__file__).resolve().parents[1]
audit = root.parent / "cfsg-isigma1" / "editor"
sys.path.insert(0, str(audit))
import survey as s

NAMES = [
    ("FeitThompson.OddOrderTheorem", 14, "isSolvable_of_odd_natCard"),
    ("Assembly.InCatalog", 12, "abelian_simple"),
    ("Assembly.Disconnected", 65, "disconnected_involution_graph"),
    ("Assembly.LowTwoRank", 31, "low_two_rank"),
    ("Assembly.Dichotomy", 55, "component_dichotomy"),
    ("Assembly.ComponentType", 2678, "component_type"),
    ("Assembly.Quasithin", 1407, "quasithin"),
    ("Assembly.RankThreeEven", 2765, "rank_three_even"),
    ("Assembly.LargeEven", 2721, "large_even"),
]
repo = Path(sys.argv[1])
graph = {}
fingerprint = sha256()
for mod, path, expected in s.files(repo):
    raw = path.read_bytes()
    h = sha1(b"blob %d\0" % len(raw))
    h.update(raw)
    assert h.hexdigest().encode() == expected and mod not in graph, path
    fingerprint.update((mod + " ").encode() + expected + b"\n")
    deps = {name.decode() for name in s.imports(raw)
            if s.MOD.fullmatch(name) and name.split(b".")[0] in
            (b"CFSG", b"Certificates", b"Comparator")}
    graph[mod] = tuple(sorted(deps))
assert fingerprint.hexdigest() in (audit / "survey.txt").read_text().splitlines()[0]
assert len(graph) == 228491
statement = set(s.reachable(graph, s.ROOT))
assert len(statement) == 226259
lines = (repo / "CFSG/Statement.lean").read_text().splitlines()
totals = Counter()
sets = []
for i, (key, line, ident) in enumerate(NAMES):
    path = ("CFSG." + key).replace(".", "/") + ".lean"
    assert (repo / path).read_text().splitlines()[line - 1].split()[:2] == ["theorem", ident]
    assert ident in lines[3712 + i], (i, ident, lines[3712 + i])
    deps = set(s.reachable(graph, "CFSG." + key))
    assert deps <= statement
    sets.append(deps)
    totals.update(deps)
print("pinned", s.PIN, "module-list-sha256", fingerprint.hexdigest())
print("branch file line reachable exclusive certificates")
for i, (key, line, ident) in enumerate(NAMES):
    subset = sets[i]
    print(i+1, key, line, len(subset), sum(totals[f] == 1 for f in subset),
          sum(f.startswith("Certificates.") for f in subset))
freq = Counter(totals.values())
print("distinct", len(totals), "sum", sum(totals.values()), "reached by at least two",
      len(totals) - freq[1], "outside union", len(statement - totals.keys()))
print("multiplicities", *sorted(freq.items()))
print("pairwise intersections including diagonal")
for a in sets:
    print(*(len(a & b) for b in sets))
print("Imports only. No claim about mathematical dependency or proof cost.")
