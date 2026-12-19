"""Inventory of import paths and candidate proof techniques. No Lean elaboration."""
from collections import Counter, deque
from hashlib import sha1, sha256
from pathlib import Path
import argparse
import re
import subprocess

PIN = "a41915e0ff87cecea74bdae2913db9b498a39c90"
START = "Comparator.Solution"
ROOT = "CFSG.Statement"
# Each alternative is a literal substring. Flags are for subsequent reading.
GROUPS = {
    "noether": "NoetherianSpace NoetherianRing IsNoetherian isNoetherian IsArtinian artinianRing KrullDim krullDim primeHeight ringKrullDim",
    "geometric": "Zariski IsConstructible IsPreirreducible irreducibleComponents AlgebraicGeometry Spec.map",
    "stabilization": "antitone_stabilizes monotone_stabilizes eventually_constant stabilizes_of stabilising stabilizing wellFounded_gt wellFounded_lt wellFounded_subset WellFoundedGT WellFoundedLT",
    "choice-max": "zorn_ Zorn Ultrafilter Tychonoff IsCompact isCompact CompactSpace IsLocallyCompact",
    "infinite-structures": "Set.Infinite Set.infinite infinite_iUnion Infinite.exists Infinite.natEmbedding Subgroup.iSup IsCountablyGenerated",
    "algebraic-field": "IsAlgClosed AlgebraicClosure IsAlgebraicClosure SplittingField IsSepClosed IsSeparablyClosed",
    "characters": "IrreducibleCharacter IsIrreducibleCharacter IsSimpleModule CharacterTheory CharZero.toRat",
    "valuations": "Padic pAdic IsDiscreteValuation ValuationRing Henselian DedekindDomain NumberField.",
    "number-theory": "primes_in_arithmetic_progression infinite_setOf_prime infinite_setOf_prime_and DirichletCharacter LSeries Lseries chebyshevTheta mersennePrime",
    "analysis": "HasSum Summable tsum HasProd IsOpenMap ContinuousOn DifferentiableOn MeasureTheory integral_eq IntervalIntegrable IsPreconnected IsConnected",
    "relations": "PresentedGroup FreeGroup.FreeGroup IsFreeGroup FreeGroup.lift",
    "algebraic-groups": "closure_eq_wordSet supported_native_affine_realization_and_Lang exists_frobTwist_restriction FrobeniusFixedPrimeOrder"
}
TOKENS = {term.encode(): key for key, group in GROUPS.items() for term in group.split()}
WORDS = re.compile(b"|".join(map(re.escape, sorted(TOKENS, key=lambda t: (-len(t), t)))))
IMPORT = re.compile(rb'^[ \t]*(?:public[ \t]+)?(?:meta[ \t]+)?import[ \t]+(.+)$', re.M)
MOD = re.compile(rb'^[A-Za-z0-9_.]+$')
def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def files(top):
    run = subprocess.run(["git", "-C", str(top), "ls-tree", "-r", "-z", PIN],
                         stdout=subprocess.PIPE, check=True)
    for row in run.stdout.split(b"\0"):
        if not row.endswith(b".lean"):
            continue
        data, raw = row.split(b"\t", 1)
        filename = raw.decode("ascii")
        path = top / filename
        yield filename[:-5].replace("/", "."), path, data.split()[2]


def reachable(graph, start):
    parents = {start: None}
    q = deque([start])
    while q:
        name = q.popleft()
        for dep in graph[name]:
            if dep in graph and dep not in parents:
                parents[dep] = name
                q.append(dep)
    return parents


def imports(data):
    for hit in IMPORT.finditer(data):
        parts = hit[1].split(b'--')[0].split(b'/-')[0].split()
        for part in parts:
            if part == b'all':
                continue
            yield part


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("repo", type=Path, help="checked-out AxiomMath/CFSG working tree")
    cli.add_argument("--paths", type=Path, help="optional TSV of first hits per category and file")
    args = cli.parse_args()
    graph, flags, sizes, odd = {}, {}, {}, []
    fingerprint = sha256()
    for mod, path, expected in files(args.repo):
        raw = path.read_bytes()
        h = sha1(b"blob %d\0" % len(raw))
        h.update(raw)
        require(h.hexdigest().encode() == expected, path)
        require(mod not in graph, mod)
        fingerprint.update((mod + " ").encode() + expected + b"\n")
        sizes[mod] = (len(raw), raw.count(b'\n') + int(bool(raw) and not raw.endswith(b'\n')))
        deps = []
        for part in imports(raw):
            if not MOD.fullmatch(part):
                odd.append((mod, part.decode()))
                continue
            dep = part.decode()
            if dep.split(".")[0] in ("CFSG", "Certificates", "Comparator"):
                deps.append(dep)
        graph[mod] = tuple(sorted(set(deps)))
        hits = {}
        for match in WORDS.finditer(raw):
            term = match[0]
            key = TOKENS[term]
            if key not in hits:
                hits[key] = (raw.count(b'\n', 0, match.start()) + 1, term.decode())
        if hits:
            flags[mod] = hits
    print("Source", PIN, "module-list-sha256", fingerprint.hexdigest())
    missing = Counter(j for ii in graph.values() for j in ii if j not in graph)
    print("Nonstandard import fields", len(odd), "absent local modules", len(missing))
    for case in sorted(set(odd))[:10]:
        print("Other", case)
    for item in sorted(missing)[:10]:
        print("Missing", item, missing[item])
    parents = reachable(graph, START)
    direct = reachable(graph, ROOT)
    require(ROOT in parents and direct.keys() <= parents.keys(), START)
    print("Set modules bytes logical-lines local-edges")
    for key, group in (("all", graph), (START, parents), (ROOT, direct),
                       ("CFSG-under-statement", {m for m in direct if m.startswith("CFSG.")}),
                       ("Certificates-under-statement", {m for m in direct if m.startswith("Certificates.")})):
        print(key, len(group), sum(sizes[m][0] for m in group), sum(sizes[m][1] for m in group),
              sum(len(graph[m]) for m in group))
    print("Flag files-all comparator statement CFSG-in-statement")
    rows = []
    for key in GROUPS:
        paths = sorted(m for m in flags if key in flags[m])
        print(key, len(paths), sum(m in parents for m in paths), sum(m in direct for m in paths),
              sum(m in direct and m.startswith("CFSG.") for m in paths))
        for m in paths:
            line, token = flags[m][key]
            rows.append(f"{key}\t{m}\t{line}\t{token}\t{int(m in parents)}\t{int(m in direct)}\n")
    print("TSV rows",len(rows),"sha256",sha256("".join(rows).encode()).hexdigest())
    if args.paths:
        args.paths.write_text("".join(rows), encoding='utf8')
    for key in ("SeminaireExp3Basic", "FrobeniusFixedPrimeOrder", "SupportedNativeLang",
                "TypePActionKernelRatio", "RealOddPrincipalBlock", "OddOrderTheorem", "Kempf",
                "RootWeightOptimalFiltration", "RealOddPrincipalBlockTrace", "NumberFieldRealization"):
        for mod in sorted(m for m in direct if m.rsplit(".", 1)[-1] == key):
            here = mod
            trace = []
            while here is not None:
                trace.append(here)
                here = direct[here]
            print("Path", len(trace)-1, " <- ".join(trace))


if __name__ == "__main__":
    main()
